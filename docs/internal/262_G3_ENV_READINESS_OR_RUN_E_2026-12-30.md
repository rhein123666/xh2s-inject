# 2026-12-30 G3 宿主负载就绪评估（未启动 run E）

**范围声明：EMULATOR ONLY / X-H2S 真机 NOT TESTED。** 本轮仅做宿主 CPU 采样与条件决策，未启动 `fujimod-emulator.exe`，未触碰真机、真实 SD 卡、固件/DAT 原件或刷写路径；未修改 core/patch/bridge/camera JSON/DUMP/G3.1 门禁字节。**模拟器结果不写成真机可用/可刷。**

## 1. 宿主 CPU 采样表（共 3 次，约 2 分钟间隔）

主机：Intel Pentium Gold G5400 @ 3.70 GHz，2 核 / 4 逻辑处理器；`Win32_Processor.LoadPercentage` 为瞬时平均负载，`Get-Process.CPU` 为进程自启动以来的累计 CPU 秒数（非瞬时百分比）。

| # | 采样时间 (CST) | LoadPercentage | 前 10 占用进程（Name:Id, CPU 累计秒 / WorkingSet 字节） | `fujimod-emulator.exe` | 主要占用来源与归属 |
|---|---|---|---|---|---|
| 1 | 2026-12-30 08:31:00 | 68% | `DSH NEXT`:3640 49.171875 / 408113152；`DSH NEXT`:2352 41.46875 / 175890432；`DSH NEXT`:6376 37 / 823824384；`dwm`:1264 29.796875 / 78815232；`DSH NEXT`:8504 19.28125 / 460554240；`DSAService`:3840 17.5 / 103854080；`msedge`:9688 15.875 / 156909568；`HipsDaemon`:1880 15.21875 / 246460416；`msedge`:9456 14.84375 / 242589696；`msedge`:7916 11.84375 / 230744064 | 无 | 宿主 harness/agent 宿主进程（`DSH NEXT`，含 GPU/renderer/billion-context）、Windows `dwm`、Intel `DSAService`、火绒 `HipsDaemon`、Edge；**均非本项目模拟器残留，可安全忽略其归属，但其 CPU 争用会污染吞吐测量** |
| 2 | 2026-12-30 08:33:57 | 39% | `DSH NEXT`:2352 152.859375 / 147755008；`DSH NEXT`:3640 141.15625 / 297992192；`dwm`:1264 76.8125 / 77160448；`DSH NEXT`:6376 50.484375 / 765460480；`SurSvc`:3164 49.328125 / 109912064；`DSH NEXT`:8504 31.859375 / 215384064；`python`:11704 20.546875 / 798654464；`DSAService`:3840 17.5 / 103817216；`System`:4 16.21875 / 1404928；`msedge`:9688 15.96875 / 139161600 | 无 | 同上，新增 Intel `SurSvc` 与瞬时 `python`（采样 3 已退出）；非本项目模拟器 |
| 3 | 2026-12-30 08:36:02 | 58% | `DSH NEXT`:2352 221 / 147898368；`DSH NEXT`:3640 198.78125 / 300806144；`dwm`:1264 90.875 / 77205504；`DSH NEXT`:6376 56.265625 / 713490432；`SurSvc`:3164 49.328125 / 109969408；`DSH NEXT`:8504 34.953125 / 214122496；`System`:4 17.984375 / 1404928；`DSAService`:3840 17.5 / 103866368；`msedge`:9688 16 / 134881280；`HipsDaemon`:1880 15.3125 / 245473280 | 无 | 同上；`DSH NEXT` 主进程与子进程均于 08:29:12–08:29:49 启动（本会话宿主），CPU 随 agent 活动持续攀升，故负载高度波动 |

- 命令行核验（`Win32_Process.CommandLine`，08:36）：`DSH NEXT` 全部为 `D:\DSH\DSH NEXT\DSH NEXT.exe` 的 Electron host / gpu-process / renderer / billion-context / connector / cua 子进程；`dwm.exe`、`SurSvc.exe`（Intel SUR/QUEENCREEK）、`DSAService.exe`（Intel DSA）、`HipsDaemon.exe`（`D:\Huorong\Sysdiag\bin\HipsDaemon.exe`）、`msedge.exe` 均为系统/浏览器/安全软件；无 `python`/`bash`/`fujimod-emulator.exe` 残留（`dasHost.exe`/`meshcall-router.exe` 为 DSH 附带服务）。
- 三次正式采样负载 68% / 39% / 58%（均值约 55%），附属即时读数 08:36:10 为 39%；负载在阈值附近大幅震荡，非稳定空闲。

## 2. 条件决策：不启动 run E

- 判定条件：第 3 次采样后 CPU 平均负载 ≤40% 且无其他 `fujimod-emulator.exe` 进程才执行完整预算重跑 E。
- 实测：第 3 次采样 `LoadPercentage=58%` > 40%；虽 `fujimod-emulator.exe` 为 0，但负载条件不满足，**按约定不启动模拟器、不复制 `run_g3_v5core_d.sh` 为 `run_g3_v5core_e.sh`、不产生任何新 dump**。
- 理由：run C 吞吐 101.04 host s/guest s、run D 退化至 268.59 host s/guest s（2.66x，成因未证），且宿主 `DSH NEXT` 多进程在采样窗口内持续活动；此时启动 720 s 墙钟预算的模拟机会再次因墙钟耗尽停在网格中途，并进一步污染吞吐归因数据。

## 3. G3 结果状态（本轮无新运行）

- 本轮无 run E 结果/SHA/吞吐/cut/RESULT.md；未生成 `run_g3_v5core_e/`。
- 既有最新基线仍为 `run_g3_v5core_d/RESULT.md`（EMULATOR DUMP + STATIC，2026-12-29）：`RESULT=FAIL`，`fails=['G3.1 canvas == C pass1 golden', 'G3.5 dump-1b000240.bin == v4 combo G3']`；`stop_reason="wall-clock-limit"`，`elapsed_s=729`，`guest_seconds=2.601`，`wall_seconds_per_guest_second=268.5941500576701`；G3.2/G3.3/G3.4 PASS，G3.5 5/6 PASS；scratch cut 停在 dimmed 画布 row 222/x=382、`hist_sum=13224232`（HOST 全网格 `16711632`），画布 SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc`（恢复 dimmed 面板快照）≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`。
- **G3 仍 FAIL**；所有上述结论仅属模拟器与 host 对照，**不构成真机可用/可刷证据，真机 X-H2S NOT TESTED**。

## 4. 证据等级

| 项目 | 等级 | 作用域 |
|---|---|---|
| 3 次 CPU 负载与进程归属采样 | VERIFIED（HOST 瞬时 `Win32_Processor.LoadPercentage` + `Get-Process` + `Win32_Process.CommandLine`） | 宿主环境就绪度；与 G3 正确性无关 |
| 不启动 run E 的决策 | VERIFIED（按第 3 次采样 58% > 40% 条件分支） | 仅环境门禁；无新模拟器数据 |
| run D 既有结果引用 | VERIFIED-RUN + VERIFIED（静态 SHA） | EMULATOR ONLY / host 对照；真机 X-H2S NOT TESTED |

**严禁将模拟器结果写成真机可用/可刷。** 本轮纯离线环境与文档操作，无任何刷写、卡镜像或硬件路径动作。

## 5. 唯一下一步

隔离宿主 CPU 争用（待 `DSH NEXT`/浏览器/系统服务空闲），在连续核验 CPU 平均负载 ≤40% 且 `fujimod-emulator.exe` 为 0 后，再以与 run D 仅 `OUT` 不同的脚本执行一次完整 ≥8 guest s 的 run E（复制 `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_d.sh` 为 `run_g3_v5core_e.sh`，仅替换 `OUT="$V5/run_g3_v5core_e"`，其余参数、`timeout 780`、`--seconds 8 --wall-seconds 720`、DUMP 列表及 core/patch/bridge/camera JSON/G3.1 门禁字节完全不变），并按 `tools/analyze_v5_g3.py run_g3_v5core_e` 生成 RESULT.md；若宿主吞吐仍显著高于 ~101 host s/guest s，先定位吞吐退化来源而不重复盲跑。

## 6. 审计与挂起进程

- 未启动任何模拟器；无自有后台任务或悬挂进程需交回 PID。
- 未修改 core/patch/bridge/camera JSON/DUMP/G3.1 门禁字节，未提交或推送 GitHub，未改 `CONTINUOUS_TASKS.md` 与 `PROJECT_STATE.md`；仅新增本文件并在项目版 `116_EVIDENCE_LEDGER_2026-12-23.md` 追加一行。
