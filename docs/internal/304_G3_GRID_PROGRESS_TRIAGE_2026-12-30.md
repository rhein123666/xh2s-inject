# 304. G3 网格推进与画布恢复触发条件只读分诊（run E vs B/C/D）

> 证据等级：**VERIFIED-RUN（既有 dump/RESULT/stdout）+ VERIFIED（host 静态对照）**；适用范围 **v7.30 / EMULATOR ONLY / HOST STATIC ANALYSIS / 真机 X-H2S NOT TESTED**。
> 本轮只读，未启动模拟器、未开新 run、未补丁/打包/写 SD/触真机或原件、未改 `docs/116`/状态文件/旧文档、未提交或推送 GitHub。不宣称 G3 PASS，不写真机或 SD 写路径可用，不给补丁地址或真机动作。

## 1. 输入与范围

- 任务来源：`docs/301_G3_RUN_E_ISOLATION_2026-12-30.md` §6 唯一下一步（只读对比 run E 与 B/C/D 的 scratch cut 与 `sample_wave_grid` 推进/画布恢复触发条件，算出完成全网格所需的 guest 时间，再决定是否单次受控重跑）。
- 只读脚本与输出：`E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_grid_triage_304/triage_304.py`、同目录 `triage_304.json`（四轮 dump SHA256、cut、`RESULT.md`/`meta.json`/`stdout.log` 状态行汇总）。
- host 参考实现：`E:/AIWorkspace/cache/tmp/wave_core_v5/src/lib.rs`、`wave_core.elf`；门禁/诊断：`E:/AIWorkspace/cache/tmp/wave_core_v5/tools/analyze_v5_g3.py`、`E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_run_e_301/audit_g3_run_e.py`、`diag_cut_run_e.py`、`E:/AIWorkspace/cache/tmp/wave_bridge/tools/commit_gate.py`。
- 静态反汇编与源码：`E:/AIWorkspace/cache/tmp/frame_bridge_tail/frame_bridge_18a2fd4.md`、`docs/255`、`docs/272`、`E:/AIWorkspace/2026-12-15-14-25-59/emu-src/crates/emulator-cpu/src/timeline.rs`、`emu-src/catalog/bodies/xh2s/body.json`（`ticks_per_second=1000000000`）、`emu-src/crates/emulator-boot/src/xp5/run_report.rs`。
- 输入一致性（VERIFIED）：B/C/D/E 的 `patch_v51_combo_v5core_g3.toml`（SHA `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`）、`wave_core.bin`（`1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`）、`bridge_v5_combo_core.bin`（`f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f`）、DUMP 串、`FUJIMOD_SMAPH_CPU=1`/`FUJIMOD_DMP_CPU=1` 全同；仅预算与输出目录不同。

## 2. B/C/D/E 证据表（VERIFIED）

| 项 | run B | run C | run D | run E |
|---|---|---|---|---|
| 目录 | `wave_core_v5/run_g3_v5core_b` | `.../run_g3_v5core_c` | `.../run_g3_v5core_d` | `wave_gui_v5/runs/run_20261230_105218_9484` |
| 预算（guest s / wall s） | 3 / 280 | 5 / 480 | 8 / 720 | 8 / 720 |
| `stop_reason` | `guest-time-limit` | `wall-clock-limit` | `wall-clock-limit` | `guest-time-limit` |
| guest s（实测） | 3.0 | 4.637 | 2.601 | 8.0 |
| wall s | 213.1720068 | 468.5013613 | 698.6133843 | 636.7117031 |
| host s/guest s | 71.0573 | 101.0354 | 268.5942 | 79.5890 |
| 状态行数 | 21 | 47 | 34 | 65 |
| total instructions（末条状态行） | 2,192,589,278 | 3,614,756,837 | 1,914,798,504 | 6,494,616,075 |
| 末态 CPU0 PC | `0x18017f0` | `0x9000194` | `0x6000660` | `0x60005f4` |
| scratch `hist_sum` | 9,644,488 | 7,823,144 | 13,224,232 | **3,373,944** |
| 占全网格 16,711,632 | 57.71% | 46.81% | 79.13% | **20.19%** |
| `hist_nz` | 53,851 | 53,195 | 54,708 | 47,931 |
| 精确 cut（0-based） | row 162 / x=178 | row 131 / x=576 | row 222 / x=382 | **row 56 / x=776** |
| 采样像素累计 | 172,223 | 139,699 | 236,147 | 60,249 |
| `dump-6300000.bin` SHA256 | `f7d62ad63d4ac51895fde15f7d07acaabab6c4269f7ba81a5c2c6d23e5aa43fa` | `782e918496331d70bfe06bd67279eab290058061e76d100da80d82c838755d9a` | `2dc1c5b357c63b76a7bd3428ddaf8e5bc1e9cbf659201f4d2f37e09041461a3c` | `1094b9357789177648076063784ecdaea237d6781bd7ac799053459f0b60eb9f` |
| edges 前 466 B SHA256 | `882fb291…b2e83` | `53e2118b…6bc278` | `355c4433…2b14` | `f69de318…337a6` |
| `dump-1b000240.bin` SHA256（**作废（被 docs/312 推翻）**：旧「== v4 combo G3，6/6」与 C/D/E「5/6」初值/异常解读已作废；新值：combo 桥调用计数，VERIFIED，docs/305 §1.2 / docs/312 §1） | `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`（== v4 combo G3 27 次，6/6） | `582b21f583529e30aa24aa07ddad743a8823cc1608045d7fc5bf65a326126cd3`（53 次，5/6：仅前 2 词不同） | `a4a833d21f555f3f7a85d635173f15611c10e2bb548f65addf6cb4140eb612b4`（20 次，5/6：仅前 2 词不同） | `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582`（109 次，5/6：仅前 2 词不同） |

四轮共有：`dump-6100000.bin`（1,193,688 B）SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc`（恢复的 dimmed 快照，≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`）；`dump-63aefa4.bin`（46,616 B）SHA `4a595d9324f5b3b66f07a82867f6b53ff3109c31bfda0b32c310215be8e58505`；四轮 `first_frame` 均 0.164238084 guest s、`shooting_screen` 均 1.442 guest s。

算术核验（VERIFIED）：`hist_sum = 已采样像素 × weight_q8(1062,233)=56`，四轮 `9,644,488/56=172,223`、`7,823,144/56=139,699`、`13,224,232/56=236,147`、`3,373,944/56=60,249`，均精确等于 `cut_row×1062 + cut_x + 1`；全网格 `1062×281=298,422 px × 56 = 16,711,632`。B/C/D 的 `RESULT.md` 与 `docs/301` 的 `diag_cut_run_e.py` 已证到该 cut 为止 histogram 与 host_parity 增量逐字一致（L1=0），edges 前 466 B 一致。

## 3. 触发条件：采样、直方图与画布恢复（VERIFIED 静态）

1. **每次调用从零重启采样**：`wave_core_v5/src/lib.rs:345-429` `sample_wave_grid(rgba,w,sy0,sy1,ow,parade,matrix,v2,scratch)` 在 `:370-381` 清零 `hist/rhist/bhist` 与 `edges`；`:395-429` 按 y∈[sy0,y_limit)、x∈[0,w) 顺序累加 `column_weight_q8=56`，`v2` 分支用 `accum_interp_q8` 并写 `edges`。故 scratch 中非全量的 `hist_sum` 只可能是**一次尚未结束的 `sample_wave_grid` 调用**的现场，绝不是多帧累计进度；一旦该调用完成，值必为 `16,711,632`、edges 全量 SHA 必为 `a89eeceb35dfdb9592352ea747079b97be7b62632f17b74c406ae3af013b8bfc`、scratch 全量 SHA 必为 `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`。
2. **恢复快照不是「完成」信号**：`lib.rs:918-991` `wave_render_rgba` 比较 scratch header `[0x57415635,w,h,config]`；匹配时 `:977` 先 `panel_snapshot(...,true)` 把保存的面板快照复制回画布，再调 `render_wave_core_impl(...,sy0=0,sy1=h,...,true)`；`:840` 在其中调用 `sample_wave_grid`，`:847-892` 才画琥珀边框/点云波形，`:893` 画标签，仅 rc==0 后 `:981-990` 写 header。故「画布恢复快照」是**每次进入渲染的头一步**，与网格是否完成无关；真正把最终帧写入画布要求该次 `sample_wave_grid` 走完全部 298,422 px 且后续合成完成。
3. **frame 桥尾部不恢复画布**：`docs/255` §3/§4 与 `frame_bridge_tail/frame_bridge_18a2fd4.md` 证 `0x9001000 +0x100` `blr 0x60017a8`（v5 `wave_render_rgba`），`rc==0` 后仅 `dc cvac` 刷画布并 `blr 0x18a2fd4` 提交，提交函数不写画布；combo 桥 `0x9000000 +0x164` 同样 `blr 0x60017a8` 后写 `0x1b00100` rc 字与刷缓存。发送/提交路径本身不会把画布改回快照。
4. **guest 时间与宿主吞吐解耦**：`emu-src/crates/emulator-cpu/src/timeline.rs:1-10` guest 时间由指令派生，无宿主时钟；`emulator-boot/src/xp5/run_report.rs:139` `wall_seconds_per_guest_second = wall_seconds/guest_seconds`，`body.json:46` `ticks_per_second=1e9`。`docs/272` 已证无重复计时，B/C/D/E 的 71.06/101.04/268.59/79.59 是真实每 guest 秒宿主耗时差异。由四轮状态行 JSON 实测，guest ns / 总指令 ≈ 1.23–1.36（末段 0.92–1.52），CPU0 ≈ 1.4–2.0 ns/指令；即同一 guest 秒在不同宿主争用下对应的 core 采样指令量与墙钟完全不成固定比例。
5. **末态 PC 定位**：v5 `wave_core.elf` 相对 `0x6000000` 的偏移：`sample_wave_grid` `0x334–0x79c`、`render_wave_core_impl` `0x9a4–0x16cc`、`wave_render_rgba` `0x17a8`。B/D/E 末态及 D 的停顿期 CPU0 PC `0x60005ac–0x6000784` 均落在 `sample_wave_grid` 热循环；四轮状态行中 CPU0 PC 落在该函数的比例 B 8/21、C 16/47、D 14/34、E 21/65，证实样本截断发生在采样循环而非提交后。

## 4. 为何 run E 8.0 guest s 仅 20.19%、run D 2.601 guest s 却 79.13%

**结论（VERIFIED 机制 + INFERENCE 触发对齐）**：`guest_seconds` 与网格推进**不存在单调关系**，因为二者由不同时钟与不同粒度决定：

- `stop_reason` 由两个独立截止判定：`--seconds` 的 guest 时间截止（B、E）与 `--wall-seconds` 的宿主墙钟截止（C、D）；两者都可能在任意一次 `sample_wave_grid` 的中途生效，并在当次循环的 row/x 处冻结 scratch。
- scratch 直方图在每次 `wave_render_rgba` 调用开头清零并从头扫描，因此最终 dump 的 `cut` 只代表**终止瞬间那一次未完成采样Pass 的相位**，而不是整个 run 的累计进度。run E 宿主快（79.59 host s/guest s）跑满 8.0 guest s，但在最后一次采样 Pass 的 row 56/x=776（20.19%）被截止；run D 宿主慢（268.59 host s/guest s），仅 2.601 guest s 即撞墙钟，却恰好停在另一次 Pass 的 row 222/x=382（79.13%）。把 `guest_seconds` 当作「已采样像素数」会从 20.19% 与 79.13% 推出互相矛盾的速率，正是脱钩的表现。
- 四轮 cut 百分比 57.71% / 46.81% / 79.13% / 20.19% 与 guest 秒数 3.0 / 4.637 / 2.601 / 8.0 无相关性（ Spearman 无单调趋势），且与墙钟是否用尽无关（guest-time-limit 与 wall-clock-limit 各有高低）；这是「相位截断」而非「速率恒定累加」的预期形态。
- 同时必须指出一个**未解的强约束**：四轮 `dump-6100000.bin` 均为恢复快照 `125b102f…14bcc`，即终止前均未观察到「完整 Pass + 合成写回」的最终画布。但四轮 CPU0 指令总量为 1.06e9–4.25e9，远超单次 `sample_wave_grid` 的静态指令量级（v4 `docs/234` 89 instr/px × 298,422 ≈ 26.56M；v5 同量级）。因而「为什么 3–8 guest s 内没有任何一次 Pass 完成写回」不能仅靠相位截断解释，仍需运行期调用计数/画布写回时序证据；这是本次只读分析无法证伪/证实的核心未知量。

## 5. 完成全网格 `hist_sum=16,711,632` 的 guest 时间估算与未知量

- **可证的必要条件**：只需**一次完整、不被截止打断的 `sample_wave_grid` 调用**（298,422 px，`hist_sum=16,711,632`）+ 后续合成写回；不是把四轮 cut 累加，也不是 `8.0/0.2019 ≈ 39.6 guest s` 的线性外推（后者建立在错误的多帧累积假设上，明确否定）。
- **单次 Pass 的最小 guest 指令下界（静态 INFERENCE）**：v4 `docs/234` 热路径 89 指令/px × 298,422 ≈ 26.56M 指令，v5 `accum_interp_q8` 路径同量级或略高；按实测 guest ns/CPU0 指令 ≈ 1.4–2.0，单次 Pass 的 guest 时间约 **0.037–0.053 guest s**（加合成/标签与首帧快照准备约同量级，合计 ≈ 0.05–0.10 guest s 量级）。这是下界估算，非实测值。
- **受控重跑的 guest 预算含义**：8.0 guest s 已是单次 Pass 静态估算的 ~80–160 倍，继续单纯放大 `--seconds` 无法解释也无法保证通过；决定成败的是截止瞬间是否恰好落在采样 Pass 内，以及是否存在「Pass 重启/画布写回」的未证机制。故本轮**不建议仅凭该估算盲跑**。
- **具体未知量（UNTESTED，需运行期证据，不在本轮执行）**：
  1. 每 guest 秒 `wave_render_rgba`/`sample_wave_grid` 的实际调用次数与起止 guest 时间戳（无计数器日志）；
  2. v5 AArch64 二进制每像素精确指令数与单次完整 Pass 的实测 guest 时间；
  3. frame 桥触发周期、锁竞争与 `--seconds` 截止相对帧边界的对齐关系；
  4. 为何四轮 CPU0 指令远超单次 Pass 却均无一次最终帧写回（是否每次 Pass 被外部触发重启、或存在未覆盖的快照恢复路径）；
  5. 宿主争用下达成指定 guest 秒所需墙钟预算的可复现上界（`docs/272` 的 2 CPU 争用/VEH TCG 提交成因未证）；
  6. `dump-1b000240.bin` 在 B 为 6/6、C/D/E 为 5/6 是否与同一进度/触发机制同源。

## 6. 结论与唯一下一步

- 结论：run E 与 B/C/D 的 scratch cut 均是**终止瞬间单次未完成 `sample_wave_grid` 的相位快照**，不是累计进度；guest 秒数因指令派生时钟与宿主吞吐解耦而与 cut 百分比非单调；画布恢复快照是 `wave_render_rgba` 入口动作，完成全网格需一次完整 Pass + 合成写回。G3 仍 **FAIL**，`EMULATOR ONLY`，真机 X-H2S **NOT TESTED**。
- **唯一下一步**：仅在取得上述未知量 1–4 的运行期调用/写回时序证据（或明确证明它们是同一机制）后，再决定是否执行一次不改变任何输入字节与 G3.1 门禁的单次受控重跑；在此之前不得盲跑、不得宣称 G3 PASS、严禁外推真机或 SD 写路径。

| 结论 | 证据等级 | 适用范围 | 来源 |
|---|---|---|---|
| B/C/D/E cut 百分比与 guest 秒数非单调；`hist_sum/56` 精确对应 cut 像素 | VERIFIED-RUN + VERIFIED | EMULATOR ONLY / v7.30 | `triage_304.json`、各 `RESULT.md`、`host_parity` 增量对照 |
| 直方图逐调用清零；恢复快照在采样前；最终帧需完整 Pass 后合成写回 | VERIFIED（静态） | host 参考实现 / v7.30 | `wave_core_v5/src/lib.rs:345-429,608-633,840-893,918-991` |
| guest 时间指令派生、宿主吞吐与进度解耦 | VERIFIED（源码 + 状态行） | EMULATOR ONLY | `timeline.rs:1-10`、`run_report.rs:139`、`triage_304.json` |
| 单次 Pass ~0.037–0.053 guest s 下界；为什么无一次写回 | INFERENCE / UNTESTED | host 静态 | `docs/234`、本文件 §4–§5 |
| 真机 X-H2S 可用/可刷 | UNTESTED（禁止宣称） | 真机 | 工程纪律 |
