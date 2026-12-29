# 256 · G3 预算扩展 C（5 s / 480 s）仍撞 wall-clock-limit 的证据与口径订正（2026-12-29）

> **订正对象**：[255 号文档](255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md) §4/§5/§6 曾把 `--seconds 5 --wall-seconds 480`（外层 `timeout 540`）判为「正确最小修复」，并把本机查看器默认参数改为 5 s / 480 s。Run C 实测证明该预算**仍不足以让 wave_core v5 一次完整渲染收尾**，不是二进制缺陷；原正文保留，本文件为后续订正。
>
> **作用域声明**：`VERIFIED` / `VERIFIED-RUN` 均仅限 **模拟器 fujimod + host 静态/对照分析（`EMULATOR ONLY`）**。本轮无新卡镜像、无写入、无真机步骤；**真机 X-H2S 全程 NOT TESTED**，任何结论不得外推为真机可显示、可刷写或安全可上机。G3 整体仍记 **FAIL**。

## 1. 本轮目的与最小改动

- 目的：在 `run_g3_v5core_b`（3 s guest / 280 s wall，`guest-time-limit` 在末次 core 57.67% 处截断）之后，按 docs/255 的「最小预算扩展」结论做一次受控复跑，验证 5 s guest / 480 s wall 是否足以让 `wave_core v5` 完成一次完整 `wave_render_rgba` 并产出与 C pass1 golden 一致的画布。
- 实测输入：`E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_c/RESULT.md`。
- 最小改动：从 `run_g3_v5core.sh`（1,635 B）派生，仅 3 处替换：
  - `OUT=.../run_g3_v5core_b` → `OUT=.../run_g3_v5core_c`
  - `timeout 360` → `timeout 540`
  - `--seconds 3 --wall-seconds 280` → `--seconds 5 --wall-seconds 480`
- 未改任何固件、DAT、卡镜像或桥/核二进制；前置条件与 run B 完全一致：
  - 注入 TOML `patch_v51_combo_v5core_g3.toml` SHA `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`
  - `wave_core.bin` SHA `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`
  - `bridge_v5/bridge_v5_combo_core.bin` SHA `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f`
  - 相机快照 `E:/AIWorkspace/cache/tmp/wave_bridge/step4_smoke/camera_vg_smoke.json`
  - 模拟器 `E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe`，env `FUJIMOD_SMAPH_CPU=1`、`FUJIMOD_DMP_CPU=1`
  - dump 列表：`0x6100000:1193688;0x6300000:716708;0x63aefa4:46616;0x1b000100:24;0x1b000120:32;0x1b000180:36;0x1b000240:48;0x6800000:16;0x4fb6990:8`

## 2. 关键实测结果（VERIFIED-RUN / EMULATOR ONLY）

### 2.1 预算与终止原因（核心发现）

| 项 | run B（3 s / 280 s） | run C（5 s / 480 s） |
|---|---|---|
| `stop_reason` | `guest-time-limit` | **`wall-clock-limit`** |
| `guest_seconds` | 3.0 | **4.637** |
| `wall_seconds` | 213.17 | **468.5013613** |
| 实测速率 | ~71 host s / guest s | **101.0354 host s / guest s** |
| T0 / T1 | — | **1798535860 / 1798536344** |
| `EXIT` / `elapsed_s` | 0 / — | **0 / 484** |
| 末态 CPU0 PC | `0x6000698` | **`0x60005e4`**（`lr=0xdf`, `x0=0xff`） |
| CPU1–3 / CPU4 | — | `0x18017f0` / `0x2f5a` |
| `first_frame` | — | guest 0.164238084 s / wall 7.7429897 s |
| `shooting_screen` | — | guest 1.442 s / wall 91.2670102 s |

- **结论（VERIFIED-RUN，INFERRED 归因）**：墙钟预算 480 s 在 guest 仅推进 4.637 s 时被耗尽，换算约 101.0354 host s 每 guest s；要覆盖一次完整 core 渲染需按该速率继续放大墙钟预算（并放宽 `timeout`），而不是修改 core/桥二进制。5 s guest 上限本身尚未触达，这次失败的是 wall 侧。

### 2.2 G3 判据分项

| 判据 | 结果 | 证据等级 / 精确数值 |
|---|---|---|
| G3.1 画布 SHA | **FAIL** | `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc`（恢复的压暗快照）≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`；与 run B 同 SHA。首个差异字节偏移 `776028` |
| G3.2 头 | PASS | `[0x57415635, 1062, 281, 0x400069]`（`VERIFIED-RUN` / `dump-6100000.bin`）。注：该 magic 代表 magic 字写入成功，不代表画布完成 |
| G3.3 快照 payload | PASS | SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129` |
| G3.4 快照长度 | PASS | 46,616 B（`0x63aefa4` 面板快照） |
| G3.5 结果槽/控制字 | **5/6 PASS** | PASS：`dump-1b000100.bin`（`392d85dc…`）、`dump-1b000120.bin`（`66687aad…`）、`dump-1b000180.bin`（`6db65fd5…`）、`dump-6800000.bin`（`374708ff…`）、`dump-4fb6990.bin`（`af5570f5…`）；FAIL：`dump-1b000240.bin` SHA `582b21f583529e30aa24aa07ddad743a8823cc1608045d7fc5bf65a326126cd3`，开头 `35000000...` vs v4 `1b000000...` |
| rc 字 | 记录 | `0x1b00104=0`、`0x1b00124=0` |
| 整体 G3 | **FAIL** | G3.2/3/4 PASS、G3.5 5/6 PASS、G3.1 FAIL，且 `stop_reason="wall-clock-limit"` |

### 2.3 截断剖面与 host 对照（VERIFIED / STATIC + HOST）

- scratch `hist_sum=7823144`（host 全量 `16711632`）；edges 前 466 B SHA `53e2118b143fca0b3530225752d291cc8c2434e0e0fffffac2efce67806bc278`（host 全量 `a89eeceb35dfdb9592352ea747079b97be7b62632f17b74c406ae3af013b8bfc`）；精确截断行 **row 131（0-based）**、暗化画布 **x=576**。
- scratch dump 全量 SHA `782e918496331d70bfe06bd67279eab290058061e76d100da80d82c838755d9a`；预期全量 `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`。
- host 全网格对照由 `tools/analyze_v5_g3.py` / `tools/diag_g31.py` / `run_g3_v5core_c/verify_c.py` 使用 `wave_core_v4/tools/host_parity.py` 与 `wave_bridge/tools/commit_gate.py`（`scope: host`）给出，均复现 `hist_sum=16711632`、`edges_sha=a89eeceb…`。
- 与 run B 对比：run B 在 row 162 / x=178、hist_sum `9644488` 处截断；run C 推进到 row 131，表明渲染确实随 guest 时间继续推进但**仍未跑到末行**，且两者画布 SHA 都为 `125b102f…14bcc`（恢复的压暗快照，非完成态）。
- 证据分级来源：`EMULATOR DUMP` = 全部 `dump-*.bin`、`stdout.log` 终态、`timing.txt`、`precondition.txt`；`STATIC` = SHA/头/字检查、golden `tools/golden_v5_c_pass1.rgba`、`tools/rust_v5_hist.bin`/`rust_v5_edges.bin`、v4 combo 对照 dump；`HOST` = 上述 host 对照脚本。

## 3. 口径订正与不应改动项

1. **docs/255 §4/§5/§6 的「5 s/480 s 是正确最小修复」已被 run C 证伪（订正于本文件，不删原文）**：5 s/480 s 撞 `wall-clock-limit`，不能作为 G3 收敛预算。
2. **本机查看器默认参数需另行更新**：`E:/AIWorkspace/cache/tmp/wave_gui_v5/server.py` 与 `index.html` 当前默认仍为 `guest=5 / wall=480`（POST 上限 540、外层 `timeout 540`）。应由另一任务把默认改为 `guest=8 / wall=720`（POST/外层 `timeout 780`）；本轮**不修改查看器代码**，仅登记此待办。
3. **不作二进制改动**：G3.1 画布非 golden 是预算截断所致，已有静态证据（docs/255 §3/§4）排除「core 完成后恢复快照」；不因此改 core/桥/补丁/卡镜像。
4. **禁止越界宣称**：G3 仍 FAIL；`EMULATOR ONLY`，`VERIFIED-RUN` 只说明模拟器运行事实；真机 X-H2S `NOT TESTED`，不得写入 SD 卡或执行刷写。

## 4. 唯一下一步

**等待主代理已委派给 `g31-rerunner-d` 的 run D（`--seconds 8 --wall-seconds 720`，外层 `timeout 780`）完整结果**，按 `tools/analyze_v5_g3.py` 核对 G3.1 画布 SHA 是否匹配 C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`，并核对 `stop_reason`、scratch `hist_sum`/edges SHA 与 G3.5 的 `dump-1b000240.bin`。run D 结果未出前不得宣称 G3 PASS，也不得同步「已通过」口径；另由独立任务更新查看器默认至 8 s / 720 s（timeout 780）。

## 5. 证据等级总表

| 结论 | 证据等级 | 适用范围 | 来源 |
|---|---|---|---|
| 5 s / 480 s 仍撞 `wall-clock-limit`（guest 4.637 s / wall 468.5013613 s / 101.0354 host s per guest s） | `VERIFIED-RUN` | 模拟器 fujimod / `EMULATOR ONLY` | `run_g3_v5core_c/RESULT.md`、`timing.txt`、`stdout.log` |
| G3.2/3/4 PASS、G3.5 5/6 PASS、G3.1 画布 SHA `125b102f…14bcc` ≠ golden `1758d7ab…dc694` | `VERIFIED-RUN` + `VERIFIED`（静态 SHA） | 模拟器 fujimod + host 对照 | `run_g3_v5core_c/RESULT.md`、`dump-*.bin`、本文件 §2.2 |
| 截断在 row 131（0-based）/ x=576，scratch hist_sum `7823144` vs host `16711632`，edges 前 466 B SHA `53e2118b…6bc278` | `VERIFIED-RUN` + `VERIFIED`（host 对照） | 模拟器 + host 对照 | 本文件 §2.3 |
| 按 ~101.0354 host s/guest s 放大墙钟预算是必要方向，二进制无需改动 | `INFERRED` | 模拟器 / 归因 | 本文件 §2.1、docs/255 §3–§4 |
| G3 整体 PASS、查看器默认 8 s/720 s 已生效、真机 X-H2S 可用/安全可刷 | `UNTESTED` / 待办 | 真机 / 待执行 | 项目工程纪律；run D 未出结果 |
