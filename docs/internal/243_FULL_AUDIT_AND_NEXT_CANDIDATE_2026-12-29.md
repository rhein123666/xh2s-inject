# 243 · 全项目只读复核与下一候选（2026-12-29）

> 作用域：**只读审计**（文档/源码/已落盘日志与 SHA 复核），**未运行模拟器/打包器/校验脚本**，未改固件/DAT，未接触相机或真实 SD 卡。
> 目的：响应“除波形图和对焦优化外，还有哪些计划”，先核清项目真实现状，再决定可继续的离线候选。本文只记录审计结论与候选排序；实际产物由后续独立文档记录。

## 1. 结论先行

- **没有任何真机验证过的 X-H2S 固件/卡；G4 仍为 0。**
- 最新一轮已落盘证据是 **combo 探针的模拟器单次 G3**（docs/242）：`EMULATOR ONLY`，执行方式为 `boot --camera … --patch …` 的运行时注入，不等于 SD 卡启动 patched ffboot。
- 最新实验候选是 `cache/tmp/wave_bridge/combo/card_out_v51_combo`（ffboot SHA `ec5d7436…09b3d5`）；它仍是 host 静态卡 + 模拟器 `--patch` 证据。按日期先后，文档曾把 v5.1 plain、随后 observe 称为“默认交付档”，combo 则是写入 ctrl 读回后的实验档；**这些都不是“真机可用交付”**。
- 四份只读复核（主线/证据/路线图/仓库）确认：其他功能里只有 F0 readout 到过“打包卡 + G3 渲染读数块”的层级；F2/F3/F4 仅共享 overlay core 的 host/静态验证；其余大多还是设计。因此不能按路线图标题宣称“已实现”。

## 2. 最新 combo 证据的准确口径

- 卡：ffboot **150,999,492 B**，SHA-256 `ec5d7436009cfc6f6a3add49aaec1e2b673d76e1e8e176be52858efa8509b3d5`；差异只含两条 hook（`0x179ef78`、`0x179f0e8`）及 core/VG/frame 三段 payload；`0x1705344` 保持 stock `0x79401660`。
- combo 桥 468 B，SHA-256 `a5cd33f09a8cb4fc78f7ccfdfbfb561fef4f8ebddd11231195c37e3e61c70aab`；G2 静态 6 PASS/0 FAIL/2 NOT_RUN，卡级 4/0/0，verify_card 34/0/0。G2 的 NOT_RUN 是历史静态模式文案，不代表最终卡没跑过 G3。
- G3 单次（`run_g3_combo`）：EXIT 0、276 s、`stop_reason=guest-time-limit`；magic `0xDEADBEEF`、rc 0；enter=27、geom_zero=27；`0x1B000260=0`、`0x1B000264=1`、`0x1B000268=0`；几何 `(w,h,stride)` 与 raw 8 B 全 0；画布相对模拟器 seed 差 11650/298422 px，bbox `(723,182)–(955,231)`；与 observe run 的画布差 47 像素未定因。
- **读出强度**：ctrl1=1 可实证 `ldr [0xff9a0068]` 取到非零并写槽；由于 combo 段无分支，ctrl0 的读指令此前已执行，但 `0x260=0` 无法单凭自身区分“读到 0 并写入”与“未写/初值 0”。`both_zero=0` 与 ctrl1=1 一致，不能当独立证据。ctrl0=0 不能外推到真机 MMIO 安全。
- **模拟器种子**：G3 patch 的 1,193,688 B 画布种子只存在于模拟器 `--patch` 输入；卡内没有这个 seed。像素差不能写成“卡在真机可见”。47 像素差也禁止写成“与参考逐像素一致”。
- 旧名称：`g3_184` 是 184 MB 模拟器运行目录，不是 docs/184（该编号不存在）；实际文档为 docs/165。

## 3. “可交付/候选”沿革

| 日期 | 文档 | 表述 | 证据边界 |
|---|---|---|---|
| 12-25 | docs/214、217 | v5.1 plain 308 B 为当时“唯一可交付版”；ffboot `155d6d3d…c0ed8`，G2 33/0/0 | 仅 host 静态候选；真机未测 |
| 12-28 | docs/239 | 默认档改为 observe 396 B（恒渲染 + 几何读回）；ffboot `e2613440…8fec`，G2 34/0/0；G3 run_observe3 记录 | 模拟器 only；不能称用户可读功能 |
| 12-28/29 | docs/241、242 | observe 上叠加 ctrl 读回的 combo 468 B；G2 + G3 一次 | 最新实验档；仍非真机可用 |
| — | 全部 | G4 真机 | **零项目证据** |

- 旧 v4 / guard / counter / frame_fixed / readout / AF observer 等均有各自实验目的与历史定位；除 v5.1/combo 候选外，不应拿来当当前“可交付”。
- `card_out_r2` 有未声明 AF 补丁污染，文档 211 已标 SUPERSEDED；clean 改回 `155d6d3d…`。`candidate/` 等不得混用。
- readout V2（F0）是独立诊断卡：G2 41/0/0、G3 出现过 37,660 px 结构化读数块，但 alpha/读数语义/真机可读性未证；与波形桥地址冲突，不能直接叠加。

## 4. 四份复核发现的主要矛盾与订正

1. **G3 ≠ SD 卡启动**：docs/242 明写命令带 `--patch`；仅证明等价字节注入执行。仓库若简写“G3 跑通”必须补 `--patch` 与 `EMULATOR ONLY`。
2. **证据不升格**：`VERIFIED-RUN` 是 host/模拟器；无真机。alpha、format、stride、OSD 映射、页可写性、加载器接受 +52 MB 卡、7.31 基线全未测。
3. **47 px 差未定因**：两轮 enter 数 15 vs 27 不同，可能时序/重入导致；未 call-trace 不能武断。
4. **文档陈旧**：仓库 CHANGELOG 停在 12-23、README/STATUS 多处仍 12-25；docs/241、242 与最新 239 未进仓库。GitHub `main` 已同步过旧 commits，不代表最新证据已上传。→ 本轮按新规则同步。
5. **旧结论**：docs/37 的 packager 缺失已作废于 43/62；docs/61 标题“SD 卡波形固件”实际只有 AF 4 字节 + host 波形；docs/116 是 12-23 快照，后续要看 242 与本文。重号文档（140 有两篇等）需写全名。

## 5. 路线图 F0–F21 的实际准备度（审计口径）

| ID | 功能 | 审计时证据层级 | 关键限制 |
|---|---|---|---|
| F0 | 机内自诊断/遥测 | telemetry_core AAr64 静态 + host 对拍；readout V2 已打包 G2/G3 出结构化读数块 | 不是可读诊断面板；真机可见/读数语义/alpha 未测 |
| F1 | 版本化注入流水线 | 旧 inj 工具原型 + 分散在 cache 的 v5/combo 构建器 | 主线没收敛，不能称产品化完成 |
| F2 | Peaking | 共享 overlay core 已 host 对拍；旧 284 B 桥 G1 | 桥仍是旧画布地址/无调用者；RGBA 是否真实取景未证 |
| F3 | 构图辅助（guides） | 同一 core 的 AArch64 入口，仅 host 对拍 | 没有专用桥/未进卡/G3；官方已有部分构图框，增量在自定义 |
| F4 | 遮幅 + fps/快门角 | 同一 core；提示依赖调用方输入 | 1062×281 上只是左右黑边；无桥/未进卡；提示无真实字段 |
| F5 | AF 决策核 | AF 算法移植/栈审计 | 对焦线；栈/槽不可落；仅观测方向，排除本轮 |
| F6 | 假 ISO/参考 IRE/直方图 | 波形线 | 属现有波形主线 |
| F7 | Desqueeze | 旧 FujiMod host scanout 原型 | X-H2S 卡内无实现；曾以 EXIT=9 崩溃；高风险 |
| F8 | 实时 3D-LUT/F-Log2C 预览 | 仅设计 | 解析像素源/色彩链未定位 |
| F9 | 固件指纹/防错 | 工具原型 | 与 F1 一并做才实用 |
| F10 | 遥测写回 SD | 设计 + 槽位实验 | 写权限/时序未证 |
| F11 | 电子水平仪 | 设计 | 陀螺数据源未定位 |
| F12 | 常驻曝光 HUD | 仅字段审计/原型 | 真实字段→格式化→OSD 消费链未闭合 |
| F13 | AF 可观测诊断 | host/静态 observer 实验 | 非 F13 成品，也未真机 |
| F14 | 热/录制策略 | 设计 | 温度/限温/码率字段未定位 |
| F15 | 存储写入健康 | 设计 | 控制器统计未定位 |
| F16 | 假色/增强斑马 | 设计 | 依赖真实取景像素域/色彩 |
| F17 | 180°快门角自动 | 设计 | 需改高性能参数，高风险；外机地址不可搬 |
| F18 | F-Log2 预览 LUT | 设计 | 像素/矩阵链；可能重复官方功能 |
| F19 | F-Log2C/LUT 槽 | 官方已支持 F-Log2C（7.10 起） | 不是本项目植入成果；LUT 注入未做 |
| F21 | 功耗/无线诊断 | 设计 | 依赖电源管理状态 |

（F20 不存在。F5/F6 属现有两条主线，不作为“别的功能”候选。）

## 6. 下一候选排序与决策（建议）

1. **先守住唯一性证据门**：任何新功能之前，继续原唯一下一步——对控制字 `format=(ctrl>>16)&3` 的消费/安全分支做 host/静态复核（不触真机）。同时把 F3 作为下一项**纯离线可见 overlay 原型**。
2. **首选新功能：F3 构图辅助（guides）**。不需要实时取景像素/传感器字段；已有 88 B 入口与 host 金标；可做专用 AArch64 桥、G1 反汇编、host 像素对拍、隔离布局。必须诚实：现有 combo 结构 `profile_from_json` 硬编码 core 7,114 B + 仅三 payload；要么另立校验器/扩展 N-payload，要么把 guides 作为新的 core 入口并重定位。无论哪种，都只能在**独立新目录**开始，不能改冻结卡。
3. **候补 F0 收敛**：F0 已是最成熟，但改 telemetry/readout 需要解决 alpha 与读数语义，价值是研发诊断而非直接用户美观。
4. **F1/F9 收口**：最稳的离线工程交付是统一流水线/防错，但不新增用户可见功能；若资源有限优先修此，避免实验卡与主线继续脱节。
5. **暂不启动**：F2 peaking（依赖真实取景 RGBA 未证）、F7 desqueeze（X-H2S 显示路径未证）、F12–F21（数据源/安全门未过）。

## 7. 当前下一步（审计后唯一入口）

- 下一工作项：① 对现有 combo ctrl 读回做 format 消费路径静态复核并写证据；② 立项 F3 专用 overlay 桥/卡候选时，先做独立目录 + G1/G2/G3 计划文档，再改代码。每轮按 AGENTS.md 新规则把最新成果同步 GitHub `main`。

## 8. 入口链接（项目内相对路径）

- 当前最新实证：`docs/242_COMBO_G3_EMULATOR_2026-12-29.md`、`docs/241_COMBO_PROBE_CARD_2026-12-28.md`
- 状态/合同：`PROJECT_STATE.md`、`CONTINUOUS_TASKS.md`、`AGENTS.md`
- 路线图与需求：`docs/120_INJECT_FW_FEATURE_ROADMAP_2026-12-23.md`、`docs/122_XH2S_COMPLAINTS_TO_UPGRADES_2026-12-23.md`
- 证据边界/继承：`docs/116_EVIDENCE_LEDGER_2026-12-23.md`、`docs/100_SESSION_INHERITANCE_AND_WAVE_DECISION_2026-12-23.md`
- 他项证据：`docs/161_OVERLAY_BRIDGE_G1_2026-12-25.md`、`docs/162_TELEMETRY_G1_2026-12-25.md`、`docs/212_READOUT_V2_ENCODE_2026-12-25.md`、`docs/225_READOUT_G3_EXECUTED_2026-12-25.md`
