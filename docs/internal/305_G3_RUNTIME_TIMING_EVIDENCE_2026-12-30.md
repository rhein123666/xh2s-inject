# 305 G3 运行期时序证据：现成观测能力、combo 调用计数器与 Pass 完成判据

- 范围：`EMULATOR ONLY / HOST / v7.30 / 真机 X-H2S NOT TESTED`。
- 约束：本轮只读分析；不触真机/真实 SD/固件 DAT 原件/刷写路径；不写补丁、不改查看器/模拟器/核心源码、不提交或推送 GitHub、不改 `docs/116`/状态文件/旧文档；**本轮未启动新的 G3 完整重跑**。
- 依据：`docs/304_G3_GRID_PROGRESS_TRIAGE_2026-12-30.md` §6 与未知量 1–4；B/C/D/E 四轮 `stdout.log`、`precondition.txt`、`meta.json`、`RESULT.md`、状态行与 `E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_grid_triage_304/triage_304.json`；只读脚本与输出目录 `E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_runtime_timing_305/`。
- 结论速览：既有产物**已 VERIFIED** 解出 combo 桥/核心调用次数 `0x1b000240` = 27/53/20/109（geometry zero 计数 `0x1b000244` 同值、`ctrl1=1`），并给出每 guest 秒 CPU0 PC 分布与函数取样时间戳；终止态**无最终帧写回**（四轮画布 SHA 均为恢复快照 `125b102f…14bcc`）；但**不能**仅凭既有产物证明「此前从未完成过一次 Pass」，因入口 `panel_snapshot(...,true)` 每次覆盖前帧。最小只读采集方案为 `XT5_WATCH_ALL=1 --watch-pcs` 六个完成/入口见证 PC，无需改输入或源码。

## 1. 现成低开销运行期观测能力（只读核查）

### 1.1 模拟器 CLI 与环境变量

`E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe --help` 实测提供：`--seconds N`（guest 时间）、`--wall-seconds N`（宿主时间）、`--instruction-limit COUNT`、`--status-every N`（guest 时间）、`--output DIR`、`--screenshot PNG`、`--trace FILE [--trace-limit N]`、`--manifest FILE`、`--watch-pcs ADDR[,ADDR...]`、`--watch-writes ADDR:LEN[,...]`（物理）、`--dump ADDR:LEN[;...]`、`--hash ADDR:LEN[;...]`。

源码对应（`E:/AIWorkspace/2026-12-15-14-25-59/emu-src/`）：

- `crates/emulator-boot/src/xp5/run.rs:251` `WALL_STATUS_EVERY = Duration::from_secs(10)`；`:647-649`、`:785-855` 状态行为**双触发**：guest `--status-every`（默认 30 s，`:216`）或宿主墙钟 10 s，故 B/C/D/E 的 21/47/34/65 条状态行实质按宿主 10 s 采样，**不是指令级 trace**，也不能用作逐调用计数。
- `crates/emulator-boot/src/xp5/run.rs:1163-1184`：`--watch-reads`/`--watch-writes` 以 `FUJIMOD XP5 read:`/`write:` 行打印，带 note bound（超界打印 `more watched reads/writes were not recorded (note bound)`）。
- `crates/emulator-boot/src/xp5/run.rs:1219-1245`：`post_mortem` 打印 `--hash` 与 `--dump`，并逐条输出 `FUJIMOD XP5 pc-entry: {entry}`（来自 `--watch-pcs`）。
- `crates/emulator/src/board/observe.rs:287-355`：`watch_pcs` 接受排序唯一、偶数地址、总数 ≤4096；当 CPU 已进入每指令观察者时仅按 `[min,max]` 跨度装一个 hook（低开销）。`:158-229` 的 `entered()` 记录 guest 时间、指令计数、x0..x3、参数 32 B 内存快照与 AArch64 帧指针回溯；`:161-166` 在 `XT5_WATCH_ALL` 存在时以 `(core + 16*(n+1), pc)` 为键，使**每次命中**都成为独立条目（上限 200,000 条），否则每个 PC 仅记首次命中。
- `crates/emulator/src/board/write_watch.rs:304-353`：`--watch-writes` 为全部 5 核安装全物理内存 store hook，hypervisor 引擎拒绝，且 note bound 会丢记录；对 1,193,688 B 画布做写观察属高开销，**不推荐**。
- 其他环境变量：`FUJIMOD_WATCH_HASH`（`observe.rs:65`）、`FUJIMOD_ACCESS_HISTOGRAM`（`board/mod.rs:3534`）、`FUJIMOD_BLOCK_PHASES`、`FUJIMOD_EXECUTION_COUNTERS`（`board/mod.rs:3373`）、`FUJIMOD_SMAPH_CPU`/`DMP_CPU`。`--trace` 为全量指令轨迹，开销高；本轮未使用。

### 1.2 既有产物中的现成运行期计数器（关键新证据）

v5 combo 桥 `E:/AIWorkspace/cache/tmp/wave_core_v5/bridge_v5/bridge_v5_combo_core.bin`（468 B，装载 `0x9000000`）capstone 反汇编证实：

- `+0x2c..+0x34`：`w = [0x1b000240] + 1; [0x1b000240] = w`（每次进入 combo 桥无条件 +1）。
- `+0x40..+0x78`：读 `[0x4fb6990]` 三元组写入 `0x1b000250/0x258`；当低 16 位为 0 时 `w17=1`，累加到 `0x1b000244`（`geom_zero_count`）。
- `+0x84..+0xc0`：读 `0xff996060`/`0xff9a0068` 写入 `0x1b000260/0x264`，两者均为 0 时累加 `0x1b000248`（`both_zero_count`）。
- `+0xd4..+0x130`：`dc cvac` 刷画布 `0x6100000..0x62236d8`、scratch 与核心代码区。
- `+0x134..+0x164`：以 `(x0=0x6100000, x1=0x426=1062, x2=0x119=281, x3=0x6300000, x4=0x0c7626, x5=0x400069)` **无条件** `blr x16(0x60017a8)`（`wave_render_rgba`）。
- `+0x170..+0x17c`：写 magic `0xdeadbeef` 与 rc 到 `0x1b000100`；`+0x190..+0x1a0` 再刷画布缓存；**无 OS 提交调用**。

`dump-1b000240.bin`（48 B，12×u32）实测解码如下（对照 `E:/AIWorkspace/cache/tmp/wave_bridge/combo/run_g3_combo/analysis.txt:32-48` 的 v4 combo G3 同布局：`enter_count=27`、`geom_zero_count=27`、`0x248=0`、`0x264 ctrl1=1`）：

| 轮次 | `0x240` enter_count | `0x244` geom_zero_count | `0x248` | `0x264` ctrl1 | 与 v4 combo 同布局 |
|---|---:|---:|---:|---:|---|
| B | 27 | 27 | 0 | 1 | 一致（12/12 u32 全同，SHA `73142309…da904`） |
| C | 53 | 53 | 0 | 1 | 前 2 词不同，布局一致 |
| D | 20 | 20 | 0 | 1 | 前 2 词不同，布局一致 |
| E | 109 | 109 | 0 | 1 | 前 2 词不同，布局一致 |

因此 `docs/304` §3 表 `:34` 所记的 `dump-1b000240.bin` SHA 差异**不是**「初值/未知值」，而是 combo 桥运行期 `wave_render_rgba` 调用次数计数器；`docs/116:614`、`PROJECT_STATE.md:8,100,111`、`CONTINUOUS_TASKS.md:9` 中「初值/≠ v4 期望」的解读应视为待更正（本轮按约束未改旧文档）。*注：E 的 `meta.json` 仅含 GUI 统计，调用次数来自同目录 `dump-1b000240.bin`。*

## 2. 从既有产物提取的运行期时序结论

### 2.1 每 guest 秒 CPU0 PC 分布（状态行墙钟 10 s 取样）

函数范围按 v5 ELF `E:/AIWorkspace/cache/tmp/wave_core_v5/wave_core.elf`（`.text @0x5e1a000`，加载基址 `0x6000000`）符号偏移换算：`sample_wave_grid 0x6000334..0x60007a8`、`render_wave_core_impl 0x60009a4..0x60017a8`、`wave_render_rgba 0x60017a8..0x6001a14`、`combo_bridge 0x9000000..0x90001d4`；`other` 含 OS 空闲/自旋 `0x18017f0` 等。统计脚本 `audit_runtime_timing_305/analyze_status_lines.py`，明细 `analysis.json`/`records.txt`。

| 轮次 | 状态行数 | 每 guest 秒 CPU0 PC 取样分布（`sec: {函数:次数}`） | 合计函数命中 |
|---|---:|---|---|
| B | 21 | `0:{other:4}`；`1:{other:5, render_wave_core_impl:2, sample_wave_grid:1}`；`2:{other:2, sample_wave_grid:7}` | sample_wave_grid 8 / render_wave_core_impl 2 / other 11 |
| C | 47 | `0:{other:4}`；`1:{other:9, render_wave_core_impl:1, sample_wave_grid:2}`；`2:{other:5, sample_wave_grid:7}`；`3:{other:6, sample_wave_grid:5, wave_render_rgba:1}`；`4:{other:4, sample_wave_grid:2, combo_bridge:1}` | sample_wave_grid 16 / render_wave_core_impl 1 / wave_render_rgba 1 / combo_bridge 1 / other 28 |
| D | 34 | `0:{other:4}`；`1:{other:11, sample_wave_grid:3}`；`2:{other:4, sample_wave_grid:11, render_wave_core_impl:1}` | sample_wave_grid 14 / render_wave_core_impl 1 / other 19 |
| E | 65 | `0:{other:4}`；`1:{other:7, sample_wave_grid:1}`；`2:{other:5, sample_wave_grid:2, combo_bridge:1}`；`3:{other:6, sample_wave_grid:2}`；`4:{other:5, sample_wave_grid:4}`；`5:{other:7, sample_wave_grid:2}`；`6:{other:5, sample_wave_grid:4}`；`7:{other:2, sample_wave_grid:6, render_wave_core_impl:2}` | sample_wave_grid 21 / render_wave_core_impl 2 / combo_bridge 1 / other 41 |

状态行首次/末次命中关键函数 guest 时间戳（墙钟取样，非逐调用）：

| 轮次 | `sample_wave_grid` 首→末 guest s（命中数） | `render_wave_core_impl` 命中 guest s | `wave_render_rgba` | `combo_bridge` |
|---|---|---|---|---|
| B | 1.494 → 2.055（2 条唯一取样；全样本 8 条，末次 2.727） | 1.831（全样本 2 条） | 0 | 0 |
| C | 1.534 → 4.354（11；全样本 16，末次 4.354） | 1.710（1） | 3.209（PC `0x6001a20`） | 4.622（PC `0x9000194`） |
| D | 1.568 → 2.598（8；全样本 14，末次 2.598） | 2.536（1） | 0 | 0 |
| E | 1.520 → 7.883（8；全样本 21，末次 7.883） | 7.019、7.781（2） | 0 | 2.470（PC `0x90001c0`） |

`os_commit_18a2fd4`（`0x18a2fd4`）、`0x18b0ea4`、frame 桥 `0x9001000` 在四轮 CPU0 状态行样本中 **0 次命中**；`dump-1b000120.bin`（32 B）与 `dump-1b000180.bin`（36 B）四轮均全零，`dump-1b000100.bin` 均 `magic=0xdeadbeef, rc=0`。`serviced_mmio_trap_callbacks_by_core` 达数百万量级（如 B 末 `1,870,420`），为混杂 MMIO 回调总数，不能区分 OS 提交。

### 2.2 指令量与单次 Pass 量级重估

| 轮次 | guest s | CPU0 指令增量 | 总指令增量 | combo 调用数 `0x240` | CPU0 指令/调用 | 总指令/调用 | guest ns / CPU0 指令 |
|---|---:|---:|---:|---:|---:|---:|---:|
| B | 2.919 | 1,253,352,094 | 2,190,340,010 | 27 | 46.42 M | 81.12 M | 2.33 |
| C | 4.621 | 2,238,414,619 | 3,612,507,569 | 53 | 42.23 M | 68.16 M | 2.06 |
| D | 2.597 | 1,058,356,709 | 1,912,549,236 | 20 | 52.92 M | 95.63 M | 2.45 |
| E | 7.995 | 4,245,882,640 | 6,492,366,807 | 109 | 38.95 M | 59.56 M | 1.88 |

v5 `sample_wave_grid` 反汇编（`audit_runtime_timing_305/sample_wave_grid_disasm.txt`，282 指令/1128 B）内层像素循环 `0x5e1a58c..0x5e1a790` 计 130 条指令；v2 插值热路径（`w6&1==0` 分支）每像素约 **117 条指令**（含循环回边），完整 298,422 px 约 **34.9 M CPU0 指令**；再加 `render_wave_core_impl` 合成/标签（约 6–12 M）与快照恢复（~0.3 M），单次完整 Pass 静态下界约 **41–47 M CPU0 指令**。注意 `docs/304` §5 引用的 89 instr/px ≈ 26.56 M 来自 v4 `docs/234`，v5 热路径更高。

**关键解释**：`docs/304` §4/§6 的「1.06e9–4.25e9 指令远超单次 26.56 M 却无一次最终帧写回」并不要求「单次 Pass 耗时超过 3–8 guest s」。实测每 combo 调用仅 **38.95–52.92 M CPU0 指令**，与单次完整 Pass 量级（41–47 M）同阶；指令总量来自 **20–109 次独立重启的 combo 调用**，而非一次长 Pass。每次调用入口先 `panel_snapshot(...,true)` 恢复 dimmed 快照并清零 hist/edges，覆盖此前所有帧，故终止时画布必然只反映最后一次（被截止截断的）调用现场。

## 3. PASS 写回是否出现：VERIFIED 与未证部分

**VERIFIED（既有产物已证）**：

1. 四轮终止态画布 `dump-6100000.bin` 全为恢复的 dimmed 快照 SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc`；`hist_sum` 9,644,488 / 7,823,144 / 13,224,232 / 3,373,944 均 < 全网格 16,711,632，且 `/56` 精确等于终止瞬间 cut 像素（172,223 / 139,699 / 236,147 / 60,249）。**终止瞬间没有完整 Pass + 合成写回的最终帧**。
2. combo 桥调用 `wave_render_rgba` 共 27 / 53 / 20 / 109 次（`0x1b000240` VERIFIED），每次 geometry zero 计数同步递增，`0x1b000100` rc=0、frame 桥槽全零、CPU0 状态行 0 次命中 `0x18a2fd4`/`0x9001000`。
3. v5 核心完成路径（`wave_core.elf` 反汇编）：`0x6001a04` `cbnz w0, #0x6001884` 仅在 `render_wave_core_impl` 返回 rc==0 时继续执行 `0x6001a08`/`0x6001a0c` 写 scratch header `[0x57415635,w,h,config]` 到 `0x6300000`。这是**现成的完成见证 PC**，但四轮既有产物未记录该 PC 的命中次数。

**NOT VERIFIED（缺失运行期计数器，不能从既有产物判定）**：

此前 26 / 52 / 19 / 108 次调用中**是否曾有一次完整 Pass + 合成写回**。因每次 `wave_render_rgba` 入口 `panel_snapshot(...,true)` 覆盖画布并清零直方图/edges，最终 dump 只保留最后一次调用现场，无法反推历史调用是否完成。状态行墙钟 10 s 取样把 20–109 次调用压缩成 21–65 个稀疏 PC 点，也不能充当逐调用完成计数。缺失的最小运行期计数器为：

- `wave_render_rgba` 完成/header 写回计数（PC `0x6001a08` 命中次数，或 `0x6001884` rc==0 返回次数）；
- 逐调用起止 guest 时间戳与 CPU0 指令数（combo 桥 `0x9000164` 与完成见证 `0x6001a08` 配对）；
- 每调用 `sample_wave_grid` 实际推进 cut（可由 `0x6300000` hist 现场或逐调用 `0x6000334` 见证推断）。

## 4. 最小只读采集方案（本轮不执行，供总控决策）

**受控条件**：复用与 B/C/D/E 完全相同的 v7.30 `E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe`、同一 `patch_v51_combo_v5core_g3.toml`（SHA `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`）、core `1681869f…c402`、bridge `f0dcd7fe…d0050f`、同一 G3.1 门禁与非 DAT 原件输入；只读新增观测参数，输出至独立新目录；**不改任何输入字节、不写补丁、不改源码、不改 G3.1 门禁**。

**推荐命令增项（6 个见证 PC，排序唯一，≤4096）**：

```
XT5_WATCH_ALL=1 fujimod-emulator.exe <原有 G3 输入与 --dump 清单不变> \
  --watch-pcs 0x60017a8,0x6000334,0x60009a4,0x6001a08,0x9000164,0x9000178
```

- `0x9000164`：combo 调用 core 前；`0x60017a8`：`wave_render_rgba` 入口；`0x6000334`：`sample_wave_grid` 入口；`0x60009a4`：`render_wave_core_impl` 入口；`0x6001a08`：**rc==0 后写 header 的完成见证**；`0x9000178`：combo 写 magic/rc 返回。
- `XT5_WATCH_ALL=1` 使每次命中都写成独立 `FUJIMOD XP5 pc-entry:`（含 guest 时间、CPU0 指令数、x0..x3、内存快照、回溯），上界 200,000 条；`observe.rs:321-336` 对每核只装一个跨度 hook，**无 store hook**。按 E 的 109 次调用 × 6 PC ≈ 654 条计，宿主开销约 <1 s，相对 636.7 host s 可忽略。
- 若总控要求连环境变量也不加：仅 `--watch-pcs`（无 `XT5_WATCH_ALL`）记录每 PC 首次命中，可给首次进入/首次完成时间戳，但无法统计完成次数，**不足以判定未知量 1–4**。
- 明确不推荐：`--watch-writes`（全核 store hook + note bound 丢记录）、`--trace`（全指令轨迹高开销）。

**预期判据（无需猜测）**：

- `count(0x9000164) == count(0x1b000240) == count(0x60017a8)` 校验观测完整性。
- `count(0x6001a08) > 0` ⇒ **VERIFIED 此前曾有完整 Pass + 合成写回**；终止画布 dimmed 由后续调用入口快照恢复覆盖解释，docs/304 §4 强约束解除。
- `count(0x6001a08) == 0` ⇒ **VERIFIED 从未完成一次 Pass**；需按逐调用 `0x6000334`→截止的 guest 时间与指令数核对 34.9 M 采样下界与锁/调度等待。
- 逐调用 `guest(0x6001a08) - guest(0x9000164)` 与 `ΔCPU0_instr` 直接给出单次完整 Pass 实测 guest 时间与指令数，回答未知量 2；`0x6001a08` 与 `0x9000178` 的配对给出 rc 与提交时序，回答未知量 3–4。

## 5. 唯一下一步

请总控决定是否批准**一次**受控的最小只读观测跑（第 4 节 `XT5_WATCH_ALL=1 --watch-pcs` 六见证 PC 方案，输入与 G3.1 门禁不变）以直接计数 `0x6001a08` 完成写回；若否决，则以第 2–3 节既有产物结论（VERIFIED 调用次数与终止态无写回、历史 Pass 完成与否 NOT VERIFIED）结案。本轮不自行启动 G3 重跑。

## 6. 证据文件清单

- 只读分析脚本与输出：`E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_runtime_timing_305/analyze_status_lines.py`、`analysis.json`、`records.txt`、`sample_wave_grid_disasm.txt`。
- 既有产物：`E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_grid_triage_304/triage_304.json`；`E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_b|run_g3_v5core_c|run_g3_v5core_d/`、`E:/AIWorkspace/cache/tmp/wave_gui_v5/runs/run_20261230_105218_9484/` 的 `stdout.log`、`dump-1b000240.bin`、`dump-1b000100.bin`、`dump-1b000120.bin`、`dump-1b000180.bin`、`dump-6100000.bin`、`dump-6300000.bin`、`precondition.txt`、`meta.json`；对照 `E:/AIWorkspace/cache/tmp/wave_bridge/combo/run_g3_combo/analysis.txt`；核心/桥二进制 `E:/AIWorkspace/cache/tmp/wave_core_v5/wave_core.elf`、`E:/AIWorkspace/cache/tmp/wave_core_v5/bridge_v5/bridge_v5_combo_core.bin`。
- 源码核查：`E:/AIWorkspace/2026-12-15-14-25-59/emu-src/crates/emulator-boot/src/xp5/run.rs`、`crates/emulator/src/board/observe.rs`、`crates/emulator/src/board/write_watch.rs`。
