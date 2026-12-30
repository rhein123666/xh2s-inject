# 313：B/C/D/E 四轮 scratch cut 与画布恢复快照只读对照

- 范围声明：**ARTIFACT AUDIT ONLY / EMULATOR ONLY / 真机 NOT TESTED**。本文件仅只读复用既有 B/C/D/E 四轮产物（dump、stdout 状态行、scratch/canvas 快照、analysis.txt、records.txt）与 v5 源码/ELF 静态语义；未启动模拟器、未重跑、未修改输入/补丁/源码/旧文档/116/状态文件、未提交或推送 GitHub、未触真机/SD/DAT/刷写路径、未引入 `FUJIMOD_VERIFY_SETTLED` 参数变更。
- 结论口径：**维持 G3 FAIL、222 排他 / 1 有界未证达、G4 BLOCKED**；本文件不宣称 G3 PASS，不外推真机。
- 依据任务：docs/311 §6:72、docs/301 §6:78、docs/305 §4:98-119、docs/304 §6:66。

## 0. 来源路径别名（下文每个数值均以 `[别名:行/键]` 标注）

| 别名 | 完整路径 |
| --- | --- |
| `E` | `E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_scratch_cut_313/extract_313.txt`（只读重算明细，209 行；脚本同目录 `extract_313.py`） |
| `T` | `E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_grid_triage_304/triage_304.json` |
| `A` | `E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_runtime_timing_305/analysis.json` |
| `R` | `E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_runtime_timing_305/records.txt`（171 行状态行命中明细） |
| `S` | `E:/AIWorkspace/cache/tmp/wave_core_v5/src/lib.rs`（1300 行，v5 源码） |
| `F` | `E:/AIWorkspace/cache/tmp/wave_core_v5/wave_core.elf`（capstone 只读反汇编，guest VA 映射 `0x6000000` ← 段 2 `0x5e1a000`/文件 `0xa000`） |
| `V` | `E:/AIWorkspace/cache/tmp/wave_bridge/combo/run_g3_combo/analysis.txt`（v4 combo G3 对照） |
| `D301` | `E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/301_G3_RUN_E_ISOLATION_2026-12-30.md` |
| `D304` | `E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/304_G3_GRID_PROGRESS_TRIAGE_2026-12-30.md` |
| `D305` | `E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/305_G3_RUNTIME_TIMING_EVIDENCE_2026-12-30.md` |
| `D311` | `E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/311_VERIFY_COST_LOCAL_CROSSCHECK_2026-12-30.md` |
| `J304` | `E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_run_e_301/audit_result_run_e.json` |

四轮产物根目录：B `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_b`、C `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_c`、D `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_d`（三份键 `triage_304.json` 与 `analysis.json`）、E `E:/AIWorkspace/cache/tmp/wave_gui_v5/runs/run_20261230_105218_9484`（`E:2,18,38,54`）；原始 dump 键对应 `dump-6300000.bin`（scratch，59648 u32 + 尾区）、`dump-63aefa4.bin`（快照头+payload）、`dump-6100000.bin`（画布）、`dump-1b000240.bin`（combo 计数器）。

## 1. 四轮 scratch cut、hist_sum 与 dimmed 快照恢复触发时机

固定几何与格点常数：1062×281 画布 `[S:904-906]`、`0x400069` = layout 4 / Luma / Rec709 / v2 / envelope `[S:182-194,904]`、`ow=233`、`cells=233`、`need=3*233*256+233=179177 u32`、单格权重 `56=column_weight_q8(1062,233)` `[S:382]`、全网格 `1062*281=298422 px ×56=16711632` `[E:4,20,40,56; D304:16-38]`。快照区为 `32+ow*oh*4=46632 B`（头 16 B + payload 46616 B），位于 scratch 尾 `need*4=716708 B` 即 `0x63aefa4` `[S:573,908-913,959-960; D301:24]`。

| 指标 / 键 | B | C | D | E |
| --- | --- | --- | --- | --- |
| 停止原因 / guest 上限 | `guest-time-limit` 3.0 s `[E:3;T:B]` | `wall-clock-limit` 4.637 s `[E:19;T:C]` | `wall-clock-limit` 2.601 s `[E:39;T:D]` | `guest-time-limit` 8.0 s `[E:55;A:E]` |
| 墙钟 / host s per guest s | 213.1720068 / 71.0573356 `[E:3;T:B;D311:36]` | 468.5013613 / 101.0354456 `[E:19;T:C;D311:36]` | 698.6133843 / 268.5941501 `[E:39;T:D;D311:36]` | 636.7117031 / 79.5889629 `[E:55;A:E;D311:36]` |
| CPU0 末态指令 / 总指令 | 1,254,218,094 / 2,192,589,278（46.42M 每 combo 调用）`[E:9;A:B;D305:71-75]` | 2,239,280,619 / 3,614,756,837（42.23M 每调用）`[E:25;A:C;D305:71-75]` | 1,059,222,709 / 1,914,798,504（52.92M 每调用）`[E:45;A:D;D305:71-75]` | 4,246,748,640 / 6,494,616,075（38.95M 每调用）`[E:61;A:E;D305:71-75]` |
| `hist_sum`（独立重算一致） | 9,644,488 `[E:4;T:B;dump-6300000.bin:0..]` | 7,823,144 `[E:20;T:C]` | 13,224,232 `[E:40;T:D]` | 3,373,944 `[E:56;A:E]` |
| 完成度 `hist_sum/16,711,632` | 57.7112% `[E:4;D304:18]` | 46.8126% `[E:20;D304:20]` | 79.1319% `[E:40;D304:22]` | 20.1892% `[E:56;D304:24]` |
| `hist_nz` / cut px=`hist_sum/56` | 53,851 / 172,223 `[E:4-5]` | 53,195 / 139,699 `[E:20-21]` | 54,708 / 236,147 `[E:40-41]` | 47,931 / 60,249 `[E:56-57]` |
| cut 位置 `row/x`（`row*1062+x+1=px`） | 162 / 178 `[E:4-5;D304:18]` | 131 / 576 `[E:20-21;D304:20]` | 222 / 382 `[E:40-41;D304:22]` | 56 / 776 `[E:56-57;D304:24]` |
| `dump-1b000240.bin` enter_count / geom_zero_count / ctrl1 | 27 / 27 / 1 `[E:8;dump-1b000240.bin;D305:34-43]` | 53 / 53 / 1 `[E:24;dump-1b000240.bin;D305:34-43]` | 20 / 20 / 1 `[E:44;dump-1b000240.bin;D305:34-43]` | 109 / 109 / 1 `[E:60;dump-1b000240.bin;D305:34-43]` |
| CPU0 函数命中数 `sample_wave_grid` / `render_wave_core_impl` | 8 / 2 `[E:10;A:B]` | 16 / 1（另 `wave_render_rgba` 1、`combo_bridge` 1）`[E:26;A:C]` | 14 / 1 `[E:46;A:D]` | 21 / 2（另 `combo_bridge` 1）`[E:62;A:E]` |
| 末次 CPU0 命中 `sample_wave_grid` guest 秒 | 2.727 `[R:20;E:88;D305:53]` | 4.354 `[R:67;E:107;D305:54]` | 2.598 `[R:105;E:143;D305:55]` | 7.996 `[R:171;E:209;D305:56]` |
| `dump-6100000.bin` 画布 SHA256 | `125b102f…14bcc` `[E:7;D301:22;D304:18]` | `125b102f…14bcc` `[E:23;D304:20]` | `125b102f…14bcc` `[E:43;D304:22]` | `125b102f…14bcc` `[E:59;D301:22;D304:24]` |
| `dump-63aefa4.bin` 头 / payload SHA | `WAV5/1062/281/0x400069` / `4a595d93…8505` `[E:7;D301:24;dump-63aefa4.bin]` | 同左 `[E:23;D301:24]` | 同左 `[E:43;D301:24]` | 同左 `[E:59;D301:24]` |

**dimmed 快照恢复触发条件（源码与 ELF 双向 VERIFIED）**：

1. `snapshot_header_words = [0x57415635, w, h, config]` `[S:572-577]`，四轮 `dump-63aefa4.bin` 头四字均为 `0x57415635/0x426/0x119/0x400069`（即 1062/281/0x400069）`[D301:24; E:7,23,43,59]`；G3.2 四轮 PASS `[J304:4-55;D301:24]`。
2. `wave_render_rgba` 计算 `hdr` 并检查 scratch 尾 4 字：`matched=false` 时 `:982 panel_snapshot(...,false)` 先对画布 `dim_rect` 并把 dimmed 面板拷入快照，再 `:983 render_wave_core_impl(...,ink_only=true)`，**仅当 `rc==0` 才在 `:984-988` 写 4 字头** `[S:966,977-990]`；ELF 对应 `0x6001a00 bl #0x60009a4`、`0x6001a04 cbnz w0,#0x6001884`、`0x6001a08 stp w29,w26,[x28]`、`0x6001a0c stp w25,w24,[x28,#8]` `[F:0x6001a00-0x6001a0c; D305:88]`。
3. 后续每次 `matched=true` 入口在 `:977-979` **先执行 `panel_snapshot(rgba,...,snap,true)`**，按行 `copy_nonoverlapping(s, r, row_bytes)` 把 dimmed 快照覆盖回画布，然后才调用 `render_wave_core_impl(...,ink_only=true)`，且此分支不写头 `[S:612-633,977-980]`。所以 dimmed 恢复是**每次已初始化入口的前置动作**，与渲染是否完成无关 `[D304:42-46]`。

## 2. `sample_wave_grid` / `render_wave_core_impl` 与 guest 时间戳推进关系

- 静态调用链：`wave_render_rgba` `[S:918-991]` → `render_wave_core_impl(rgba,w,h,(0,h),cfg,scratch,ink_only)` `[S:705-895]` → `sample_wave_grid(rgba,w,sy0,sy1,ow,parade,matrix,v2,scratch)` `[S:345-429]`。`sample_wave_grid` 入口 `:370-381` **清零 hist/rhist/bhist/edges**，`:385-428` 逐行逐像素按权重 56 累加；`render_wave_core_impl` 在 `:840` 调用它，`:847-892` 合成边框与波形点云，`:893 draw_label`，`:894 return 0` 是 Luma 模式唯一的 `rc==0` 路径 `[S:717-719,735-838,840-894]`。故 `hist_sum` 是**最后一次 `sample_wave_grid` 的单次未完成累积量**，不是四轮跨入口累计进度 `[D304:42-46,59-61]`。
- guest 时间戳由 CPU0 指令推进派生（`guest ns / CPU0 指令` = 2.33/2.06/2.45/1.88 ns，B/C/D/E）`[D305:78-80]`，与墙钟吞吐（71.06/101.04/268.59/79.59 host s per guest s）`[E:3,19,39,55]` 解耦；`records.txt` 中大量 `pc=0x018017f0 wait=True` 等待段每条 `dInstr` 60–75M（例如 E `[R:151-156,167-168]`、`[E:190-195,205-206]`，D `[R:78-81,83,85,89,91,100]`、`[E:116-119,121,123,127,129,138]`），guest 秒在等待中大幅跳进而非渲染推进。
- 四轮核心函数 guest 命中区段（状态行命中，全明细见 `[R:1-171; E:77-209]`）：
  - B：`sample_wave_grid` 1.494→2.727 `[E:12,79,88]`、`render_wave_core_impl` 1.831 / 1.941 `[E:13,80-81]`；末次命中 `sample_wave_grid` 2.727 `[R:20]`。
  - C：`sample_wave_grid` 1.534→4.354（11 个唯一 guest 秒）`[E:28,90,107]`、`render_wave_core_impl` 1.710 `[E:29,91]`、`wave_render_rgba` 3.209 `[E:30,101]`、`combo_bridge` 4.622 `[E:31,108]`；末次命中 `sample_wave_grid` 4.354 `[R:67]`。
  - D：`sample_wave_grid` 1.568→2.598 `[E:48,82,143]`、`render_wave_core_impl` 2.536 `[E:49,142]`；末次命中 `sample_wave_grid` 2.598 `[R:105]`。
  - E：`sample_wave_grid` 1.520→7.996 `[E:64,152,209]`、`combo_bridge` 2.470 `[E:65,160]`、`render_wave_core_impl` 7.019 / 7.781 `[E:66,162,169,200,207]`；末次命中 `sample_wave_grid` 7.996 `[R:171]`。
- 四轮 `os_commit_18a2fd4` / `0x18b0ea4` / frame 桥 `0x9001000` 均 0 命中 `[D305:53-67; A:B,C,D,E]`，无独立最终帧提交信号。
- **非单调性**：cut 完成度 57.7112% / 46.8126% / 79.1319% / 20.1892% `[E:4,20,40,56]` 与 guest 秒 3.0 / 4.637 / 2.601 / 8.0 `[E:3,19,39,55]`、墙钟 213.17 / 468.50 / 698.61 / 636.71 s `[E:3,19,39,55]`、CPU0 指令 46.42 / 42.23 / 52.92 / 38.95M `[D305:71-75]` 均不同序；E 的 guest 最长而末次 Pass 最短（56 行 60,249 px），D 的 guest 最短而末次 Pass 最长（222 行 236,147 px）。原因是每次 `sample_wave_grid` 入口清零重计数，cut 只反映**最后那一次入口被截止时的行相位** `[S:370-381; D304:50-55]`。

## 3. 为何不同吞吐均收敛到「画布停在恢复快照」

1. **同一起始基线**：四轮首入口 `matched=false`，`panel_snapshot(...,false)` 从同一初始画布 dim 得到相同 dimmed 快照，payload SHA 均 `4a595d93…8505` `[S:981-982,612-633; E:7,23,43,59; D301:24]`。
2. **入口恢复覆盖前帧**：`enter_count` 27/53/20/109 `[E:8,24,44,60]`，在写头后的 26/52/19/108 次入口中每次 `matched=true` 都先恢复 dimmed 快照到画布 `[S:977-979]`；任何此前完成的 Pass 波形帧都不具备跨入口持久性。若末次入口在 `sample_wave_grid` 内被截止，则恢复后不会执行 `:847-893` 合成写墨，画布**逐字节等于恢复的 dimmed 快照**。
3. **四轮末次入口相位一致**：四轮末次 CPU0 状态行命中均为 `sample_wave_grid`（2.727 / 4.354 / 2.598 / 7.996 guest s）`[R:20,67,105,171]`，且末次 `hist_sum` 均未达 16,711,632（完成差 62,275 / 89,293 / 34,883 / 133,758 px）`[E:4,20,40,56]`，四轮最终画布 SHA 全为 `125b102f…14bcc`（与恢复 dimmed 快照一致，`≠` C pass1 golden `1758d7ab…dc694`，差 11,365/298,422 px）`[E:7,23,43,59; D301:22; D304:18-38]`。
4. **吞吐不是决定量**：guest-time-limit（B/E）与 wall-clock-limit（C/D）两种截止、27/53/20/109 次组合桥调用、46.42/42.23/52.92/38.95M CPU0 指令、71.06/101.04/268.59/79.59 host s per guest s 只改变截止落在哪一次入口的哪一行，**不改变终态机制**（dimmed 快照恢复 + 未完成 `sample_wave_grid`）`[D305:71-80,84-97; D304:42-61]`。v5 单次完整 Pass 静态下界 41–47M CPU0 指令（117 instr/px × 298,422 ≈ 34.9M + 合成 6–12M + 快照恢复 ~0.3M）`[D305:75-80]`；`os_commit/frame` 桥 0 命中 `[A:B,C,D,E]`，故不存在绕过入口恢复的独立提交路径。
5. 对照 v4 combo（enter_count 27 `[V:34-35]`，`dump-6100000.bin` SHA `0d8967b0…7153d`，与 dimmed 快照差 11,650/298,422 px，bbox `(723,182)-(955,231)`，magic `0xDEADBEEF rc=0` `[V:23,25,53-54,57]`）：v4 有完整波形帧落盘，v5 四轮只有 dimmed 快照基线，差异正源于 v5 新增的 `panel_snapshot(...,true)` 入口恢复机制 `[S:908-912,977-979]`。

## 4. 两个假说的证据偏向判定（VERIFIED / CONFLICT / UNTESTED）

### H1「从未完成一次 Pass」
- **判定：CONFLICT（VERIFIED 反证）**。四轮 `dump-63aefa4.bin` 均存在头 `WAV5/1062/281/0x400069` 且 G3.2 PASS `[D301:24; E:7,23,43,59; J304:4-55]`；该头唯一写入点是 `wave_render_rgba` 的 `matched=false && rc==0` 分支 `[S:981-988; F:0x6001a00-0x6001a0c; D305:88]`。配置 `0x400069 & 0x7 = 1 = WaveMode::Luma`，非 Off/Vector/Histogram，`render_wave_core_impl` 对 Luma 的 `rc==0` 唯一返回点在 `:894`，位于 `:840 sample_wave_grid` 完整 298,422 px、`:847-892` 合成与 `:893 draw_label` 之后 `[S:132-139,182-194,717-719,735-838,840-894]`。故**四轮至少各有一次完整 Pass + 合成写回（写头的那次入口，即首入口）**；「从未完成一次 Pass」与头证据直接冲突。

### H2「完成但被下次入口恢复快照覆盖」
- **判定：VERIFIED（机制与终态）/ UNTESTED（完成 Pass 的具体次数与最后一次完整帧写回时刻）**。
  - VERIFIED 部分：写头后仍有 26/52/19/108 次入口 `[E:8,24,44,60]`，每次入口 `matched=true` 时 `:977-979` 无条件 `panel_snapshot(...,true)` 恢复 dimmed 快照并覆盖前帧 `[S:977-979,612-633]`；四轮末次 CPU0 命中在 `sample_wave_grid` `[R:20,67,105,171]`、`hist_sum` 部分 `[E:4,20,40,56]`、画布全等于 dimmed 快照 `[E:7,23,43,59; D301:22]`。因此**任何已完成 Pass 的波形帧都无法保留到终态 dump**，且末次入口确实停在恢复快照上。
  - UNTESTED 部分：26/52/19/108 次后续入口中究竟有多少次跑完完整 Pass、其中最近一次完整帧写回发生在哪个入口、**紧邻末次入口之前是否存在一次完整帧被末次入口恢复覆盖**，均无法由终态 dump 反推（恢复动作抹掉前帧证据）；与 docs/305 §3:94「NOT VERIFIED 此前 26/52/19/108 次调用是否曾有一次完整 Pass+合成写回」一致。因此不能把「最后可见帧=dimmed」错读为「全程零完成」；证据偏向 H2 的机制解释，但 H2 的次数与精确覆盖时刻仍属 UNTESTED。

### 分级汇总

| 结论 | 分级 | 关键证据 |
| --- | --- | --- |
| 四轮 scratch `hist_sum`/cut 为末次 `sample_wave_grid` 的部分累积 | VERIFIED | `[E:4-5,20-21,40-41,56-57; S:370-385; D304:42-46]` |
| 终态画布等于 dimmed 恢复快照，末次入口停在 `sample_wave_grid` 内 | VERIFIED | `[E:7,23,43,59; R:20,67,105,171; S:977-979; D301:22]` |
| H1「从未完成一次 Pass」 | CONFLICT | `[D301:24; S:894,966,981-988; F:0x6001a00-0x6001a0c]` |
| H2「完成但被下次入口恢复快照覆盖」之机制 | VERIFIED | `[S:977-979,612-633; E:8,24,44,60,7,23,43,59]` |
| H2 之完成 Pass 次数 / 紧邻末次前是否刚完成一次 | UNTESTED | `[D305:94; R:20,67,105,171; E:7,23,43,59]` |
| 不同吞吐仍收敛同一终态（吞吐非决定量） | VERIFIED | `[E:3,19,39,55,8,24,44,60,4,20,40,56; D305:71-80]` |
| G3 判定（不得改口） | **FAIL** | G3.1 FAIL、G3.5 `dump-1b000240` FAIL、其余 8 项 PASS `[J304:4-55; D301:22-26; E:7,60]` |
| 222 排他 / 1 有界未证达、G4 | **维持 BLOCKED** | 222 处静态排他 `0x1fdd3/4`，仅 `0x1803ba0` UNTESTED；`0x1fdd3/4` 运行时写入 NOT VERIFIED `[docs/293:78; docs/294:10,105,116; docs/295:14,91; docs/300:52,59; docs/302:66; docs/303:46,52; docs/306:41,47]` |
| 真机 / SD / DAT / 刷写 | **NOT TESTED** | 任务范围 ARTIFACT AUDIT ONLY / EMULATOR ONLY |

## 5. 唯一下一步（本轮不执行）

按 docs/311 §6:72、docs/301 §6:78、docs/304 §6:66、docs/305 §4:98-119 维持同一条只读取证路径：在一次最小只读采集里以 `XT5_WATCH_ALL=1 --watch-pcs 0x60017a8,0x6000334,0x60009a4,0x6001a08,0x9000164,0x9000178` 观测 `wave_render_rgba` 入口、`sample_wave_grid`、`render_wave_core_impl` 与完成写头见证 `0x6001a08` 的逐次顺序，以判定后续 26/52/19/108 次入口中的完成 Pass 次数及末次恢复覆盖时机。**不引入 `FUJIMOD_VERIFY_SETTLED` 参数变更，不重跑本对照任务，不宣称 G3 PASS，不外推真机。**
