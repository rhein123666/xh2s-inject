# 258 · G3 预算扩展 D（8 s / 720 s）仍撞 wall-clock-limit 与吞吐退化（2026-12-29）

> **作用域声明**：`VERIFIED-RUN` / `VERIFIED` 仅适用于**本机 fujimod 模拟器 + host 静态/对照分析（`EMULATOR ONLY`）**。本轮无新卡镜像、无真机步骤；**真机 X-H2S 全程 NOT TESTED**，任何结论不得外推为真机可显示、可刷写或安全可上机。**G3 整体仍记 FAIL。**
> **承接**：docs/256 记录 run C（5 s / 480 s，`timeout 540`）仍撞 `wall-clock-limit`（101.0354 host s/guest s），并列出把预算扩到 8 s / 720 s（`timeout 780`）的 run D 为下一实验；本文件记录 run D 的实测结果。docs/255 §4/§5/§6「5 s/480 s 是正确最小修复」已由 docs/256 订正，run D 进一步证明仅扩大预算不是充分条件。

## 1. 目的与最小改动（VERIFIED / 静态字节）

- 目的：在 run C 之后按受控单变量把墙钟预算扩至 720 s（guest 目标 8 s，外层 `timeout 780`），验证 `wave_core v5` 是否能在一次完整渲染中产出与 C pass1 golden 一致的画布。
- 实测输入（只读）：`E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_d/RESULT.md`（并核对同目录 `timing.txt`、`precondition.txt` 与 `dump-*.bin` SHA）。
- 最小改动：`run_g3_v5core_d.sh`（1,635 B，UTF-8 无 BOM，SHA256 `0e57fa1766d8ab28267a42a0127dc80d2f260f581e5633726b84e6f99e77e011`）由 `run_g3_v5core_c.sh` 派生，仅 3 处字节替换：
  - `OUT="$V5/run_g3_v5core_c"` → `OUT="$V5/run_g3_v5core_d"`
  - `timeout 540` → `timeout 780`
  - `--seconds 5 --wall-seconds 480` → `--seconds 8 --wall-seconds 720`
- 未改 core / patch / bridge / camera config / env / DUMP 列表 / G3.1 门禁，未生成新卡镜像。前置条件 `PRECONDITION OK`（`ok: true`、`min_commit_kb: 10000000`、`emulator_procs: 0`）：
  - 注入 TOML `patch_v51_combo_v5core_g3.toml` SHA256 `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`
  - `wave_core.bin` SHA256 `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`
  - `bridge_v5/bridge_v5_combo_core.bin` SHA256 `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f`
  - 相机快照 `E:/AIWorkspace/cache/tmp/wave_bridge/step4_smoke/camera_vg_smoke.json`；模拟器 `E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe`；env `FUJIMOD_SMAPH_CPU=1`、`FUJIMOD_DMP_CPU=1`
  - DUMP：`0x6100000:1193688;0x6300000:716708;0x63aefa4:46616;0x1b000100:24;0x1b000120:32;0x1b000180:36;0x1b000240:48;0x6800000:16;0x4fb6990:8`

## 2. 实测结果（VERIFIED-RUN / EMULATOR ONLY）

### 2.1 预算、终止原因与吞吐退化（核心发现）

| 项 | run B（3 s / 280 s） | run C（5 s / 480 s） | run D（8 s / 720 s） |
|---|---|---|---|
| `stop_reason` | `guest-time-limit` | `wall-clock-limit` | **`wall-clock-limit`** |
| `guest_seconds` | 3.0 | 4.637 | **2.601**（`now=2601000000` ns） |
| `wall_seconds` | 213.17 | 468.5013613 | **698.6133843** |
| 实测速率 | ~71 host s / guest s | 101.0354 host s / guest s | **268.5941500576701 host s / guest s** |
| T0 / T1 / `EXIT` / `elapsed_s` | — | `1798535860` / `1798536344` / 0 / 484 | **`1798536600` / `1798537329` / `0` / `729`** |
| 末态 CPU0 PC | `0x6000698` | `0x60005e4`（`lr=0xdf`, `x0=0xff`） | **`0x60006b0`（`lr=0x6f`, `x0=0xe9`）** |
| `first_frame` | — | guest 0.164238084 s / wall 7.7429897 s | **guest 0.164238084 s / wall 7.3621249 s** |
| `shooting_screen` | — | guest 1.442 s / wall 91.2670102 s | **guest 1.442 s / wall 88.8219494 s** |

- **核心结论（VERIFIED-RUN）**：仅增加墙钟预算**没有解决** G3；run D 吞吐从 101.0354 退化到 268.5941500576701 host s/guest s（约 **2.66x 退化**），导致 720 s 墙钟预算内 guest 进度反而比 run C 更少（2.601 s < 4.637 s），仍以 `wall-clock-limit` 终止在 `sample_wave_grid` 中途。吞吐退化是本次实验的主要变量；其成因（宿主 CPU 负载/竞争等）**INFERRED / 未证**，本轮不启动任何负载复现或新 run。
- CPUs 1–4 末态 PC：`0x17f15d4`、`0x18017f0`、`0x18051dc`、`0x3800`（`stdout.log` 终态 JSON）。

### 2.2 G3 判据分项（`tools/analyze_v5_g3.py run_g3_v5core_d` → `RESULT=FAIL`）

| 判据 | 结果 | 证据等级 / 精确数值 |
|---|---|---|
| G3.1 画布 SHA | **FAIL** | `VERIFIED-RUN` + `VERIFIED`（静态 SHA）：`dump-6100000.bin`（1,193,688 B）SHA256 `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` == 恢复的 dimmed 面板快照（`eq_dimmed True`）≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`；`first_diff_vs_golden=776028` |
| G3.2 头 | PASS | `[0x57415635, 1062, 281, 0x400069]` @`0x63aefa4`；`dump-63aefa4.bin`（46,616 B）SHA256 `4a595d9324f5b3b66f07a82867f6b53ff3109c31bfda0b32c310215be8e58505` |
| G3.3 快照 payload | PASS | SHA256 `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`（== dimmed panel backdrop 期望，`first_diff=None`） |
| G3.4 快照长度 | PASS | 46,616 B = 16 B 头 + 46,600 B payload |
| G3.5 结果槽/控制字 | **5/6 PASS、1 FAIL** | PASS：`dump-1b000100.bin` `392d85dcfb766b34f8c90b681330a45b410439a853c04e5496067eaf34124bd6`、`dump-1b000120.bin` `66687aadf862bd776c8fc18b8e9f8e20089714856ee233b3902a591d0d5f2925`、`dump-1b000180.bin` `6db65fd59fd356f6729140571b5bcd6bb3b83492a16e1bf0a3884442fc3c8a0e`、`dump-6800000.bin` `374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb`、`dump-4fb6990.bin` `af5570f5a1810b7af78caf4bc70a660f0df51e42baf91d4de5b2328de0e83dfc`。FAIL：`dump-1b000240.bin` SHA256 `a4a833d21f555f3f7a85d635173f15611c10e2bb548f65addf6cb4140eb612b4`，起始 `1400000014000000...`（run C `582b21f5…` 起始 `35000000...`；v4 combo G3 `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904` 起始 `1b000000...`） |
| rc 字 | 记录 | `0x1b00104 = 0x0`、`0x1b00124 = 0x0` |
| 整体 G3 | **FAIL** | `fails=['G3.1 canvas == C pass1 golden', 'G3.5 dump-1b000240.bin == v4 combo G3']` |

### 2.3 截断剖面与 host 逐字节对照（VERIFIED-RUN + VERIFIED / HOST）

- scratch `dump-6300000.bin`（716,708 B）：`hist_sum=13224232`（`hist_nz=54708`），HOST 全网格预测 `16711632`（约 **79.1%**）；全量 SHA256 `2dc1c5b357c63b76a7bd3428ddaf8e5bc1e9cbf659201f4d2f37e09041461a3c`（全网格预测 `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`）。
- `edges` 前 466 B（位于 `(NEED-233)*4`）SHA256 `355c44337e8de50906a4ec025eb9437ac313980c702d468105c5fb8992662b14`（HOST 全网格 `a89eeceb35dfdb9592352ea747079b97be7b62632f17b74c406ae3af013b8bfc`）；完整 932 B edges SHA256 `8b82ca6f0bb2e84486678819fb01670e240f805b38beaf976f6855e691014d10`。
- HOST `tools/diag_g31.py`（OUT 在内存中指向 `run_g3_v5core_d`，工具文件未改）：`dimmed best_l1 21448 at_row 222 diff_words 721`、`exact_rows []`（cut 在行中）、`seed best_l1 661320 at_row 222`、`golden best_l1 530614 at_row 222`、`dump_hist_sum 13224232`、`ref_hist_sum 16711632`、`edges_equal_ref False`。
- **精确 cut（VERIFIED / host_parity 增量对照）**：dimmed 画布 **row 222（0-based，第 223 行）、x=382（0-based，最后累计像素）**；222 整行 + 383 像素 = 236,147 像素 @ `weight_q8=56` → `hist_sum=13224232`；到该 cut 时 histogram 与 dump 逐字一致（0 差异），edges 前 466 B 与 host 增量一致（0 差异，SHA `355c4433…`）。
- 与 run B（row 162 / x=178、`hist_sum=9644488`、guest 3.0 s / wall 213.17 s、`guest-time-limit`）、run C（row 131 / x=576、`hist_sum=7823144`、guest 4.637 s / wall 468.5013613 s、`wall-clock-limit`）对比：run D 的采样 cut 明显推进到 row 222 / x=382，但因吞吐退化，guest 秒数更少；画布仍是恢复的 dimmed 快照，G3.1 门禁未放宽，core/桥/补丁字节未改。

## 3. 本机工具状态记录（VERIFIED / HOST OVERLAY，仅状态登记）

- 本机波形查看器 `E:/AIWorkspace/cache/tmp/wave_gui_v5/server.py` 与 `index.html` 默认已由 `5 s / 480 s`、`timeout 540` 改为 `8 s / 720 s`、`timeout 780`（边界 `1..60` / `10..780`），已重启于 `http://127.0.0.1:49773`（PID 4408）；`GET /` 200、`/api/status`、400 边界验证通过。
- **仅作本机工具状态记录**；查看器参数变更不构成 G3 通过证据，也不改变 G3 仍 FAIL 的口径。

## 4. 证据等级总表

| 结论 | 证据等级 | 适用范围 | 来源 |
|---|---|---|---|
| `stop_reason="wall-clock-limit"`、`guest_seconds=2.601`、`wall_seconds=698.6133843`、268.5941500576701 host s/guest s、T0=`1798536600`/T1=`1798537329`/`EXIT=0`/`elapsed_s=729`、CPU0 PC `0x60006b0` | `VERIFIED-RUN` | 模拟器 fujimod / `EMULATOR ONLY` | `run_g3_v5core_d/RESULT.md`、`timing.txt`、`stdout.log` |
| G3.2/3/4 PASS、G3.5 5/6 PASS、G3.1 画布 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`、G3 整体 FAIL | `VERIFIED-RUN` + `VERIFIED`（静态 SHA） | 模拟器 + host 对照；真机未测 | `run_g3_v5core_d/RESULT.md`、`dump-*.bin`、本文件 §2.2 |
| cut = row 222（0-based）/ x=382、`hist_sum=13224232` vs host `16711632`（~79.1%）、edges 前 466 B SHA `355c4433…` 与 host_parity 到 cut 0 差异 | `VERIFIED-RUN` + `VERIFIED`（host 增量对照） | 模拟器 + host 对照 | `tools/diag_g31.py`、`run_g3_v5core_d/verify_d.py`、本文件 §2.3 |
| `run_g3_v5core_d.sh` 仅 3 处字节替换、SHA `0e57fa17…e011`；core/patch/bridge/camera/env/DUMP/G3.1 gate 未改 | `VERIFIED`（静态字节） | host 静态 | `run_g3_v5core_d.sh`、`precondition.txt` |
| 吞吐退化 2.66x 是主要变量；仅增加墙钟预算未解决 G3 | `INFERRED`（归因与外推） | 模拟器 / 归因 | 本文件 §2.1；run B/C/D 速率对比 |
| 查看器默认 8 s / 720 s、timeout 780 已重启于 `49773`（PID 4408） | `VERIFIED`（本机 HTTP + 源码） | HOST OVERLAY / 本机工具 | `E:/AIWorkspace/cache/tmp/wave_gui_v5/server.py`、`index.html` |
| G3 整体 PASS、吞吐退化根因确定、真机 X-H2S 可用/安全可刷 | `UNTESTED` | 真机 / 待执行 | 项目工程纪律；本轮不启动新 run |

## 5. 唯一下一步

**隔离宿主 CPU 负载后，在宿主吞吐恢复到 ≤~101 host s/guest s 的条件下重跑完整 ≥8 guest s 网格，或先定位吞吐退化来源**；按 `tools/analyze_v5_g3.py` 核对 G3.1 画布 SHA 是否等于 C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694` 及 `stop_reason`、scratch `hist_sum`/edges、G3.5 `dump-1b000240.bin`。**因 17:58 截止本轮不执行**（严禁新 G3 run、严禁 CPU 重负载）。结果未出前不得宣称 G3 PASS，不得进入真机/SD 写路径。

**核心结论：增加墙钟预算未解决，吞吐退化 2.66x 是主要变量；G3 仍 FAIL；EMULATOR ONLY，real X-H2S NOT TESTED。**
