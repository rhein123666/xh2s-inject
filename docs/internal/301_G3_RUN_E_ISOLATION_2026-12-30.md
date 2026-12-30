# 301 · G3 隔离 run E 监护与证据核验（2026-12-30）

> **作用域声明：EMULATOR ONLY / v7.30 / X-H2S 真机 NOT TESTED。** 本文仅记录本机 `fujimod-emulator.exe` 隔离重跑的监护、只读产物核验与与 run D 的对照；未触碰真机、真实 SD 卡、固件/DAT 原件或刷写路径；未写补丁、未修改查看器/模拟器源码、未提交或推送 GitHub、未改 `116_EVIDENCE_LEDGER_2026-12-23.md`、状态文件或旧文档。**模拟器结果不写成真机可用/可刷。**

## 1. 监护结论（VERIFIED / HTTP `/api/status` + `meta.json` + `stdout.log`）

- 总控于 2026-12-30 10:52:18 CST 在隔离条件满足（CPU 连续 3 次 1%/7%/0%、`freeCommit` 14.75 GiB ≥ 10 GiB、无其他 `fujimod-emulator.exe`）时通过 `POST http://127.0.0.1:49773/api/run` 启动，本轮**未重复启动新 run**；每 30–60 s 轮询一次直至 `running=false`。
- `run_id=run_20261230_105218_9484`，PID `12448`，`guest_seconds=8`、`wall_seconds=720`、外层 `timeout 780`。
- `start=1798599138.383176`、`end=1798599789.8158448`、`elapsed_s=651.4`、`exit=0`、`error=null`、`running=false`。
- 终止原因：`stop_reason="guest-time-limit"`（`now=8000000000` ns，即 8.0 guest s 完整跑满；**未撞 `wall-clock-limit`**）。`wall_seconds=636.7117031`（墙钟尚余约 83.3 s），`wall_seconds_per_guest_second=79.5889628875` host s/guest s。
- `first_frame`：guest `0.164238084` s / wall `7.1849322` s；`shooting_screen`：guest `1.442` s / wall `67.8022421` s；总指令 `[4250743640, 453984402, 88183812, 514116297, 1193099625]`（合计 6,500,127,776）；`counts_as_boot=true`、`interactive_window_count=0`、`unmodeled=[]`。
- `stdout.log` 共 1,563 行，SHA256 `5b82debd239965c3f99bff5e526ad988b9a9ce0103e7bcf70acd4ee9d046e6d8`；末尾为终态 JSON（`"stop_reason": "guest-time-limit"`）。

## 2. G3 准出判据核验（VERIFIED-RUN + VERIFIED / 静态 SHA 与 host 逐字节对照）

复核脚本：`E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_run_e_301/audit_g3_run_e.py`（同目录 `diag_cut_run_e.py`、`audit_result_run_e.json`；均在 run E 输出目录之外的独立新目录，逐字复刻 `tools/analyze_v5_g3.py` 全部 G3.1–G3.5 判据）。

**判定：G3 整体 FAIL**，与 run D 相同两项失败：`G3.1 canvas == C pass1 golden`、`G3.5 dump-1b000240.bin == v4 combo G3`。

| 判据 | 结果 | 实测证据 |
|---|---|---|
| G3.1 画布 | **FAIL** | `dump-6100000.bin`（1,193,688 B）SHA256 `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` == run B/C/D 恢复 dimmed 面板快照 ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`；与 golden 差 `11365/298422` 像素、`max_delta=255`、`first_diff_byte=776028` |
| G3.2 快照头 | PASS | `dump-63aefa4.bin`（46,616 B）SHA `4a595d9324f5b3b66f07a82867f6b53ff3109c31bfda0b32c310215be8e58505`；头 `['0x57415635','0x426','0x119','0x400069']` @ `0x63aefa4` |
| G3.3 快照 payload | PASS | SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`（46,600 B，== dimmed panel backdrop） |
| G3.4 快照长度 | PASS | 46,616 B = 16 B 头 + 46,600 B payload |
| G3.5 六侧 dump | **5/6 PASS、1 FAIL** | PASS：`dump-1b000100.bin` `392d85dc…4bd6`、`dump-1b000120.bin` `66687aad…2925`、`dump-1b000180.bin` `6db65fd5…8a0e`、`dump-6800000.bin` `374708ff…37bb`、`dump-4fb6990.bin` `af5570f5…83dfc`；FAIL：`dump-1b000240.bin` `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582`（起始 `6d0000006d000000…`，v4 combo G3 期望 `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`） |

- **画布与恢复快照/底图一致性（VERIFIED）**：画布面板区 `(723,182,233,50)` 裁剪 SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`，与 `dump-63aefa4.bin[16:]` 快照 payload **逐字节相同**；同时 `emulator_panel_zoom.png` 与 `snapshot_backdrop.png` SHA 均为 `fdadb126e58044c0f383f65d28fcd9196ca9eeedb1e8be4bae9f3d714f57f1d2`。即画布面板仍是压暗底图，无琥珀边框、无绿色波形墨迹、无 F-Log2C 标签；面板外 0 px 差异（与 seed 一致）。panel zoom 为 4× nearest-neighbor（`932×200`），画布 PNG 为 `1062×281`。

## 3. 与 run D 对照与 FAIL 归因（VERIFIED-RUN / VERIFIED 算术）

| 项 | run C（5 s/480 s） | run D（8 s/720 s，wall 耗尽） | **run E（8 s/720 s，隔离）** |
|---|---|---|---|
| `stop_reason` | `wall-clock-limit` | `wall-clock-limit` | **`guest-time-limit`** |
| `guest_seconds` / `wall_seconds` | 4.637 / 468.5013613 | 2.601 / 698.6133843 | **8.0 / 636.7117031** |
| `wall_seconds_per_guest_second` | 101.03544561138668 | 268.5941500576701 | **79.5889628875** |
| `EXIT` / `elapsed_s` | 0 / 484 | 0 / 729 | **0 / 651.4** |
| 画布 SHA | `125b102f…14bcc` | `125b102f…14bcc` | **`125b102f…14bcc`** |
| scratch `hist_sum` / 全网格 `16711632` | 7,823,144（46.81%，row 131/x=576） | 13,224,232（79.13%，row 222/x=382） | **3,373,944（20.19%，row 56/x=776）** |
| `dump-1b000240.bin` SHA 前缀 | `582b21f5…` | `a4a833d2…` | **`34f650cb…`** |

- **隔离效果证实（VERIFIED）**：吞吐从 run D 的 268.5941500576701 回落至 **79.5889628875 host s/guest s**（3.37× 加速，优于 run C 的 101.0354），完整跑满 8.0 guest s，且墙钟仍有 83.3 s 余量。
- **FAIL 归因：新根因，不是 wall 预算不足，也不是已知 2.66× 吞吐退化复发。** 精确 cut（dimmed 画布、host_parity 增量 L1=0）落在 **row 56 / x=776（0-based）**，仅完成全网格 `281×1062` 的 20.19%；`dump-6300000.bin` SHA `1094b9357789177648076063784ecdaea237d6781bd7ac799053459f0b60eb9f`、`hist_nz=47931`、edges 932 B SHA `89bf125ff7adb863686736e4de6a32b5dffa20e51d530d5ec33e2beb3581c5c2`（前 466 B `f69de318aec3f200e1fe0b8db036d33493eee7a9f4efed876b6ec209e32337a6`）。
- 关键矛盾：run D 在 2.601 guest s 时已推进到 79.13%（row 222/x=382），run E 在 8.0 guest s 反而只到 20.19%（row 56/x=776）；**网格采样进度与 guest 秒数呈非单调脱钩**，而画布在 guest-time-limit 时仍恢复为 dimmed 快照。因此单纯扩大 wall 预算（run C→D 已证伪）或隔离宿主负载（run E 已证伪）均不足以解决 G3.1；不得据 run E 推断 `--seconds` 加大即可通过，也不得臆断真机可用。

## 4. 产物清单与 SHA256（VERIFIED / run 目录只读）

目录：`E:/AIWorkspace/cache/tmp/wave_gui_v5/runs/run_20261230_105218_9484/`

| 文件 | 字节 | SHA256 |
|---|---:|---|
| `emulator_g3_canvas.png` | 30,978 | `3f37352f17cd6101658360a4f2c1b59a603e5b9d35e5c930ee4ecc5286200df5` |
| `emulator_panel_zoom.png` | 11,102 | `fdadb126e58044c0f383f65d28fcd9196ca9eeedb1e8be4bae9f3d714f57f1d2` |
| `snapshot_backdrop.png` | 11,102 | `fdadb126e58044c0f383f65d28fcd9196ca9eeedb1e8be4bae9f3d714f57f1d2` |
| `diff_emu_vs_golden.png` | 71,336 | `772e65049ca46fba06fd9ffc382cda97faf0a6416e832d3bddfbed4bd34cf770` |
| `dump-6100000.bin` | 1,193,688 | `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` |
| `dump-6300000.bin` | 716,708 | `1094b9357789177648076063784ecdaea237d6781bd7ac799053459f0b60eb9f` |
| `dump-63aefa4.bin` | 46,616 | `4a595d9324f5b3b66f07a82867f6b53ff3109c31bfda0b32c310215be8e58505` |
| `dump-1b000240.bin` | 48 | `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582` |
| `stdout.log` | 9,872,694 | `5b82debd239965c3f99bff5e526ad988b9a9ce0103e7bcf70acd4ee9d046e6d8` |
| `meta.json` | 942 | `1ebcd3b549e264c571762d925f96b2d9f2e5ad505c26146c250819989d1ef177` |
| `board-state.json` | 43,452,629 | `5b6011a5d5f0c87c77837725a1cd7d2f34c74b6f970542faaa963ab8c08245de` |

其余五侧 dump：`dump-1b000100.bin` `392d85dcfb766b34f8c90b681330a45b410439a853c04e5496067eaf34124bd6`、`dump-1b000120.bin` `66687aadf862bd776c8fc18b8e9f8e20089714856ee233b3902a591d0d5f2925`、`dump-1b000180.bin` `6db65fd59fd356f6729140571b5bcd6bb3b83492a16e1bf0a3884442fc3c8a0e`、`dump-6800000.bin` `374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb`、`dump-4fb6990.bin` `af5570f5a1810b7af78caf4bc70a660f0df51e42baf91d4de5b2328de0e83dfc`。另有 `display-ff990000/`、`display-ff9a0000/` 帧输出（不参与 G3 判据）。

## 5. 证据等级

| 结论 | 等级 | 作用域 |
|---|---|---|
| `exit=0`、`elapsed_s=651.4`、`stop_reason=guest-time-limit`、79.5889628875 host s/guest s、输出清单与 SHA | VERIFIED-RUN（HTTP `/api/status`、`meta.json`、`stdout.log`、静态 SHA） | EMULATOR ONLY / v7.30 |
| G3.1/G3.5 FAIL、G3.2/3/4 PASS、画布 == 恢复快照、diff 11,365 像素、cut row 56/x=776、`hist_sum=3,373,944`（20.19%） | VERIFIED-RUN + VERIFIED（逐字节 SHA / host_parity 增量 L1=0） | 模拟器 + host 对照 |
| 吞吐退化归因于宿主争用、隔离后恢复至 79.59 host s/guest s | VERIFIED（本轮实测速率与 docs/264 对照） | 模拟器吞吐；与 G3 正确性无关 |
| 网格进度与 guest 秒数非单调脱钩的具体机制 | UNTESTED / 待定位 | 仅观察事实，未断言核心内部成因 |
| 真机 X-H2S 可用/可刷/显示 | UNTESTED / 禁止外推 | 真机全程 NOT TESTED |

## 6. 唯一下一步

在只读 host 侧对比 run E 与 run B/C/D 的 scratch cut 与 `sample_wave_grid` 推进/画布恢复触发条件（解释为何 8.0 guest s 的 `guest-time-limit` 且墙钟余 83.3 s 时网格仅到 row 56/x=776、20.19%，而 guest 2.601 s 的 run D 曾到 79.13%），据此算出完成全网格 `hist_sum=16,711,632` 所需的 guest 时间，再决定是否做单次受控重跑；**在此之前不得盲跑、不得宣称 G3 PASS，严禁将模拟器结果外推到真机或 SD 写路径。**

## 7. 审计

- 仅新增本文与 `E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_run_e_301/` 下只读核验脚本/结果；未修改查看器/模拟器源码、core/patch/bridge/camera JSON/DUMP/G3.1 门禁字节、116/状态文件/旧文档，未提交或推送 GitHub，未启动任何新 run；run E 结束后无自有后台进程或悬挂 PID。
