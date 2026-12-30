# docs/internal · 原始研究日志（归档，可能已被后续结论取代）

本目录是**内部研究文档的原样拷贝**，保持原编号、原文风、原始路径（`E:/...`）。它们不是给读者看的入门材料，而是**证据链本身**：每一份都带日期、证据等级、作用域，以及被推翻时的订正注记。

## 收录清单

> 最后同步：**2026-12-30**。当前目录共 **59 份**内部文档（不含本 README）；下表只是入口样例，不是完整清单。最新证据见 `263_AF_STATE_ALIAS_WRITERS_STATIC_2026-12-30.md`（A/B/C 有界 0 命中≠无写者，P=P2 仍 INFERENCE，转向 `0x345aeec` 三路 P 选择收敛）、`268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md`（前任「唯一可交付」仅 G1/G2 + `--patch` 等价注入，当前只能称离线研究用 combo 实验卡 + G3 FAIL + AF 未证 + 真机未测）、`269_G3_ISOLATED_RUN_E_2026-12-30.md`（宿主 6 次 CPU 76/57/25/56/74/49%，未达连续 3 次 ≤40%，严格未启动 run E）、`264_G3_THROUGHPUT_DIAG_AND_RUN_E_2026-12-30.md`（run C→D 吞吐 101.0354→268.5942 host s/guest s = 2.66x，退化全在 guest 1.442 s 后，源 `run_report.rs:139`，未启动 run E，G3 仍 FAIL）、`265_FUJIFILM_TRACKING_2026-12-30.md`（12-29 增量 5 条：Fix1 极性反转 NOP=CONSERVA、Fix2 被否 levelsens 360.00°、Unicorn 7.30 pixel-identical 不建模 AF、放弃闭源 FUJIMOD.BIN、OpenGateXT5 v0.4.0；官方无新增）、`267_EXTERNAL_FIX1_POLARITY_CROSSCHECK_2026-12-30.md`（本地 7.30 交叉核对：门控 SHA `283b2440…d7aa`、NOP 后 APP SHA `9a356f38…92f4`；Fix2 五处 `36000` 在 OS stream_00 属 360.00° 水平角，禁止应用；四值 2/3/5/4 消费与外部二值简化有粒度差异，`+0x149a0` 为笔误）、`266_SHORT_MID_LONG_TERM_ROADMAP_2026-12-30.md`（PLAN ONLY，短/中/长期三层路线图与卡点决策表，不追加 116）、`261_AF_GATE_EVENT17E6_DOWNSTREAM_STATIC_2026-12-30.md`（事件 `0x17e6` 下游 `P+0x169a0` 指针消费有界静态追踪，间接写 0 命中、四值消费端，`STATIC ONLY`）、`262_G3_ENV_READINESS_OR_RUN_E_2026-12-30.md`（宿主负载 68%/39%/58%，第 3 次 58% > 40% 故未启动 run E，G3 仍 FAIL）、`260_FUJIFILM_TRACKING_2026-12-29.md`（2026-12-29 外部情报 4 条新增，均真机未测/不可平移）、`259_AF_GATE_FIELD_WRITERS_STATIC_2026-12-29.md`（`0x4940588` 写者有界静态追踪，直接 str 写者 0 条、P 派生 7 处全为读，STATIC ONLY）、`258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md`（G3 8 s/720 s 仍撞 wall-clock-limit、吞吐退化 2.66x，核心结论见文内）、`257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md`（AF Fix1 门控字段绝对落点 `0x4940588` 与同字第二消费者，STATIC ONLY）、`256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md`（G3 5 s/480 s 预算扩展 C 仍撞 wall-clock-limit，订正 255 的 5 s/480 s 口径）、`255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md`（frame 桥尾部提交路径静态核对与本机查看器，§5/§6 已订正）、`254_AF_FIX1_STATE_PATH_STATIC_VERIFY_2026-12-29.md`（AF `0x3328500` 状态路径静态复核与索引口径勘误）、`253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md`（v5 双桥同步与 G3 模拟器验证，G3.1 FAIL）、`252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md`（v5 固定底图 AArch64 核心与桥静态绑定，§3 已订正）、`241_COMBO_PROBE_CARD_2026-12-28.md`、`242_COMBO_G3_EMULATOR_2026-12-29.md`、`243_FULL_AUDIT_AND_NEXT_CANDIDATE_2026-12-29.md`、`244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md`、`245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md`、`246_AF_FIX1_EVENT_17D1_WRITER_CHAIN_2026-12-29.md`（event 0x17d1 写者链）、`247_AF_FIX1_CALLER_CFG_CORRECTION_AND_PARENTS_2026-12-29.md`（调用者 CFG/入口订正）、`248_AF_FIX1_DISPATCHER_TABLE_LINK_2026-12-29.md`（41 行状态分发表，顶部已加 249 订正）、`249_AF_FIX1_DISPATCHER_STATE_TRANSITIONS_2026-12-29.md`（状态字写者、状态转移与布局因果订正）、`250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md`（G3 47 px 差异归因与逐字节 parity）与 `251_WAVE_IDEMPOTENT_BACKDROP_HOST_EVAL_2026-12-29.md`（幂等/固定底图 host 对照评估）；`STATUS.md` 的 2026-12-30 段为当前状态。

| 文件 | 内容 | 为什么值得留 |
|---|---|---|
| 263_AF_STATE_ALIAS_WRITERS_STATIC_2026-12-30.md | 方向 A `0x344e734..0x344fc8c` 四分支体与一级被调 0 条 T(`P+0x169a0`) 派生 store、写 2 归 Q+0；B 1,328 个常量作者候选 0 命中；C 事件 `0x17de`→OS 接收端未见回写 P 字段（原语 `0x4ff80` 在切片外）；有界 0 命中≠无写者，P=P2=`0x4940588` 仍 INFERENCE（P 三选一） | STATIC ONLY / v7.30；转向有界核对 `0x345aeec` 三处调用点 `0x32e0e70`/`0x3327a9c`/`0x33f6250` 的上级触发条件，判定运行时 P 选择；真机 NOT TESTED |
| 268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md | 只读差距审计：前任「唯一可交付」仅是 G1/G2 静态自洽 + 模拟器 `--patch` 运行时等价注入（含卡内不存在的 1,193,688 B 合成 seed），不是 SD 启动 patched ffboot；当前只能称离线研究用 combo 实验卡 + G3 FAIL + AF 未证 + 真机未测；`card_out_r2` SUPERSEDED | 收窄「可用注入固件」口径，列出 G3/SD 启动/AF/G4 四处硬阻塞；不构成可刷机包，真机 NOT TESTED |
| 269_G3_ISOLATED_RUN_E_2026-12-30.md | 宿主 6 次 CPU 采样 76/57/25/56/74/49%（`fujimod-emulator.exe` 6 次均为无），最大连续 ≤40% 计数仅 1，未达连续 3 次 ≤40%，严格未启动 run E；无新 dump/RESULT/SHA/吞吐/cut、无悬挂进程 | 记录隔离窗口条件决策与未启动原因，避免污染吞吐；G3 仍 FAIL，`EMULATOR ONLY`，真机 NOT TESTED |
| 264_G3_THROUGHPUT_DIAG_AND_RUN_E_2026-12-30.md | run C→D 吞吐 101.03544561138668→268.5941500576701 host s/guest s（2.6584x，`run_report.rs:139` 定义）；前段 first_frame 0.9508x / shooting_screen 0.9732x，退化全在 guest 1.442 s 后（后段 4.4561x），guest 总指令/guest s 0.9419x、pl022 0.8221x；基线 patch/core/bridge/camera/env/DUMP 与 7/9 dump SHA 一致；CPU 08:49 90%、08:51:59 11%，未启动 run E、无悬挂进程 | `VERIFIED` 日志/算术 + 模拟器源码；`EMULATOR ONLY`，G3 仍 FAIL，真机 NOT TESTED |
| 265_FUJIFILM_TRACKING_2026-12-30.md | 12-29 外部增量 5 条：`arrebolmedia/xh2s-cine-mod` HEAD `991dd91…` Fix1 极性「NOP=CONSERVA 测量」、Fix2 否決（36000=levelsens 360.00°）、`be26656…` Unicorn 7.30 stock 与 +Fix1 pixel-identical 且不建模 AF、`38843a8…` 放弃闭源 FUJIMOD.BIN、OpenGateXT5 v0.4.0 `.GCSV`；官方无新增 | `PUBLIC REPO` / `OFFICIAL` 离线只读；全部对 X-H2S 真机未测 / 不可直接平移 |
| 266_SHORT_MID_LONG_TERM_ROADMAP_2026-12-30.md | 整合 docs/100/120/122 与 250–267 的 PLAN ONLY 三层路线图：§1 短期 S1–S3、§2 中期 M1–M4、§3 长期 L1–L5、§4 历史目标作废对照、§5 三层唯一下一步、§6 卡点→计划项→准出/转向决策表 | 计划文档非新证据，不追加 116；静态/模拟器与真机严格分层，G4 仍 BLOCKED |
| 267_EXTERNAL_FIX1_POLARITY_CROSSCHECK_2026-12-30.md | 本地 7.30 APP `0x3448350..0x344837c` SHA `283b2440…d7aa`、`0x3448360 e0 00 00 54 b.eq #0x344837c`、NOP 后 APP SHA `9a356f38…92f4`；`b.eq` 侧须过 `[ctx+0x3408]==0`、`u32[P+4]∈{0,7}`、`s16[Q+0x1c]>1` 才进 `0x34483a8..0x34483f0` 5 点 `2`/`0x800` 写入，方向与 NOP=CONSERVA 一致、与旧 `FIX_SPEC_730.md` 矛盾；Fix2 五处 `#0x8ca0=36000` 在 OS stream_00（`0x17021fc` 等）伴 `0x7482296b` 模 36000 与 `levelsens`，属 360.00° 水平角，禁止应用；本地四值 2/3/5/4 与外部二值简化有粒度差异，`+0x149a0` 笔误应 `+0x169a0` | `VERIFIED` 本地静态字节/反汇编 + `INFERENCE`/`CITED`；AF 效果/极性/归属/真机 UNTESTED |
| `261_AF_GATE_EVENT17E6_DOWNSTREAM_STATIC_2026-12-30.md` | 事件 `0x17e6`/`0x34498b0`→`0x344958c` 下游指针消费有界静态追踪：`[sp,#0x58]` 0 reload/0 作 store 基址；消费者 `0x344e734` 读 `x20=P+0x169a0`（P2=`0x4940588`）并 `cmp w0,#2/#3/#5/#4`；`0x344e734..0x344fc8c`（1366 ins/147 store）与 6 个一参被调间接写 0 命中，排除写常量 2 到 Q 的假阳性 | 按界穷尽 docs/259 §6 唯一下一步且为负结果；显式声明 0 命中≠无写者与 4 项边界，给出方向 A/B/C；`STATIC ONLY`/v7.30，AF 归属未证、真机 NOT TESTED |
| `262_G3_ENV_READINESS_OR_RUN_E_2026-12-30.md` | 宿主 G5400 三次 CPU 采样 68%/39%/58%（均值约 55%，DSH NEXT/dwm/Intel/Edge/火绒，无 `fujimod-emulator.exe`）；因 58% > 40% 未启动 run E，G3 基线仍 run D `FAIL`（wall-clock-limit，268.5942 host s/guest s，G3.1 `125b102f…` ≠ golden `1758d7ab…`） | 记录环境门禁条件决策与未启动原因，避免再次污染吞吐；`VERIFIED` HOST + 引用 `VERIFIED-RUN`；`EMULATOR ONLY`，真机 NOT TESTED |
| `260_FUJIFILM_TRACKING_2026-12-29.md` | 2026-12-29 有界增量外部情报 4 条新增（OpenGateXT5 v0.3.0 / ocf-archive X-H2S v7.49 工具 / Fujifilm 12-14 官方修改固件警告 / openfugaku-tools#1526），含去重与未覆盖清单 | 区分外部一手与二手来源；全部对本项目的 X-H2S 为真机未测 / 不可直接平移，仅作风险与方法学背景 |
| `259_AF_GATE_FIELD_WRITERS_STATIC_2026-12-29.md` | 有界追 `0x4940588` 写者：Pass A/B/C 约 11 万条解码窗口、无全局 CFG，精确命中 1 条 LOAD、直接 str 写者 0、索引 store 候选 0；新发现 P 派生精确地址形成与 spill（事件 0x17e6），7 处 P 派生访问全为读 | 收窄写者搜索并显式列出 0 写者负结果边界；`STATIC ONLY` / v7.30，AF 归属未证、真机未测，唯一下一步追事件 0x17e6 下游指针消费 |
| `258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md` | 8 s/720 s `run_g3_v5core_d` 仍撞 `wall-clock-limit`（guest 2.601 s / wall 698.6133843 s / 268.5942 host s/guest s，较 run C 退化 2.66x），G3.1 画布仍 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`，精确 cut row 222/x=382、`hist_sum=13224232`；记录本机查看器 8 s/720 s 状态 | 记录预算扩大未解决与吞吐退化主变量；`VERIFIED-RUN` / `EMULATOR ONLY`，G3 仍 FAIL，真机未测，唯一下一步为隔离负载后在 ≤~101 host s/guest s 重跑或先定位退化来源 |
| `257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md` | Fix1 门控 `cmp w1,#2` 读全局 u32 `0x4940588`，同字第二消费者 `cmp w0,#4` ⇒ 多值状态/枚举；有界负结果不称无写者；工具链更正 Python 3.13.17 + Capstone 5.0.7 | 收窄 AF Fix1 门控字段绝对落点；`STATIC ONLY` / v7.30，业务命名与 AF 归属未证，真机未测 |
| `256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md` | 5 s/480 s `run_g3_v5core_c` 仍撞 `wall-clock-limit`（guest 4.637 s / wall 468.5013613 s / 101.0354 host s/guest s），G3.1 画布仍 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`，订正 255 的「正确最小修复」口径与查看器默认待办 | 记录预算侧失败与口径订正；`VERIFIED-RUN` / `EMULATOR ONLY`，G3 仍 FAIL，真机未测，唯一下一步为 run D（8 s/720 s） |
| `255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md` | frame 桥 `rc==0` 后刷缓存并 `blr x16(0x18a2fd4)` 把画布作为源提交给 OS，不写画布；本机 v5 查看器 49773 上线并修正 5 s/480 s 默认 | 排除「完成后恢复快照」候选；`STATIC ONLY` + HOST OVERLAY，真机未测 |
| `254_AF_FIX1_STATE_PATH_STATIC_VERIFY_2026-12-29.md` | `0x3328500` 无静态调用者、索引口径勘误、caller1/2 门控、两个 CFG switch 与五 handler 精确 `(w19,w27)`、`mov w0,#2` 无直接消费 | 订正 docs/248/249 的因果与索引口径；`STATIC ONLY`/v7.30，无 AF 改善证据 |
| `116_EVIDENCE_LEDGER_2026-12-23.md` | 证据总账：里程碑 M1–M10、关键地址表、必须继续标"未测"的 U1–U11、禁止重试清单 | 一张表看清"哪些结论硬、哪些是推断" |
| `244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md` | 外部 AF 线索（Fix1/Fix2）与本地 7.30 原字/反汇编复核 | 区分外部 CITED 与本地静态 VERIFIED；尚非 AF 改善证据 |
| `246_AF_FIX1_EVENT_17D1_WRITER_CHAIN_2026-12-29.md` | event 0x17d1 发送 wrapper、三直接调用者、OS 接收/复制到 ctx 的写者链 | 闭合写者来源并订正 245 §6 的解释；仅 host 静态，不证业务语义或 AF 效果 |
| `247_AF_FIX1_CALLER_CFG_CORRECTION_AND_PARENTS_2026-12-29.md` | 直接 CFG 复核真实 caller 入口/返回路径，作废 246 的两个邻接配对，并登记 7 个直接父调用 | 订正“首个 ret 即终点/邻接入口即函数”的自动化陷阱；仅 host 静态，不证触发或 AF 效果 |
| `248_AF_FIX1_DISPATCHER_TABLE_LINK_2026-12-29.md` | 41 行并行表调度器 `0x32a0b70` 逐条语义，P1/P2 归属第 27/32 行主 handler 表，5 个父调用点 +8 精确命中对应表项且记录字节可达 | 把孤立指针簇与父调用链接入同一状态机；仅 host 静态，不证运行时命中、语义或 AF 效果 |
| `249_AF_FIX1_DISPATCHER_STATE_TRANSITIONS_2026-12-29.md` | 订正 `0x3328570` 为空 `ret` stub，跟踪三张 u16 表写者，反推 5 个 P1/P2 handler 的 `(w19,w27)` 状态组合，并把 248 的「+8 命中」订正为代码布局相邻 | 闭合状态机因果与订正布局误读；仅 host 静态，不证运行时命中、语义或 AF 效果 |
| `250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md` | 用 `wave_core_v4` host 参考实现连续渲染同一 seed，15 次 = observe dump、26 次 = combo dump（逐字节），把 47 px 差异归因为 `dim_backdrop` 累积非幂等调暗 | 闭合 docs/242 遗留差异并暴露高频重入压暗底图风险；`VERIFIED` / host overlay，输入为既有 emu dump，真机未测 |
| `251_WAVE_IDEMPOTENT_BACKDROP_HOST_EVAL_2026-12-29.md` | 三变体 host overlay 对照：仅改两个 KEEP_Q100 常量不幂等（约 26 次收敛），固定底图 46,600 B 快照 pass1..30 逐字节幂等；订正 docs/250 §3 | 明确非幂等双来源与最小改动边界；`VERIFIED` / host overlay，未编译 AArch64、未进模拟器/卡、真机未测 |
| `252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md` | v5 固定底图 `no_std` AArch64 核心（7086 B、30 遍逐字节等于 C golden）与桥静态绑定；§3 已按 253 订正快照头 `0x63AEEFA4` 并补双桥同步要求 | `VERIFIED` / host overlay + 静态；模拟器 G3 见 253，真机未测 |
| `253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md` | frame 桥与 combo 桥 `0xE1→0xF5` 同步、V5.10 静态门、`run_g3_v5core_b` 的 G3.2–G3.5 PASS 与 G3.1 画布 FAIL 精确诊断 | 记录双桥漂移陷阱与快照头订正；`EMULATOR ONLY`，不标 G3 PASS，根因待 `g31-diag`，真机未测 |
| `245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md` | AF Fix1 的 ctx、事件分发、P/Q/R 源块与更新泵静态追踪；§6 为头块直接访问与 raw 字面量有界扫描 | 只读 Capstone；21条直接读/0写等均为受限负结果，未排别名/spill/运行时写，未证字段语义或 AF 效果 |
| `172_CARD_V5_LAYOUT_2026-12-25.md` | v5 布局：core/画布/scratch 全搬到可写 RAM，20 对 `movz/movk` 重映射 | 现行卡的地址来源，含两处"任务书算术错了"的订正 |
| `190_STATUS_ONEPAGER_2026-12-25.md` | 现状一页纸（第一版） | 四级阶梯表 + 两条路线对比 |
| `192_REAL_DEVICE_SOP_V5_2026-12-25.md` | 真机 SOP（现行版） | 前置硬门槛、改名反证、探针卡、四级判据、判停表 |
| `198_RESIDUAL_BACKDROP_2026-12-25.md` | 3.70% 残差定因：不是算法错，是重入（`0.55^15`） | 本项目最典型的一次"看起来像 A、其实是 B" |
| `207_RUN_INDEX_2026-12-25.md` | 17 个模拟器 run 建档（PASS 11 / FAIL 4 / 作废 1 / 未文档化 1） | 失败的 run 比成功的更有信息量 |
| `211_DOCS_CONSISTENCY_2026-12-25.md` | 22 条文档矛盾巡检 | 其中 0 条是"两处实测互斥"，全是过期/抄错 → 数据自洽，问题在同步 |
| `217_STATUS_ONEPAGER_V3_2026-12-25.md` | 现状一页纸（第三版） | 与 190 对照，能看出两天里结论怎么变的 |
| `219_DAILY_INDEX_2026-12-25.md` | 单日成果索引 | 展示"一天推进了哪些层" |

## 阅读须知（很重要）

1. **这些文档会互相矛盾，而这是故意的**：结论被推翻时不删正文，只在原处加「订正 YYYY-MM-DD（依据 …）」或「已作废」。所以同一件事在不同文档里可能有两个说法 —— **以日期最新、且带 `VERIFIED-RUN` / `VERIFIED` 的为准**。
2. **路径不可直接使用**：文中 `E:/AIWorkspace/...` 是本机路径，仓库里没有对应的卡镜像、dump、日志（见根目录 `firmware/README.md`）。
3. **编号不连续**：内部文档有 200+ 份，这里只挑了 9 份，编号缺口是正常的。
4. **不许把它们当权威**：它们是工作记录，不是规范。对外可引用的表述以 `README.md` 与 `docs/01–06` 为准；那些是重新组织过、去掉了过期结论的版本。

## 和 `docs/01–06` 的关系

`docs/01–06` 是**整理版**（给人看，结论收敛，矛盾已消解）；
`docs/internal/` 是**原始版**（给验证用，含时间戳、原始命令、失败记录）。
两者冲突时，**以整理版为准**；如果整理版某个结论让你怀疑，回到这里的原始记录查它的出处。
