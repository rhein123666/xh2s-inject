# 356 · 10 GiB 内存门禁口径歧义、低内存开关只读核查与三路径对比（STATIC/READ-ONLY AUDIT ONLY / X-H2S v7.30 / 真机 NOT TESTED）

> **口径与红线**：`STATIC/READ-ONLY AUDIT ONLY / X-H2S v7.30 / 真机 NOT TESTED`。本文件仅做只读溯源、字符串/源码核查与方案对比；**未启动 `fujimod-emulator.exe`、未跑 G3、未补丁/打包/写 SD、未触真机或原件、未改旧文档/116/状态文件、未提交或推送 GitHub、未生成图片**。新建前已核对 `research-history/docs/` 下无 `356_` 同名文件。核查时间：2026-12-31 10:21–10:29（+08:00）；脚本与输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r51_mem_gate/`。
>
> **不自行改判或放宽**：两处门槛表述的歧义仅列明事实与待用户拍板的澄清文案；G3 FAIL、G4 BLOCKED、真机 NOT TESTED 与既有门禁状态在本文件内一律不变。

## §1 两处门槛表述的精确溯源与歧义结论

### 1.1 逐行原文与日期

| 处 | 精确位置 | 原文（摘录） | 日期 |
|---|---|---|---|
| ① 物理口径 | `E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/323_HOST_RESOURCE_GATE_STRUCTURAL_2026-12-30.md:25` | 「用户设定门禁：`CPU 连续 3 次 ≤40% ∧ 无模拟器进程 ∧ 空闲内存 ≥10 GiB`。」 | 2026-12-30（采样 15:26:19/26:49/27:19；文件 15:29；SHA `c8a34fc0…9f5a1`） |
| 同上 | `docs/323:31` | 「空闲内存 ≥10 GiB \| 1.451 / 0.748 / 1.818 GiB；宿主可见物理总量仅 **7.85 GiB** \| **FAIL（结构性不可能）**」 | 同上 |
| 同上 | `docs/323:33` | 「在本机**物理总量 7.85 GiB < 10 GiB** 的条件下，「空闲内存 ≥10 GiB」即使 CPU 完全空闲、零进程占用也无法满足（理论上限比阈值至少低 2.15 GiB）；因此门禁不通过**不是暂时负载波动**，也不可能因「等待内存回升」而转为通过。」 | 同上 |
| 同上 | `docs/323:34` | 「门禁不得自行放宽或改写；仅在**更换更高内存宿主**、或**用户显式修订判据并给出新依据**时，才可重新评估本项。」 | 同上 |
| 同上 | `docs/323:39` | 「若确需动态验证，须**先向用户报告此结构性限制**……由用户决定更换宿主或显式修订判据后再评估。」 | 同上 |
| ② 提交口径 | `E:/AIWorkspace/projects/XH2S_firmware/CONTINUOUS_TASKS.md:567` | 「动态侧仅在宿主 CPU 连续 3 次 ≤40%、无 `fujimod-emulator.exe`、**空闲提交 ≥10 GiB** 且显式授权后先跑 docs/285 §2 无 `--actions` 基线与最小按键序列对照，或 docs/289 §3 单次官方动态 `picture` + `FUJIMOD_WAVEFORM=1` 冒烟」 | 2026-12-30 第22轮第三批（段标题在 `:560`） |
| 同上 | `CONTINUOUS_TASKS.md:579` | 「动态侧仍须先满足宿主 CPU 连续 3 次 ≤40%、无 `fujimod-emulator.exe`、**空闲提交 ≥10 GiB** 且获显式授权。」 | 2026-12-30 第22轮第三批增补（段标题在 `:572`） |
| 同上 | `E:/AIWorkspace/projects/XH2S_firmware/PROJECT_STATE.md:484` | 「动态动作须先满足 CPU 连续 3 次 ≤40%、无 `fujimod-emulator.exe`、**空闲提交 ≥10 GiB** 且获显式授权……」 | 2026-12-30 第22轮第三批 |
| 同上 | `PROJECT_STATE.md:500` | 「动态侧须先满足宿主 CPU 连续 3 次 ≤40%、无 `fujimod-emulator.exe`、**空闲提交 ≥10 GiB** 且获显式授权。」 | 2026-12-30 第22轮第三批增补 |
| ③ 复核文档 | `docs/352_G3_GATE_WITNESS_PREADUDIT_2026-12-31.md:55` | 逐行引用 `docs/323:25,33,34` 原文「空闲内存 ≥10 GiB」 | 2026-12-31 10:00–10:03 |
| 同上 | `docs/352:56` | 引述「`CONTINUOUS_TASKS.md:560,572` 与 `PROJECT_STATE.md:478,494` 原文：『……空闲提交 ≥10 GiB 且获显式授权』」 | 同上 |
| 同上 | `docs/352:57` | 「按 docs/323『空闲内存 ≥10 GiB』口径本机仍结构性 FAIL；按『空闲提交 ≥10 GiB』单采样虽 ≥10 GiB，但**不可自行替代或放宽原文门槛**，且未连续 3 次采样、无显式授权。」 | 同上 |

- **行号勘误（仅记录，不改旧文）**：`docs/352:56`（及本次任务书引述）所标 `CONTINUOUS_TASKS.md:560,572`、`PROJECT_STATE.md:478,494` 实为**小节标题/限定行**；「空闲提交 ≥10 GiB」的真实原文行是 `CONTINUOUS_TASKS.md:567,579` 与 `PROJECT_STATE.md:484,500`。`docs/352:57` 的单次采样为 `fujimod-emulator.exe` 进程 0、`LoadPercentage=32`、可见物理总量 7.85 GiB、可用物理 1.352 GiB、可用提交 12.555 GiB。

### 1.2 歧义结论

**构成实质口径歧义，且不是单纯笔误**：`docs/323`（2026-12-30 15:29，固化「用户设定门禁」原文并作结构性不可能判定）写的是**空闲物理内存 ≥10 GiB**；同日稍后离线同步批次写入 `CONTINUOUS_TASKS.md:567,579` 与 `PROJECT_STATE.md:484,500` 的「唯一下一步」却写成**空闲提交（commit）≥10 GiB**。两者在 Windows 上是不同计数器（`Win32_OperatingSystem.FreePhysicalMemory` vs `FreeVirtualMemory`，后者含页面文件配额），在 7.85 GiB 物理宿主上会得出**相反结论**（结构性 FAIL vs 单采样 PASS）。`docs/352:57` 已明确「不可自行替代或放宽」，故本轮不判定哪一口径为准。

### 1.3 两口径差异与当前实测达成情况

| 口径 | 计数器与含义 | 理论上限（本机） | docs/352 单采样（2026-12-31 10:00–10:03） | 本轮单次只读采样（2026-12-31 10:29:14） | 当前达成 |
|---|---|---|---|---|---|
| 物理空闲 ≥10 GiB | `FreePhysicalMemory` 空闲物理 RAM，不含页面文件 | 可见物理总量 7.85 GiB < 10 GiB，上限至少低 2.15 GiB | 总量 7.85 / 可用物理 1.352 GiB | 总量 7.85 / 可用物理 2.220 GiB | **结构性 FAIL**（零占用也不可能；不因采样波动改变） |
| 空闲提交 ≥10 GiB | `FreeVirtualMemory` = 提交上限 − 已提交字节；提交上限 21.85 GiB（物理 + 页面文件） | 21.85 GiB，可能 ≥10 GiB | 可用提交 12.555 GiB | 提交上限 21.85 / 已提交 10.256 / 可用提交 12.285 GiB | **单采样数值达标**，但**门禁未通过**：CPU 32%/88% 未满足连续 3 次 ≤40%、无显式授权，且该口径未经用户确认 |

本轮采样同时核实 `fujimod-emulator.exe` 进程 = 0；单次采样不构成「CPU 连续 3 次 ≤40%」判定。

### 1.4 需用户拍板的澄清文案（不自行采用）

- **选项 A1（确认提交口径为现行门槛，新文档澄清）**：「以 2026-12-30 第22轮第三批起的『空闲提交 ≥10 GiB』为 hex 见证跑现行宿主内存门槛；`docs/323` 的『空闲内存 ≥10 GiB』作为历史原始门禁记录保留并标已由用户澄清，待 CPU 连续 3 次 ≤40%、无模拟器进程、空闲提交 ≥10 GiB 且显式授权后方可执行单次受控观测跑。」
- **选项 A2（维持物理口径）**：「维持 `docs/323:25` 原文『空闲内存 ≥10 GiB』为唯一有效门槛，本机 7.85 GiB 物理总量下继续结构性 FAIL；不启动模拟器，仅静态推进或换更高内存宿主；`CONTINUOUS_TASKS.md:567,579`、`PROJECT_STATE.md:484,500` 的『空闲提交』需由用户后续决定是否勘误。」
- **选项 A3（双门槛并存）**：「同时要求空闲物理 ≥10 GiB 与空闲提交 ≥10 GiB；本机仍结构性 FAIL。」（等价于 A2 的当前效果，但语义最保守。）
- 以上仅为待选文案；**本轮未修改任何旧文档/116/状态文件，也未替换门槛**。

## §2 低内存开关只读核查（VERIFIED：未发现可降运行期内存峰值的开关）

### 2.1 二进制身份与 help 字符串

- 路径（据 `docs/352:41`）：`E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe`；大小 183,819,550 B；本轮实测全文件 SHA-256 **`6ef3c18924dc6af6fd374df16c108358a4938e7d965136d6a3e1398128a48771`**，与任务给定 `6ef3c189…` 前缀一致（VERIFIED；未执行该 exe，未调用 `--help`）。
- 只读字节扫描（脚本输出 `exe_strings_raw.txt`、`exe_help_candidates.txt`、`exe_help_region.txt`）在文件偏移 **80495576–80499335** 与 **80520716–80524457** 找到完整 `const HELP` 文本，且在 **80494779** 找到源码路径 `crates\emulator-cli\src\bin\fujimod-emulator.rs`；本地源码 `E:/AIWorkspace/2026-12-15-14-25-59/emu-src/crates/emulator-cli/src/bin/fujimod-emulator.rs:19-67` 与 exe 字符串逐段吻合。
- **CLI 完整选项集（VERIFIED，exe 偏移 80519796 选项表；源码 `:184-211`）**：`--camera`、`--actions`、`--picture`、`--picture-ev`、`--picture-focus`、`--seconds`、`--wall-seconds`、`--instruction-limit`、`--status-every`、`--output`、`--screenshot`、`--trace`、`--trace-limit`、`--load-snapshot`、`--save-snapshot`、`--save-nor`、`--save-card`、`--quantum`、`--mod`、`--patch`、`--stub`、`--manifest`、`--watch-pcs`、`--watch-writes`、`--watch-reads`、`--dump`、`--hash`、`--cpu-backend`，外加 `--gui`、`--discovery`、`--help/-h`。**不存在 `--memory`、`--ram`、`--headless`、`--no-gui`、`--cache-limit`、`--max-buffer` 等选项**（`--buffer` 仅出现于 wgpu 字符串拼接片段 `primary-bufferswgpu-mappable-prnd-binding`，非 CLI 选项）。

### 2.2 逐项候选核查

| 参数 / 环境变量 | 来源文件与偏移/行 | 语义 | 能否降低运行期内存峰值 |
|---|---|---|---|
| `--gui` | exe 80495817 / 80520939；CLI `:20,22,56-57,67` | 打开桌面窗口；boot/open 默认不加即为无窗口 headless 运行 | **否**（已是默认无 GUI；加 `--gui` 反而增加渲染资源） |
| `--seconds` / `--wall-seconds` / `--instruction-limit` | exe 80523150 / 80523150+；CLI `:48,334-337`；`run.rs:160-165,610-624` | 限制 guest 时间 / host 墙钟 / 指令数 | **否**（不设内存上限；缩短会破坏达到 `0x6001a08` 等六见证出口的等价性） |
| `--quantum` | exe 80523339；CLI `:50,338`；`run.rs:792` | 调度切片大小 | **否**（无内存上限语义） |
| `--cpu-backend unicorn\|dynarmic` | exe 80523456；CLI `:52,361` | 选择 CPU 后端 | **非内存开关**（变更即破坏与 B/C/D/E 的输入等价） |
| `--dump` / `--hash` / `--watch-*` / `--trace` | exe 80523554–80523713；CLI `:53-55,356-360`；`run.rs:1142-1143` `DUMP_LIMIT=16<<20`；`observe.rs:23` 固定 1 MiB 缓冲、`:305` `XT5_WATCH_ALL` | 观测与 dump；`DUMP_LIMIT` 限单个物理 dump ≤16 MiB，`XT5_WATCH_ALL` 记录全命中（上界 200,000 条，docs/352:64） | **否**（均为观测开销项；关掉会失去六见证判定能力） |
| `FUJIMOD_BOOT_CACHE_MAX` | exe 82218831；`crates/emulator-camera/src/cache.rs:9,39-48`（默认 1 GiB） | 磁盘启动检查点缓存总字节上限（LRU 清理） | **否**（限磁盘缓存，不限宿主 RAM 峰值） |
| `FUJIMOD_HANDOVER_CACHE_MAX` / `FUJIMOD_HANDOVER_CACHE=0` | exe 80494682；`crates/emulator-boot/src/xp5/handover_cache.rs:25-27,48-50`（默认 4 GiB） | XP5 handover 磁盘检查点缓存上限 / 关闭开关 | **否**（限磁盘缓存；关闭反而需重跑 EL3 启动） |
| `FUJIMOD_UNICORN_WORKERS` | `crates/emulator/src/board/factory.rs:303-332`（默认关闭） | 是否启用多核并发窗口 worker | **否**（=1 增加并发与线程开销，非降内存） |
| `FUJIMOD_EMULATOR_GUI` | `crates/emulator-gui/src/launch.rs:28` | 指定 GUI 可执行文件 | **否** |

**核查结论（VERIFIED）**：在 SHA `6ef3c189…` 的本地 exe 与本地源码快照中，**未发现任何可降低运行期宿主内存峰值的开关或配置**；上述 `*_CACHE_MAX` 均作用于磁盘检查点缓存，不是 RAM 上限，不能据此将峰值压入 7.85 GiB 物理总量以内。源码快照与 exe 是否逐字节同源、以及真实运行峰值 **NOT TESTED**（本轮禁跑）。

## §3 三条可行路径对比（不启动模拟器前提下）

| 路径 | 具体动作 | 代价 | 门禁合规性 | 能回答的问题 |
|---|---|---|---|---|
| **A** 用户确认「空闲提交 ≥10 GiB」口径并记澄清 | 用户在 §1.4 选 A1（或 A2/A3），由后续回合新建澄清文档/按授权流程改状态；之后仍需 CPU 连续 3 次 ≤40%、无模拟器进程、显式授权，再按 `docs/352 §4` 增 `--watch-pcs` 六 PC 做单次最小观测跑 | 低（仅文档澄清 + 一次受控动态跑）；**动态跑本身仍可能受 7.85 GiB 物理 RAM 与页面文件争用影响，峰值 NOT TESTED** | **须用户显式拍板后才合规**；当前不合规（口径歧义未决、无连续 3 次 CPU 达标、无显式执行授权）；不得自行替换门槛 | 若跑成且观测完整：未知量 1–4（H1/H2、Pass 完成次数与覆盖时刻、单次完整 Pass guest 时间与指令数、rc/提交时序），决定 G3 后续走向 |
| **B** 若存在低内存开关，压峰值后走物理口径 | **本轮核查结果：不存在此类开关（§2 VERIFIED）**，故此路径**当前不可行**；除非更换更高内存宿主（≥10 GiB 物理空闲）或改造模拟器（超出只读授权） | 若换宿主：需迁移/重建资产与采样；若改造：需编译与重新同源核验，风险高 | 无法以现有 exe 满足物理口径；换宿主后仍需 CPU/无进程/显式授权 | 现阶段不能回答任何新动态问题 |
| **C** 不跑模拟器，纯静态/既有 B/C/D/E 产物继续推断 | 继续 `docs/354` 的 `0x1803ba0` 入口溯源、222 排他 / 1 有界未证达静态闭包、既有 dump SHA 与 combo 桥调用计数 B/C/D/E=27/53/20/109 分析 | 最低（零动态风险、零宿主资源纠纷） | **完全合规**（STATIC ONLY，不动任何门禁与状态） | **能回答**：静态地址/写者/调用者闭包、既有 dump 字节与 SHA、计数语义、历史 H2 机制与既有产物一致性；**永远不能回答**：未知量 1–4（`count(0x6001a08)`、单次完整 Pass 的 guest 时间与指令数、rc/提交时序、覆盖时刻与完成次数）、G3 运行期 PASS、任何真机行为（G4 / 真机需独立授权与硬件） |

## §4 建议由用户拍板的具体选项

1. **首选（若目标是推进六见证 PC 观测）**：选择 **A1**——明确「空闲提交 ≥10 GiB」为 hex 见证跑现行宿主内存门槛，并授权后续回合以独立新文档记录澄清（不改 `docs/323` 历史原文、`116` 与状态文件），随后另给一次「仅执行 `docs/352 §4` 六 PC 最小观测跑」的显式授权；执行前仍需 CPU 连续 3 次 ≤40% 与无模拟器进程复测。需知悉：本机物理仅 7.85 GiB，运行峰值与是否触发硬页错误 **NOT TESTED**。
2. **保守（若坚持原始物理门禁）**：选择 **A2 或 A3**，本机继续结构性 FAIL，走路径 C 静态推进，或换 ≥10 GiB 物理空闲宿主后再评估。
3. **路径 B 不建议作为方案**：已 VERIFIED 无低内存开关，无可执行动作。

## §5 范围与负结果边界

本文件仅记录只读溯源、二进制字符串/源码静态核查与方案对比；未启动模拟器、未执行 CLI `--help`、未跑 G3、未补丁/打包/写 SD、未触真机或原件、未改旧文档/`116`/状态文件、未提交或推送 GitHub、未生成图片。G3 FAIL、G4 BLOCKED、真机 NOT TESTED、222 排他 / 1 有界未证达 `0x1803ba0`、AF 命名与补丁冻结、CONFLICT 0 等既有口径全部不变。
