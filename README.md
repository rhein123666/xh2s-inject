# X-H2S Inject · 富士 X-H2S 机内功能注入套件

---

> ## 请勿使用（DO NOT USE）
>
> **本项目处于开发中，尚未在任何真机上验证。把它装进相机有极大概率导致相机变砖（无法开机、需返厂），且可能不可逆。**
>
> 可以做的事：读文档、审计源码、在 PC 模拟器里跑。**不要**把任何产物拷进 SD 卡插进相机。
>
> 完整风险与撤除条件见 **[WARNING.md](WARNING.md)**；法律条款见 **[DISCLAIMER.md](DISCLAIMER.md)**。

---

> 仓库名 `xh2s-inject`：一个**不再局限于单一功能**的注入套件。
> 首个交付功能是**实时波形监视器**；后续同一套注入框架还会承载 peaking、构图辅助、遮幅、AF 决策核、反挤压等（见 §2）。
>
> 研究型项目：在 **Fujifilm X-H2S（固件 Ver.7.30）** 上，通过 **SD 卡 RAM-only 注入**（不刷机、不改内部 flash），在取景画面上叠加自绘 UI（首项为实时**亮度波形图 Waveform Monitor**）。
> 交付形态：SD 卡上的 `ffboot.bin` + `marble_init.bin` + payload 补丁，开机时进 RAM，钩住原厂 OSD 提交回调，画完再交回原厂显示链。

**阅读顺序**：`WARNING.md`（能不能用）→ [`STATUS.md`](STATUS.md)（活状态板，一眼看现在到哪）→ [`docs/01-overview.md`](docs/01-overview.md)（是什么）→ [`docs/02-progress.md`](docs/02-progress.md)（详细进度）→ [`docs/03-architecture.md`](docs/03-architecture.md)（怎么做的）→ [`docs/08-faq.md`](docs/08-faq.md)（常见疑问）。
>
> **当前状态（2026-12-30）：v5 固定底图 G3 模拟器 run B/C/D 全 FAIL（G3.1 画布停在恢复 dimmed 快照 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`；run C→D 吞吐退化 2.66x）；隔离 run E 等待宿主 CPU 连续 ≤40% 条件、本批未启动；真机一次未上机 —— 未测。**
> 用户 m01671 的当前主线是**波形图 + 对焦/追焦优化**；AF 门控字段 `0x4940588`（`u32[P+0x169a0]`）的写者与事件 `0x17e6`/`0x17d1` 下游有界静态追踪见 [docs/257](docs/internal/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md)、[docs/259](docs/internal/259_AF_GATE_FIELD_WRITERS_STATIC_2026-12-29.md)、[docs/261](docs/internal/261_AF_GATE_EVENT17E6_DOWNSTREAM_STATIC_2026-12-30.md)、[docs/263](docs/internal/263_AF_STATE_ALIAS_WRITERS_STATIC_2026-12-30.md)，外部结论本地交叉核对见 [docs/267](docs/internal/267_EXTERNAL_FIX1_POLARITY_CROSSCHECK_2026-12-30.md)。**0 命中 ≠ 无写者，四值（2/3/5/4）业务归属与 AF 效果/极性未证；外部 Fix1 极性方向与旧 `FIX_SPEC_730.md` 矛盾、Fix2（`36000`=`levelsens` 360.00° 电子水平角）禁止应用；尚无 AF 改善证据或可上机候选。**
> G3 的 `--patch` 是运行时等价字节注入，**不是** SD 卡启动验证；注入固件与 SD 启动链路的差距审计见 [docs/268](docs/internal/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md)（前任「唯一可交付」仅是 G1/G2 自检 + `--patch` 运行时等价注入，不是 SD 启动 patched ffboot；当前只能称离线研究用 combo 实验卡 + G3 FAIL + AF 未证 + 真机未测）。隔离窗口判定见 [docs/269](docs/internal/269_G3_ISOLATED_RUN_E_2026-12-30.md)（宿主 6 次 CPU 76/57/25/56/74/49%，未达连续 3 次 ≤40%，严格未启动 run E）。当前三层短/中/长期计划与卡点决策见 [docs/266](docs/internal/266_SHORT_MID_LONG_TERM_ROADMAP_2026-12-30.md)，实况见 [STATUS.md](STATUS.md) 和 [docs/02-progress.md](docs/02-progress.md)；**本项目不宣称「已在真机显示波形」。**

---

## ⚠️ 关于本项目：由 AI 生成（请务必先读）

**本仓库的代码、逆向分析、文档、门禁脚本、结论表述，均由 AI 助手生成**（WorkBuddy 内的 Claude 系列模型，以「高级开发工程师」专家角色执行），在仓库所有者的人工目标设定、方向决策与硬件操作下完成。

| 项 | 由谁产生 | 说明 |
|---|---|---|
| 逆向分析（地址、反汇编、调用链、页表属性） | **AI** | 基于公开固件更新包与本机反汇编/字节比对，逐条标注证据等级 |
| 注入载荷（AArch64 `no_std` 波形核 + 桥 + 探针） | **AI** | 手写汇编/内联汇编，0 FP-SIMD、0 重定位，逐条反汇编审计 |
| 打包工具与验收门禁（G1/G2/G3） | **AI** | 自查 + 独立复核，负结果也如实留档 |
| 文档（进度、路线、SOP、矛盾巡检） | **AI** | 含「已证伪」清单，不删历史正文，只追加订正 |
| 目标、优先级、是否上机、真机操作 | 人 | 用户决定做波形、决定不刷机、决定功能取舍 |

**因此：**

1. 文中所有结论都是「某人在某作用域下观测到的结果」，**不是**官方文档，也**不构成**对任何机型的保证。
2. AI 会犯错。本仓库的历史里就有大量**自我订正**（见 [`docs/06-history.md`](docs/06-history.md) 与 `docs/` 下的作废注记），请以带证据等级的最新条目为准。
3. 涉及硬件风险的操作（上机、SD 启动、任何写 flash 的念头）**必须由人复核**。本项目的立场是：**绝不给相机刷机**。

---

## 1. 这是什么

X-H2S 原厂**没有**波形图（Waveform）监看功能（同代 GFX100 II 有，X-H2S 固件里连相关字符串都搜不到）。本项目尝试用「不改固件、只改运行时内存」的方式把它加上去：

```
原厂 OSD 提交回调
      │  H_vg = 0x179f0e8  （stock: ldr x1,[x19,#0xd0]）
      ├─ 把这条指令换成 BL 0x9000000 ──► 我们的「桥」(bridge, 308 B)
      │                                      │
      │                                      ├─ 刷 D-cache（画布区间）
      │                                      ├─ blr 到波形核 wave_core（7,114 B，no_std AArch64）
      │                                      │      └─ 在 1062×281 RGBA 画布上画暗底/边框/点云/标签
      │                                      ├─ 写回 magic / rc / 计数（结果槽 0x1B000100）
      │                                      └─ 恢复寄存器，ret 回原厂下一条指令
      └─ 原厂继续把 x1 指向的画布交给 OpenVG 上传
```

关键点：**不新建显示平面、不改原厂提交参数**，只借用原厂已有的「把一块 RGBA 画布传到 OSD」的通路，把我们的像素塞进去。

## 2. 给相机加了什么功能

### 2.1 目标功能（本项目主线）

| 功能 | 状态 | 说明 |
|---|---|---|
| **亮度波形监视器**（Waveform，叠加在取景 OSD 上） | 历史 v4/v5.1 实验档曾闭环；当前 v5 固定底图 G3 FAIL（`EMULATOR ONLY`，真机未测） | 以下为历史 v4 实验档绘制元素描述，不代表当前 v5 固定底图：v4 实际绘制的元素：半透明深底（`src×55/100`）、1 px 琥珀边框、`#2EFF5A` 亮绿点云（Q8 密度着色 + Y 插值 + envelope 边缘提亮）、内置 5×7 `F-Log2C` 标签；源码另有 Parade / 矢量 / RGB 直方图模式。**v4 已移除广播 IRE 刻度与网格**；面板 `(723,182,233,50)` 右下留边 |
| **机内自诊断遥测**（hook 命中数 / render rc / format / ctrl / 帧计数 / 版本指纹） | 设计 + 载荷已做（readout V2，492 B HUD + 336 B 桥） | 真机阶段没有它就只能盲试 |
| **波形面板开关（门控）** | 模拟器双原型通过（A/C 两种） | 用标志位跳过渲染，避免污染画布 |

### 2.2 规划中的功能（见 [`docs/04-roadmap.md`](docs/04-roadmap.md)）

| ID | 功能 | 层 | 优先级 |
|---|---|---|---|
| F0 | 机内自诊断面板 | 显示 | P0 |
| F1 | 注入包版本化流水线（manifest / profiles / 门禁 / CHANGELOG） | 工具 | P0 |
| F2 | 焦点 peaking（纯整数边缘增强 + 阈值标色） | 显示 | P1 |
| F3 | 构图辅助（三分线 / 中心十字 / safe area） | 显示 | P1 |
| F4 | 电影遮幅 + 帧率/快门角提示 | 显示 | P2 |
| F5 | AF 决策核 no_std 移植（人眼/脸仲裁、对比度 AF 状态机） | 决策 | P1 |
| F6 | 假 ISO / 参考 IRE 线 / 峰值直方图 | 显示 | P1 |
| F7 | 反挤压 desqueeze（1.333× / 2×） | 显示 | P2 |
| F8 | 3D-LUT / F-Log2C 预览 | 显示 | P3（重、暂缓） |
| F9 | 固件版本指纹与防错（32 B 指纹） | 工具 | P1 |
| F10 | 遥测写回 SD 卡日志 | 工具 | P3（写卡风险，暂缓） |
| F11 | 电子水平仪读数 | 显示 | P3（数据源未定位） |

> 说明：F2–F11 目前只有设计/原型，**没有一个**在真机上验证过。别把路线图当已交付。

### 2.3 第二条主线：对焦优化（现状老实说）

对焦是并行的第二条线，**算法移植齐全，但零对齐证据**，详见 [`docs/10-af-roadmap.md`](docs/10-af-roadmap.md)。

| 项 | 现状 |
|---|---|
| 已移植模块 | 对比度 AF 控制器、人眼/脸仲裁、PDAF 网格、跟踪器、端到端编排（5 个） |
| 移植来源 | **第三方 clean-room 模型**（Sony / latent-image / GFX100S 等公开实现）逐行移植 |
| 对这些成果的 `VERIFIED` | 只对**上游源码**成立；**对 X-H2S 原厂行为 0 条对齐证据** |
| `no_std` 化 | 只覆盖 5 个模块中的 2 个；`_start` 仍是死循环烟雾入口 |
| 能否落机内 | **不能**。卡点是「H0 是谁的什么值 + 谁消费 + 栈/槽/钩字三笔账」，不是算法 |

**两个已识别的必然失效**（与真机无关，现在就该修）：

1. **栈**：AF 核需 5,616 B，而候选宿主任务栈 `tracking` 仅 2 KB、`lenscom` 6 KB ⇒ 挂错任务直接踩栈。
2. **槽**：AF `_start` 与波形守卫桥**同写 `0x1B000100`** ⇒ 两条线同卡必互相覆盖判据，且**不报错**。

**因此当前策略**：先做「**只观测不干预**」—— 把 AF 内部量读出来画到 OSD 上，**不写任何判定寄存器**。这既绕开 5,616 B 栈风险，也让真机上第一次有"看得见的东西"可验证。改对焦判定这件事，在拿到真机 dump 之前不做。

## 3. 现在的进度

四级门禁（本项目自定的验收阶梯，见 [`docs/02-progress.md`](docs/02-progress.md)）：

| 级 | 判据 | 结论 | 证据 |
|---|---|---|---|
| **G1 静态** | BL 编码可反解、`replaces` 规则、区间不重叠、0 FP/SIMD、0 重定位、桥↔核机器绑定 | **PASS** | `VERIFIED` / host（selftest 8/8、20 对常量逐字解码） |
| **G2 打包** | 整卡 < 256 MiB、与 stock 的差异全落在声明区间、逐字节 payload | **PASS**（探针卡 22/0、v4 双钩卡 34/0、v5.1 卡 33/0） | `VERIFIED` / host |
| **G3 模拟器** | hook 命中 → 桥 → `blr` → 核执行 → 写回 magic/rc → 画布出现像素 | **FAIL（v5 固定底图 run B/C/D，G3.1 画布未过；`EMULATOR ONLY`，真机未测）**；历史 v4/v5.1 实验档曾记录执行链/渲染 PASS（需一次性守卫），不代表当前 v5 固定底图 | `VERIFIED-RUN` / 模拟器 fujimod（当前详见 [docs/253](docs/internal/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md)、[docs/258](docs/internal/258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md)、[docs/264](docs/internal/264_G3_THROUGHPUT_DIAG_AND_RUN_E_2026-12-30.md)） |
| **G4 真机** | 真机 boot 后 OSD 帧里出现波形像素 | **完全未开始（且 BLOCKED：当前无真机）** | `未测` / 真机 X-H2S |

**历史范围限定**：以下六件事仅属历史 v4/v5.1 实验档（旧 probe / 一次性守卫），**不能代表当前 v5 固定底图**；当前 v5 固定底图 G3 门禁为 **FAIL**（`EMULATOR ONLY`，真机未测）。历史 v4/v5.1 实验档的六件事：

1. hook 被命中，payload 真的执行 —— 结果槽 `0x1B000100 = 0xDEADBEEF`（`VERIFIED-RUN`）。
2. 桥 → `blr` → 波形核整链跑通，核驻留未损。
3. 画布与 host 参考模型**逐字节一致**：`sha256 = a1be0ba7…0fca3`，RGB 严格差异 `0/298,422`（加一次性守卫后，`VERIFIED-RUN`）。
4. 重入定因：`H_vg` 每帧触发，同一画布被反复渲染 15 次后帧底按 `0.55^15` 消失 —— 这是此前 3.70% 残差的唯一来源（`docs/198`，`INFERRED` / 模拟器：拟合结论（N=15 与 dump 逐字节全等、`0.55^15` 量化到 0），非 call-trace 直接观测）。
5. alpha 可强制：面板内 11,650 像素全 255、面板外 0，RGB 零差异（`VERIFIED-RUN`）。
6. 门控可开关：A 原型 0 px / 793 px、C 原型 0 px / 808 px（`VERIFIED-RUN`）。

**真机侧一件都没有**：`(ctrl>>16)&3` 的 pixel format、OSD stride、OpenVG→OSD 映射、`0x6000000` 段归属，全部 `未测`。探针卡（只读 control 字）已备好，等机器。

## 4. 技术要素速查

### 4.1 关键地址（X-H2S **Ver.7.30**，不可平移到 7.31）

| 名称 | 地址 | 内容 / 用途 | 等级 |
|---|---|---|---|
| `H_vg` OSD 提交 hook | `0x179f0e8` | stock `f9406a61`（`ldr x1,[x19,#0xd0]`）→ `BL 0x95e183c6` → `0x9000000` | `VERIFIED` / host |
| 渲染桥 | `0x9000000` | 308 B（v5.1 plain） | `VERIFIED` / host |
| 帧桥 | `0x9001000` | 452 B | `VERIFIED` / host |
| overlay 桥 | `0x9002000` | 284 B | `VERIFIED` / host |
| 波形核 | `0x6000000` | 7,114 B，入口 `+0x1708` | `VERIFIED` / host |
| RGBA 画布 | `0x6100000..0x62236D8` | 1062×281×4 = 1,193,688 B | `VERIFIED` / host |
| 直方图 scratch | `0x6300000` | 4 MiB 预留，实际触碰 ~716 KB | `VERIFIED-RUN` / 模拟器 |
| 结果槽 | `0x1B000100` | magic `0xDEADBEEF` / rc / ctrl | `VERIFIED-RUN` / 模拟器 |
| 帧结果槽 | `0x1B000120` | magic / counter / reject | `VERIFIED-RUN` / 模拟器 |
| 门控标志 | `0x6800000` | 0 = 跳过渲染 | `VERIFIED-RUN` / 模拟器 |

> **v5 固定底图补充（当前主线）**：core 7,086 B SHA `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`、双桥 SHA `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f`；上表 308 B 桥 / 7,114 B 核为 v5.1 plain/combo 历史值，尚无新卡镜像。
>
> 地址为什么会「在 RAM 里」：卡镜像从 SD 加载后，guest 仍按物理地址访问；`0x9000000`、`0x1B000100` 都在 stock 镜像跨度之外，因此 `replaces` 必须为 `null`；而 `0x6000000` 段（v4 布局的 `0xF4A000` 在镜像跨度内）必须带 stock 原字节 sha256 作为 `replaces`。这条规则是源码硬约束（`ram_patch.rs`）。

### 4.2 平台事实

- OS：**ThreadX**（Cortex-A5x-SMP，ARM G5.9.5.5），任务封装 `0x17edb98`。
- cache：全镜像的 `dc/ic` 系统操作只在 `0x584xx..0x5bcxx`（BL 区），应用区 0 处 → **驻留代码无需自刷 I-cache；运行时写像素必须自刷 D-cache**（`dc cvac` + `dsb`）。
- 结果槽语义**随 payload 变**：`+4` 可能是 rc，也可能是 ctrl0 —— 读 dump 前必须知道是哪个包。

### 4.3 卡与启动

- 交付形态：**RAM-only / SD-boot**。Slot2（SD）、FAT32、根目录 `marble_init.bin` + `ffboot.bin`（+ `FWUP0027.DAT`）。
- 进入 SD-boot（社区一台 7.30 记录，`CITED`）：关机 → 按住 `ISO` + `录像键` → 按电源 → 绿灯出现后松手 → 约 12 s 进界面。
- **绝不刷机**：XP5 bootloader 强制 ECDSA P-256 签名校验；有 X-H1「校验和全 MATCH 仍硬砖」先例。校验和 ≠ 签名。

## 5. 仓库结构

```
.
├── README.md                  # 本文件（中文主文档）
├── STATUS.md                  # 活状态板：门禁/硬事实/卡产物/未闭合/下一步
├── README.en.md               # English summary
├── DISCLAIMER.md              # 法律与风险声明（必读）
├── CHANGELOG.md               # 版本与证据等级变更
├── docs/
│   ├── 01-overview.md         # 项目目标、边界、为什么不刷机
│   ├── 02-progress.md         # G1–G4 详表：已证实 / 未闭合 / 已证伪
│   ├── 03-architecture.md     # 显示链逆向、hook 选择、内存布局、cache 语义
│   ├── 04-roadmap.md          # F0–F11 功能与 v0.3→v1.0 版本路线
│   ├── 05-real-device-sop.md  # 真机上机 SOP（探针卡优先、改名反证、判停表）
│   ├── 06-history.md          # 时间线 + 本项目犯过的错与订正
│   ├── 07-glossary.md         # 术语表（XP5/OSD/H_vg/replaces/门禁…）
│   ├── 08-faq.md              # 常见问题（能用吗 / 会砖吗 / 为什么只支持 7.30）
│   ├── 09-wave-limits.md      # 波形线还剩什么：8 件离线可做 + 7 件必须等真机
│   ├── 10-af-roadmap.md       # 对焦线：真实强度、缺口、12 条"没想到"、栈/槽冲突
│   ├── 11-slot-map.md         # 结果槽分配表：谁写哪 4 字节、magic 分离、冲突清单
│   └── internal/              # 原始研究日志归档（59 份，含失败记录，见其 README）
├── src/
│   ├── payloads/              # 可公开的小载荷源码（no_std AArch64）
│   │   ├── control_dump.rs    # 48 B：只读 OSD control 字（探针）
│   │   ├── hook_magic.rs      # 104 B：magic 写回（L4/L5 闭环验证）
│   │   └── link.ld            # 扁平二进制链接脚本
│   └── wave_core/             # 波形核源码（v4）：7,114 B 卡内镜像（实编 6,862 B）no_std，0 FP/SIMD、0 重定位
│       ├── src/lib.rs         # 暗底/边框/密度着色点云/Y 插值/直方图条/F-Log2C 标签（无 IRE 刻度、无网格）
│       ├── src/payload_entry.rs
│       ├── Cargo.toml · Cargo.lock · link.ld
│       └── tools/             # disasm_check.py（指令集/重定位自检）· host_parity.py（host 对拍器）
├── tools/README.md            # 门禁脚本清单与用法（大脚本不入库）
└── firmware/README.md         # 为什么本仓库不含任何固件/ROM/卡镜像
```

## 6. 怎么验证（自己跑一遍）

本仓库**不含**任何固件、boot ROM 或卡镜像（见 [`firmware/README.md`](firmware/README.md)）。要复现，需要自备：

1. 自己的 X-H2S **Ver.7.30** 固件更新包（官方渠道），以及一台**你自己拥有**的机器；
2. 社区模拟器 `fujimod`（justjake/fujimod，MIT/Apache 类许可，见其仓库）用于 G3；
3. AArch64 工具链（`aarch64-unknown-none`）+ `cargo`（`-j 2`，别和模拟器同时跑）。

门禁顺序（本项目铁律）：

```
G1 静态（反汇编 + 常量逐字解码 + 内存预算）
  └─► G2 打包（整卡 diff 只允许声明区间 + replaces 规则 + 256 MiB）
        └─► G3 模拟器（magic 写回 + 画布 sha 对比 host 参考模型；≥8 guest s 完整预算，当前 v5 固定底图 FAIL）
              └─► G4 真机（唯一判据：OSD 帧里真的出现波形像素）
```

G3 离线只读准出校验器：`python tools/check_g3_pass.py <run_dir>`（21 项只读校验，PASS=0 / FAIL=1；`EMULATOR ONLY`，不改门禁脚本或核心字节、不触真机/SD/固件 DAT，详见 [tools/README.md](tools/README.md)）。

任一阶段不过，不得进入下一阶段；**G1/G2 的 PASS 不能外推为「卡能上机工作」**。

## 7. 证据分级（本仓库强制）

| 等级 | 含义 |
|---|---|
| `VERIFIED-RUN` | 本机实测：命令退出码 / dump 字节 / 运行时寄存器 |
| `VERIFIED` | 亲读静态字节 / 反汇编 / 静态验收逐项 PASS |
| `CODE` | 源码或指令编码语义直接定义 |
| `INFERRED` | 由已证实证据推断，未直接观测 |
| `未测` | 无证据 |
| `已证伪` | 被后续实测或源码否定（本文保留，不删） |
| `CITED` | 外部/社区记录，禁止外推为本机真机结论 |

**每条结论必须带作用域**：`真机 X-H2S` / `模拟器 fujimod` / `host` / `社区他机`。社区说的「VERIFIED」和本项目的「VERIFIED」不是一回事。

## 8. 路线图

- **v0.3.0 研究基线**：波形核 + vg 桥 + hook（历史 v4/v5.1 单次 probe，不代表当前 v5 固定底图）
- **v0.4.0**：manifest / profiles / 门禁 / CHANGELOG 流水线化（F1、F9）
- **v0.5.0**：机内遥测面板（F0）+ 探针卡独立成卡
- **v0.6.0**：peaking / 构图辅助 / 遮幅（F2–F4）
- **v0.7.0**：AF 决策核（F5）+ 假 ISO / IRE（F6）
- **v1.0.0**：**真机 G4 通过后**的首个「宣称可用」版本

## 9. 免责与法律

- 本项目**不包含、不分发**任何富士胶片固件、boot ROM、密钥或受版权保护的二进制；不提供绕过签名校验的方法。
- 仅用于**你自己拥有的设备**上的研究、学习与互操作性探索。刷机被明确列为**禁止项**（不可逆、且本项目的方案不需要它）。
- 一切操作风险自负。因使用本项目导致设备损坏、保修失效、数据丢失，作者不承担责任。
- 与 FUJIFILM 无任何关联，未获其授权或背书。商标归各自所有者。
- 完整条款见 [`DISCLAIMER.md`](DISCLAIMER.md)。

## 10. 致谢

- `justjake/fujimod` 与 `openfugaku-tools`：XP5 模拟器、卡打包与 `replaces` 机制的基础设施。
- `Riho-He/open-gfx100ii`（GFX100 II 波形研究）：方法论参照（30 ms 触发、Cave PC 重编码、指纹防错）。**其地址不可平移到 X-H2S**。
- FFmpeg / openrv-web 等成熟 scope 实现：波形算法与色彩矩阵的规范来源。

---

**一句话总结**：当前 v5 固定底图 G3 run B/C/D 全 FAIL（模拟器 + 宿主 CPU 争用，吞吐 2.66x 退化、画布恒为恢复快照，隔离 run E 待宿主 CPU ≤40% 条件）；历史 v4/v5.1 单次 probe 曾达参考模型逐字节一致；G3 `--patch` 不是 SD 启动验证；真机零、未测。
