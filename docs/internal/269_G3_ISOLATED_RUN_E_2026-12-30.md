# 269 · G3 隔离窗口判定与 run E 未启动（2026-12-30）

> **作用域声明：EMULATOR ONLY / X-H2S 真机 NOT TESTED。** 本轮仅做宿主 CPU 采样与进程检查，未启动 `fujimod-emulator.exe`，未触碰真机、真实 SD 卡、固件/DAT 原件或刷写路径；未修改 core/patch/bridge/camera JSON/DUMP/G3.1 门禁字节。**模拟器结果不写成真机可用/可刷。**

## 1. 低开销窗口判定（VERIFIED / 宿主采样）

判定条件：每 60 秒采样一次 `PowerShell Get-CimInstance Win32_Processor` 的 `LoadPercentage`（多处理器均值，取整），要求连续 3 次 ≤40% 且 `tasklist /FI "IMAGENAME eq fujimod-emulator.exe"` 为无；任一采样 >40% 则连续计数归零。采样起点 2026-12-30 08:58:51 CST，终点 09:04:12 CST，历时 5 分 21 秒（>5 分钟），共 6 次采样。

| # | 采样时间（CST） | `Win32_Processor.LoadPercentage` | `fujimod-emulator.exe` | 连续 ≤40% 计数 | 判定 |
|---|---|---|---|---|---|
| 1 | 2026-12-30 08:58:51 | **76%** | 无 | 0 | >40%，重置 |
| 2 | 2026-12-30 09:00:15 | **57%** | 无 | 0 | >40%，重置 |
| 3 | 2026-12-30 09:01:17 | **25%** | 无 | 1 | ≤40%，计数 1 |
| 4 | 2026-12-30 09:02:19 | **56%** | 无 | 0 | >40%，重置 |
| 5 | 2026-12-30 09:03:20 | **74%** | 无 | 0 | >40%，重置 |
| 6 | 2026-12-30 09:04:12 | **49%** | 无 | 0 | >40%，重置 |

- `fujimod-emulator.exe` 6 次均为 `INFO: No tasks are running which match the specified criteria.`；CPU 在 25%–76% 间剧烈波动，6 次中 5 次 >40%，最大连续 ≤40% 计数仅 1。
- **判定：未获隔离窗口**（宿主负载不满足连续 3 次 ≤40% 的隔离条件，5 分钟内未达成，按条件不空等超过 5 分钟）。

## 2. 是否启动 run E：否

- 未复制 `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_d.sh`，未生成 `run_g3_v5core_e.sh` 与 `run_g3_v5core_e/` 目录，未启动模拟器；因此**无本轮 run E 的全项 G3 结果、SHA、吞吐或 cut**，亦无等待中的 PID/后台进程。
- 理由：docs/264 已证 run C→D 的 2.66x 退化全部发生在 guest 1.442 s 之后且 guest 侧单位工作量反而下降，属宿主侧每 guest 秒执行代价上升；08:49 90% / 08:51:59 11% 与本次 25%–76% 均表明宿主负载高度波动，此时 720 s 墙钟预算会被争用再次污染，无法证伪或证实归因。
- **既有 G3 基线（引用 docs/264 的 `run_g3_v5core_d/RESULT.md`，非本轮 run E 结果）**：G3 FAIL；G3.1 画布 SHA `125b102f…14bcc` ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`；G3.5 5/6 PASS、1 FAIL；吞吐 C 101.03544561138668 → D 268.5941500576701 host s/guest s（2.6584x）；采样 cut row 222 / x=382，`hist_sum` 13,224,232 / 16,711,632（79.13%），`stop_reason=wall-clock-limit`。

## 3. 证据等级

| 结论 | 等级 | 依据 / 作用域 |
|---|---|---|
| 6 次 CPU 25%–76%、无 emulator 进程、未形成连续 3 次 ≤40% | VERIFIED（宿主实时采样） | `Win32_Processor.LoadPercentage` + `tasklist`；EMULATOR ONLY，本轮甚至未启动模拟器 |
| 未启动 run E，无新 dump / RESULT / PID | VERIFIED（本轮操作记录） | 无 `run_g3_v5core_e.sh`、`run_g3_v5core_e/` 与 `fujimod-emulator.exe` |
| run C→D 后段 4.4561x 退化源于宿主争用 | INFERENCE（资源争用） | docs/264 算术定位 + 本轮/历史 CPU 波动；未由隔离 run E 证实 |
| 隔离后吞吐回落至 ~101、G3.1 达 golden、G3.5 6/6、`hist_sum` 16,711,632 | UNTESTED（未复现） | 未启动 run E |
| 真机 X-H2S 可用 / 可刷 | UNTESTED / 禁止外推 | 真机全程 NOT TESTED；**模拟器结果不写成真机可用/可刷** |

## 4. 唯一下一步

待宿主 CPU 连续 3 次（间隔 60 秒）≤40% 且 `fujimod-emulator.exe` 为 0 后，仅把 `run_g3_v5core_d.sh` 复制为 `run_g3_v5core_e.sh`、替换 `OUT` 与输出目录名为 `run_g3_v5core_e`（其余字节、参数、timeout 780、`--seconds 8 --wall-seconds 720`、DUMP、gate 全不变），执行一次隔离 run E 并运行 `E:/AIWorkspace/cache/tmp/wave_core_v5/tools/analyze_v5_g3.py run_g3_v5core_e`，核对 `wall_seconds/guest_seconds` 是否回落至 ~101、G3.1 canvas SHA 是否等于 `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`、G3.5 是否 6/6、`hist_sum` 是否达 16,711,632；在此之前不得盲跑或宣称 G3 PASS。

## 5. 审计

- 未追加 `116_EVIDENCE_LEDGER_2026-12-23.md`，未提交或推送 GitHub，未改 `CONTINUOUS_TASKS.md` 与 `PROJECT_STATE.md`，未改任何 core/patch/bridge/camera JSON/DUMP/G3.1 门禁字节。
- 无自有后台任务；09:04:12 最终采样 `fujimod-emulator.exe` 为无，无悬挂进程需交回。
