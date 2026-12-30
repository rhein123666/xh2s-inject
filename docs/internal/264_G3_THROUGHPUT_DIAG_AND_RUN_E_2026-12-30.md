# 264 · G3 run C→D 吞吐 2.66x 退化定位与 run E 条件评估（2026-12-30）

> **作用域声明：EMULATOR ONLY / X-H2S 真机 NOT TESTED。** 本轮纯只读日志/时间线分析与宿主 CPU 采样；未启动 `fujimod-emulator.exe`，未触碰真机、真实 SD 卡、固件/DAT 原件或刷写路径；未修改 core/patch/bridge/camera JSON/DUMP/G3.1 门禁字节。**G3 仍 FAIL；模拟器结果不写成真机可用/可刷。**

## 1. 问题与输入基线核对（VERIFIED / 日志与字节）

对比 `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_c/` 与 `run_g3_v5core_d/` 全部文件（`RESULT.md`、`timing.txt`、`precondition.txt`、`stdout.log`、`board-state.json`、`display-ff9a0000/`、`dump-*.bin`、`verify_c.py`/`verify_d.py`）及 `tools/analyze_v5_g3.py`、`tools/diag_g31.py`、`E:/AIWorkspace/2026-12-15-14-25-59/emu-src/crates/emulator/src/board/run_report.rs`、`emulator-boot/src/host.rs`。

- 两份 `precondition.txt` 的补丁/核心/桥 SHA 完全一致：patch `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`、core `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`、bridge `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f`；camera `step4_smoke/camera_vg_smoke.json`、emu `fujimod-emulator.exe`、env `FUJIMOD_SMAPH_CPU=1, FUJIMOD_DMP_CPU=1`、DUMP 列表与 `policy=exact quantum=1000` 均一致。
- `run_g3_v5core_d.sh` 由 `run_g3_v5core_c.sh` 仅替换 3 处：`OUT` c→d、`timeout 540`→`780`、`--seconds 5 --wall-seconds 480`→`--seconds 8 --wall-seconds 720`；归一化后逐字节一致。
- `commit_gate` 输入/判定：两次均 `min_commit_kb=10000000`、`emulator_procs=0`、`ok=true`、`PRECONDITION OK`；仅宿主可用内存不同——`avail_phys_kb` 3,749,912（C）→3,564,956（D，-184,956 KB），`avail_pagefile_kb` 15,652,520→15,351,040（-301,480 KB），`total_pagefile_kb` 22,910,976 不变。门禁用量基线未变，两轮启动前均无 emulator 并发进程。
- 产物差异：`7/9` 个 `dump-*.bin` SHA256 完全一致（含画布 `125b102f…14bcc`、快照 `4a595d93…8505`、5 个侧槽）；仅 `dump-1b000240.bin`（C `582b21f5…6cd3` / D `a4a833d2…12b4`）与 `dump-6300000.bin`（C `782e9184…5d9a` / D `2dc1c5b3…41a3`）不同。`board-state.json` 43,451,951→43,455,654 B（+3,703 B）；`stdout.log` 9,805,841→9,759,884 B（-45,957 B）；`display-ff9a0000` 下文件 12→9；`latest-bank1.png` SHA 不同（`1b3df284…601b` / `85a00896…c3e`）。

## 2. 吞吐指标口径（VERIFIED / 模拟器中定义，非分析脚本）

- `tools/analyze_v5_g3.py`、`tools/diag_g31.py`、`verify_c.py`、`verify_d.py`、`tools/host_parity.py` **均不计算** `host s/guest s` 或 `guest_seconds`；它们只读 dump 并做 SHA/header/逐字节对照。`analyze_v5_g3.py` 仅输出 `RESULT=FAIL` 与 `fails` 列表。
- 指标由模拟器自身 `run_report` 给出：`E:/AIWorkspace/2026-12-15-14-25-59/emu-src/crates/emulator/src/board/run_report.rs:139` 定义 `wall_seconds_per_guest_second: positive_guest_seconds.map(|guest| wall_seconds / guest)`；同文件 `:10-12` 注释明确 `wall_seconds` 统计 scheduler 调用累计宿主时间（含设备工作，**不含**调用之间的暂停时间）。`emulator-boot/src/host.rs:151-159` 显示 `with_wall` 仅设宿主截止时间，不改变 `run_window` 的 quantum。
- 逐字核算：C `468.5013613 / 4.637 = 101.03544561138668`；D `698.6133843 / 2.601 = 268.5941500576701`；`D/C = 2.658415058520805`（2.66x）。外层 `elapsed_s`（484 / 729）与 `wall_seconds` 之差 15.4986387 s / 30.3866157 s 为未计入调度器时间的暂停、dump 与收尾开销。

## 3. 退化定位：墙钟截断解释「为何未收尾」，不解释「2.66x 速率比」（VERIFIED 算术）

| 阶段 / 指标 | run C（5 s / 480 s） | run D（8 s / 720 s） | D/C |
|---|---|---|---|
| `stop_reason` / `EXIT` | `wall-clock-limit` / 0 | `wall-clock-limit` / 0 | 相同 |
| `guest_seconds` / `wall_seconds` | 4.637 / 468.5013613 | 2.601 / 698.6133843 | 0.561 / 1.491 |
| 全程 `wall_seconds_per_guest_second` | 101.03544561138668 | 268.5941500576701 | **2.6584x** |
| `first_frame`（guest / wall） | 0.164238084 s / 7.7429897 s | 0.164238084 s / 7.3621249 s | wall 0.9508x（D 略快） |
| `shooting_screen`（guest / wall） | 1.442 s / 91.2670102 s | 1.442 s / 88.8219494 s | wall 0.9732x（D 略快） |
| `shooting_screen`→结束平均速率 | `377.2343511 / 3.195 = 118.070219` | `609.7914349 / 1.159 = 526.135837` | **4.4561x** |
| 总指令 / guest s（终态 JSON） | 3,634,617,982 / 4.637 = 783,829,627.345 | 1,920,198,333 / 2.601 = 738,253,876.586 | 0.9419x |
| `pl022`(dev 6) 访问 / guest s | 17,688,874.7 | 14,541,878.9 | 0.8221x |
| 采样 cut / `hist_sum`（HOST full 16,711,632） | row 131, x=576 / 7,823,144（46.81%） | row 222, x=382 / 13,224,232（79.13%） | 1.6904x 进度 |

- **结论（VERIFIED）**：到 `shooting_screen`（guest 1.442 s）为止，C 与 D 的 guest/wall 进度几乎相同甚至 D 略快；2.66x 全程退化**全部发生在 guest 1.442 s 之后**（后段 118.070219 → 526.135837 host s/guest s，4.4561x）。因此该指标不是「仅因墙钟超时截断 guest 秒数而产生的分母假象」：若宿主吞吐保持 C 的 ~101 host s/guest s，D 的 698.6133843 wall s 应推进约 6.9 guest s，而实测仅 2.601 s。
- **guest 侧工作量未同步膨胀（VERIFIED）**：D 每 guest 秒总指令数为 C 的 0.9419x，最高频 `pl022` 访问为 0.8221x，`imaging-resize` 访问/guest s 2,971,555.7→1,908,525.2（0.6422x）。退化发生在**每 guest 秒的宿主执行代价**上，而非 guest 代码进入更重的计算阶段。`stdout.log` 状态行中 guest 推进量在 D 自 guest ~2.23 s 起由约 0.08 s/行骤降至 0.001–0.02 s/行（C 全程稳定 ~0.08 s/行），与宿主侧节流同向。
- **墙钟截断的作用（VERIFIED）**：两轮均因 `--wall-seconds` 到期而终止在 `sample_wave_grid` 中途（C 46.81%、D 79.13% 全网格），这正是 G3.1 画布停在恢复 dimmed 快照 `125b102f…14bcc`（≠ C pass1 golden `1758d7ab…dc694`）的直接原因；但截断只解释「进度不足」，不解释速率比本身。

## 4. 证据等级

| 结论 | 等级 | 依据 / 作用域 |
|---|---|---|
| 输入基线、commit_gate 判定、7/9 dump SHA 一致、脚本 3 处替换 | VERIFIED（字节/日志） | `precondition.txt`、`run_g3_v5core_{c,d}.sh`、`sha256sum`；EMULATOR ONLY |
| 101.03544561138668 → 268.5941500576701 host s/guest s、2.6584x；前段不变、后段 4.4561x；guest 单位工作量未增 | VERIFIED（日志算术 + 模拟器源码） | `stdout.log` `run_report`、`emu-src/crates/emulator/src/board/run_report.rs:10-12,139`；EMULATOR ONLY |
| G3 仍 FAIL：G3.1 画布 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`，G3.5 5/6 PASS、1 FAIL | VERIFIED-RUN + VERIFIED（静态 SHA） | `tools/analyze_v5_g3.py`、docs/258；EMULATOR ONLY |
| 退化由宿主 CPU/内存争用引起（run C/D 期间的其他进程占用、D 可用内存更低） | INFERENCE（资源争用） | Dec 29 17:30–17:42 无同步 CPU 时间序列；docs/262 于 Dec 30 08:31–08:36 实测 `DSH NEXT` 多进程争用 68/39/58%，本轮 08:49:07 实测 90%，仅证明宿主易争用，未证明 Dec 29 归因 |
| 隔离宿主负载后吞吐可恢复至 ~101 host s/guest s、run E 可通过 G3；`--seconds` 值本身引发非线性行为 | UNTESTED（未复现） | 未启动 run E；源 `host.rs` 显示 `--seconds` 仅延后 guest 截止，但二进制行为未实测 |
| 真机 X-H2S 可用/可刷 | UNTESTED / 禁止外推 | 真机全程 NOT TESTED |

## 5. 任务 B：CPU 采样与 run E 条件决策（未启动）

| # | 采样时间（CST） | `Win32_Processor.LoadPercentage` | `fujimod-emulator.exe` | 判定 |
|---|---|---|---|---|
| 1 | 2026-12-30 08:49:07 | **90%** | 无 | >40%，不满足 |
| 2 | 2026-12-30 08:51:59 | **11%**（多处理器均值 16%） | 无 | ≤40%，但第 1 次已超限 |

- 判定条件为「两次均 ≤40% 且无 `fujimod-emulator.exe`」；第 1 次 90% > 40%，且 docs/262 已记录同宿主在 08:31–08:36 于 68/39/58% 间大幅震荡，负载未被证明稳定隔离。
- **决策：不启动 run E**（未复制 `run_g3_v5core_d.sh`、未生成 `run_g3_v5core_e.sh` / `run_g3_v5core_e/`、无新 dump、无 PID 与悬挂进程）。理由：不满足隔离条件，此时 720 s 墙钟预算会再次被争用污染而无法证伪/证实 2.66x 退化归因。

## 6. G3 状态与唯一下一步

- **G3 仍 FAIL**（最新基线 `run_g3_v5core_d/RESULT.md`：G3.1、G3.5 失败；G3.2/3/4 PASS）。**EMULATOR ONLY；模拟器结果不写成真机可用/可刷，X-H2S NOT TESTED。**
- **唯一下一步**：待宿主 CPU 连续多次采样稳定 ≤40% 且 `fujimod-emulator.exe` 为 0 后，再以与 run D 仅 `OUT` 不同的脚本（`run_g3_v5core_e.sh`，`timeout 780`、`--seconds 8 --wall-seconds 720`、DUMP 与所有输入字节不变）执行一次隔离 run E，并核对 `wall_seconds_per_guest_second` 是否回落至 ~101、`stop_reason` 与 `tools/analyze_v5_g3.py run_g3_v5core_e` 的 G3.1/G3.5 结果；在此之前不得盲跑或宣称 G3 PASS。

## 7. 审计

- 未追加 `116_EVIDENCE_LEDGER_2026-12-23.md`，未提交/推送 GitHub，未改 `CONTINUOUS_TASKS.md` 与 `PROJECT_STATE.md`，未改任何 core/patch/bridge/camera JSON/DUMP/G3.1 门禁字节。
- 无自有后台任务或悬挂进程需交回（两次慢速 `grep` 探查已主动取消；无模拟器进程启动）。
