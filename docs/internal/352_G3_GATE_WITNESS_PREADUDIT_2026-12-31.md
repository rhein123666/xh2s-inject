# 352 G3 门禁与六见证 PC 只读前置核对（STATIC/DOC AUDIT ONLY / X-H2S v7.30 / 真机 NOT TESTED）

> **口径与红线**：`STATIC/DOC AUDIT ONLY / X-H2S v7.30 / 真机 NOT TESTED`。本轮仅核对已有产物、脚本与文档，**未启动模拟器、未补丁/打包/写 SD、未触真机或原件、未改旧文档/116/状态文件、未提交或推送 GitHub、未生成图片**。新建前已核对 docs/352 同名不存在。核对时间：2026-12-31 10:00–10:03（+08:00）。
>
> 预检脚本与输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r50_g3_preaudit/precheck_assets.py`、`precheck_assets.json`。

## §1 当前门禁口径与出处行号（核对结果）

| 口径 | 当前表述 | 出处行号（已逐行亲读） |
|---|---|---|
| 222 排他 / 1 有界未证达 | **222 排他 / 1 有界未证达（`0x1803ba0`）**；未新增排他项、未证达该唯一未证达项；`0x1fdd3/0x1fdd4` 运行时写入与持久化/菜单归属 **NOT VERIFIED**，业务命名 **INFERENCE**；CONFLICT 0（本口径内） | `E:/AIWorkspace/projects/XH2S_firmware/CONTINUOUS_TASKS.md:2,5`；`docs/302:66`；`docs/303:46`；`docs/306:41,47`；`docs/324:55`；`docs/326:29`；`docs/328:46`；`docs/332:35`；`docs/313:93`；`PROJECT_STATE.md:88` |
| G3 整体与分项 | **G3 FAIL**：G3.1 画布 FAIL、G3.5 `dump-1b000240.bin` FAIL、其余 8 项 PASS；G3.5 字面 SHA 比对仍为 B 6/6、C/D/E 5/6，但旧「初值/异常」解读已被 docs/305 §1.2 与 docs/312 更正为 combo 桥/wave_render_rgba 调用计数（B/C/D/E = 27/53/20/109，`0x1b000244` 同值，`ctrl1=1`） | `docs/313:91-93`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md:635`；`docs/312:6,37,43`；`docs/305:6,18-26`；`docs/301:18,26`；`docs/304:34` |
| G4 / 真机 | **G4 BLOCKED、真机 NOT TESTED**；AF 补丁冻结、禁止刷写建议；不写真机可用/可刷、不给补丁地址或真机动作；`0x4940588` 未命名 AF/追焦状态机，`P=P2` 仍 INFERENCE | `CONTINUOUS_TASKS.md:2,5`；`docs/313:93,97`；`docs/312:6,98`；`docs/323:35`；`docs/349` 口径（见 `CONTINUOUS_TASKS.md:2,5`） |
| 历史 Pass 与终止态 | 四轮 `dump-6100000.bin` SHA 全同恢复 dimmed 快照 `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc`；H1「从未完成一次 Pass」= **CONFLICT（VERIFIED 反证，头 `WAV5/1062/281/0x400069` 唯一由 `matched=false && rc==0` 写，`lib.rs:894` 在完整 298,422 px Pass+合成+draw_label 之后）**；H2「完成但被下次入口恢复快照覆盖」= **VERIFIED（机制与终态）/ UNTESTED（完成次数与覆盖时刻）** | `docs/313:74-79,87,97`；`docs/305:6,18-26,114-119`；`docs/304:34` |

**任务书文件名更正**：所指「docs/305 六见证 PC 计划」实际文件名为 `docs/305_G3_RUNTIME_TIMING_EVIDENCE_2026-12-30.md`（129 行 / 16,445 B / SHA `b676855a4e459f5d6fd1f7d23e98bc88b7fd363f7f5f916daaf3330f5672951b`）；补充文档为 docs/301、docs/313、docs/320，宿主门槛见 docs/323。

## §2 待标作废清单（只列清单，不改旧文档）

依据 `AGENTS.md:19`「新证据推翻旧结论时，在原文档标作废，再更新证据总表和本任务清单」及 `docs/312:6,79-82` 的 5 条主更正清单，核实以下旧行**仍未标作废**（本轮不执行改文）：

| # | 旧文档与精确行号 | 未标作废的旧表述（摘） | 推翻依据 |
|---|---|---|---|
| 1 | `E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/116_EVIDENCE_LEDGER_2026-12-23.md:439` | run C `dump-1b000240.bin` 开头 `35000000...` vs v4 `1b000000...` 的初值/差异解读 | `docs/312:6,82`；`docs/305 §1.2`；`docs/304:34` |
| 2 | 同上 `:467` | run D 开头 `1400000014000000...`、run C `35000000...`、v4 `1b000000...` 的初值/差异解读 | 同上 |
| 3 | 同上 `:604` | run E 起始 `6d0000006d000000… == 初值` 的解读 | 同上 |
| 4 | `E:/AIWorkspace/github/xh2s-inject/docs/internal/116_EVIDENCE_LEDGER_2026-12-23.md:439` | 同项目版 `:439`（仓库版 LF） | `docs/312:82`（仓库版行号与实测一致） |
| 5 | 同上 `:467` | 同项目版 `:467` | 同上 |
| 6 | 同上 `:604` | 同项目版 `:604` | 同上 |

- **行号勘误**：`docs/312:82` 记项目版为 `:440/:468/:605`、仓库版为 `:439/:467/:604`；逐行亲读证实**双版实际均为 `:439/:467/:604`**（项目版因 CRLF/节标题差一行）。同步批次（`CONTINUOUS_TASKS.md:174`）只追加了 312 摘要行（仓库版 `:635`），上述 6 行旧解读未标作废。
- **扩展可标注「已解」（非强制作废）**：`docs/301:18,26`、`docs/304:68`（未知量 6「B 6/6、C/D/E 5/6 是否同源」），`docs/312 §3.1` 列为可标注已解位置；`docs/116:387` 关于 v4 27 次 enter 与 26 次 parity 差 1 的旧「未证」属历史诚实边界，**不标作废**，仅加注 docs/305 §1.2 新语义（`docs/312:82`）。
- **对照：已在后续文档中明确标作废/勘误者（勿重复列入）**：`docs/304:34`（旧 6/6 解读）；`docs/306:13,28,40,41,47`（D2 均 0 命中）；`docs/310:11,17,18,43` 与 `docs/314:19`（`0x2d7b1cc`）；`docs/315:31,42`（`0x1800ee0c`）；`docs/327:16,17,21`（docs/329）；`docs/329:16`（docs/333）；`docs/333:26,43`（docs/336）；`docs/334:43,51,54`（docs/335）；`docs/335:23`（docs/337）；`docs/340/344`（docs/346 勘误）。

## §3 六见证资产就绪情况与只读预检（不启动模拟器）

### 3.1 核心资产（全部存在；只读预检脚本 `precheck_assets.py` 结果见 `precheck_assets.json`）

| 资产 | 路径 | 存在 | 关键 SHA / 大小 |
|---|---|---|---|
| 模拟器可执行文件 | `E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe` | 是 | 183,819,550 B；全文件字节扫描命中 `--watch-pcs`、`XT5_WATCH_ALL`、`FUJIMOD XP5 pc-entry:`、`--watch-writes`、`--dump`、`--wall-seconds` |
| 补丁/核心/桥 | `E:/AIWorkspace/cache/tmp/wave_core_v5/patch_v51_combo_v5core_g3.toml`、`wave_core.elf`、`bridge_v5/bridge_v5_combo_core.bin` | 是 | `69052f04…e732`（4,807,786 B，与 docs/305:100 一致）、`31b3ea56…e4d`（49,696 B）、`f0dcd7fe…d0050f`（468 B，与 docs/305:100 一致） |
| 门禁/复核脚本 | `E:/AIWorkspace/cache/tmp/wave_core_v5/tools/analyze_v5_g3.py`、`E:/AIWorkspace/github/xh2s-inject/tools/check_g3_pass.py`、`E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_run_e_301/audit_g3_run_e.py` | 是 | 三脚本 Python `compile()` 语法检查全 `OK`；SHA `f8ba604d…2c8`、`44ba0a73…0d2`、`b9937008…65c` |
| 源码核查 | `E:/AIWorkspace/2026-12-15-14-25-59/emu-src/crates/emulator-boot/src/xp5/run.rs`、`crates/emulator/src/board/observe.rs`、`crates/emulator/src/board/write_watch.rs` | 是 | `run.rs` 含 `watch_pcs`/`pc-entry`/`XT5_WATCH`；`observe.rs` 含 `XT5_WATCH_ALL`/`watch_pcs`/`XT5_WATCH`；参数解析在 CLI crate，非上述三文件 |
| docs/305 §6 既有产物 | `audit_runtime_timing_305/analyze_status_lines.py`、`analysis.json`、`records.txt`；`audit_grid_triage_304/triage_304.json`；`wave_bridge/combo/run_g3_combo/analysis.txt`；`audit_run_e_301/audit_result_run_e.json` | 是 | 全存在，SHA 见 `precheck_assets.json` |

### 3.2 四轮既有 dump 与参数只读预检

- `run_b`（`wave_core_v5/run_g3_v5core_b`）、`run_c`、`run_d`、`run_e`（`wave_gui_v5/runs/run_20261230_105218_9484`）四目录全存在，各 11 个核对文件（9 dump + `stdout.log` + `precondition.txt`/`meta.json`）；`dump-1b000240.bin` SHA 逐轮复算为 `73142309…a904`（B）、`582b21f5…6cd3`（C）、`a4a833d2…12b4`（D）、`34f650cb…f582`（E），与 docs/304:34、docs/301:26 完全一致；四轮 `dump-6100000.bin` 同 `125b102f…14bcc`、`dump-63aefa4.bin` 同 `4a595d93…8505`。
- **只读属性核对**：上述资产 `FILE_ATTRIBUTE_READONLY=false`、`posix_writable=true`，即未设 OS 级只读锁；「只读」由本轮纪律与授权后输入哈希/独立新 `OUT` 隔离保证，而非文件属性。本轮预检全程只读（哈希、字节串扫描、语法 `compile`、单次系统状态采样），未启动模拟器或执行任何 CLI `--help`。
- **可不启动模拟器完成的预检结论**：核心资产、六见证 PC 参数支持（exe 全扫描 + 源码）、既有产物 SHA 与脚本语法均 **READY**；唯一缺口是宿主动态门禁与总控显式授权（§4）。

### 3.3 宿主资源门槛（原文）

- `E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/323_HOST_RESOURCE_GATE_STRUCTURAL_2026-12-30.md:25` 原文：「用户设定门禁：`CPU 连续 3 次 ≤40% ∧ 无模拟器进程 ∧ 空闲内存 ≥10 GiB`」；`:34`「门禁不得自行放宽或改写；仅在**更换更高内存宿主**、或**用户显式修订判据并给出新依据**时，才可重新评估本项」；`:33` 结构性结论：本机可见物理总量仅 **7.85 GiB < 10 GiB**，「空闲内存 ≥10 GiB」即使零占用亦无法满足（理论上限至少低 2.15 GiB），**不是暂时负载波动**，不得轮询等待内存回升；`:39` 须先向用户报告此结构性限制。
- `CONTINUOUS_TASKS.md:560,572` 与 `PROJECT_STATE.md:478,494` 原文：「宿主 CPU 连续 3 次 ≤40%、无 `fujimod-emulator.exe`、空闲提交 ≥10 GiB 且获显式授权」；`CONTINUOUS_TASKS.md:541` 采样间隔 60 s。
- 本轮单次只读采样（**非**连续 3 次门禁判定）：`fujimod-emulator.exe` 进程 0、`LoadPercentage=32`、可见物理总量 7.85 GiB、可用物理 1.352 GiB、可用提交 12.555 GiB。按 docs/323「空闲内存 ≥10 GiB」口径本机仍结构性 FAIL；按「空闲提交 ≥10 GiB」单采样虽 ≥10 GiB，但不可自行替代或放宽原文门槛，且未连续 3 次采样、无显式授权。

## §4 若后续获授权的最小观测执行清单与判定条件（本轮不执行）

1. **前置门禁（必须先满足，不得放宽）**：由总控/用户明确批准**一次**受控观测跑；宿主 CPU 连续 3 次（间隔 60 s）≤40%、无 `fujimod-emulator.exe`、空闲内存/空闲提交满足用户现行原文门槛。若沿用 docs/323 的「空闲内存 ≥10 GiB」，本机 7.85 GiB 物理总量下结构性不可通过，须先更换更高内存宿主或由用户显式修订判据并给出新依据，否则不得执行。
2. **输入与参数（docs/305 §4:100-112）**：复用与 B/C/D/E 完全相同的 `fujimod-emulator.exe`、`patch_v51_combo_v5core_g3.toml`（`69052f04…e732`）、core `1681869f…c402`、bridge `f0dcd7fe…d0050f`、同一 `--dump` 清单与 G3.1 门禁；**仅**输出至独立新目录，不改输入字节、不写补丁、不改源码、不引 `FUJIMOD_VERIFY_SETTLED`；增项唯一为：
   `XT5_WATCH_ALL=1 fujimod-emulator.exe <原有 G3 输入与 --dump 清单不变> --watch-pcs 0x60017a8,0x6000334,0x60009a4,0x6001a08,0x9000164,0x9000178`
   六 PC 语义：`0x9000164` combo 调 core 前；`0x60017a8` `wave_render_rgba` 入口；`0x6000334` `sample_wave_grid` 入口；`0x60009a4` `render_wave_core_impl` 入口；`0x6001a08` rc==0 后写 header 的完成见证；`0x9000178` combo 写 magic/rc 返回。`XT5_WATCH_ALL=1` 记全部命中（上界 200,000 条，约 654 条预期）；`observe.rs:321-336` 每核仅一个跨度 hook、**无 store hook**。若无 `XT5_WATCH_ALL` 仅记首次命中，**不足以判定未知量 1–4**；明确不推荐 `--watch-writes`、`--trace`。
3. **判定条件（docs/305 §4:114-119）**：
   - `count(0x9000164) == count(0x1b000240) == count(0x60017a8)`：观测完整性校验。
   - `count(0x6001a08) > 0` ⇒ **VERIFIED** 此前至少曾有完整 Pass + 合成写回，终止画布 dimmed 由后续入口 `panel_snapshot(...,true)` 恢复覆盖解释（H2 机制坐实）；仍需按逐调用时间戳核对覆盖时刻与完成次数。
   - `count(0x6001a08) == 0` ⇒ **VERIFIED** 从未完成一次 Pass（H1 成立，与现有头证据 CONFLICT，须复核观测口径）；按逐调用 `0x6000334`→截止的 guest 时间与指令数核对 34.9 M 采样下界与锁/调度等待。
   - 逐调用 `guest(0x6001a08) - guest(0x9000164)` 与 `ΔCPU0_instr` 给出单次完整 Pass 实测 guest 时间与指令数（未知量 2）；`0x6001a08` 与 `0x9000178` 配对给出 rc 与提交时序（未知量 3–4）。
4. **事后核对与禁止项**：执行后仅用 `tools/analyze_v5_g3.py`、只读 `tools/check_g3_pass.py` 与 `audit_g3_run_e.py` 核对；**G3 未过门禁不得进 G4**，不得宣称 G3 PASS、不得写真机可用/可刷或补丁地址建议、不触真机/SD 写路径、不提交推送 GitHub；门禁口径（222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL、G4 BLOCKED、真机 NOT TESTED）在观测结果落盘前均不变。

## §5 唯一下一步

由总控先按 §2 清单在双版 116 标作废旧 `dump-1b000240.bin` 初值/差异解读并同步证据总表；六见证 PC 最小观测跑本身**继续等待显式授权与满足 docs/323 宿主门槛（含结构性内存限制的处理决定）**，在此之前不启动任何模拟器或动态跑。
