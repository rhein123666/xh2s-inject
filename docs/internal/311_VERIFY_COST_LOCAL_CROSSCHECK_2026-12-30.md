# 311 · PR #1942 `Settled::new` 每指令深比较机制与本轮 G3 host CPU 饱和的本地只读对照（2026-12-30）

> **作用域声明：DOC/INTEL ONLY / EMULATOR ONLY / X-H2S 真机 NOT TESTED。** 本轮纯只读既有产物（docs、运行脚本、stdout.log、status/PC 采样、本机源码快照与二进制字节串），**未启动模拟器、未生成大输出、未修改任何本机二进制/补丁/证据 CSV、未触真机/SD/固件原件、未追加 `116_EVIDENCE_LEDGER_2026-12-23.md` 或状态文件/旧文档、未提交或推送 GitHub**。模拟器结果不写成真机可用/可刷。

## §1 输入基线与核对范围

| 项 | 内容 |
|---|---|
| 触发来源 | `E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/307_FUJIFILM_TRACKING_2026-12-30.md` §1 N5（48–55 行）与 §5（124–126 行）：openfugaku-tools PR #1942（draft）缺陷 2 称 debug 下 `Settled::new` 默认 `verify=1`，每跳过指令对 `g.gic.save()` 做 `serde_json::to_value` 深比较（512 routes + 640 Lines×8 fields + 4 interfaces ≈ 10k `Value`/`String` 分配/指令），导致 `now=2000000` 时 98.6% CPU 卡死；修复 cherry-pick `c4e943c35` 将 debug 默认 `1→1024`、release 仍为 0，保留 `FUJIMOD_VERIFY_SETTLED` 覆盖；deani77 仅源码审阅无测试 |
| 既有 G3 运行目录 | `E:/AIWorkspace/cache/tmp/fujimod_runs/` **不存在**（只读核对 NOT_FOUND）；实际证据在 `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_{b,c,d}/`、`E:/AIWorkspace/cache/tmp/wave_gui_v5/runs/run_20261230_105218_9484/`（run E）、`E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_runtime_timing_305/`、`audit_grid_triage_304/`、`audit_run_e_301/` |
| 已读文档 | `docs/307`（126 行）、`docs/264`（67 行）、`docs/272`（86 行）、`docs/283`（112 行，LUT 静态回溯，与本题无直接关系）、`docs/301`（82 行）、`docs/303`（52 行，FFBOOT 回溯，与本题无直接关系）、`docs/304`（81 行）、`docs/262` CPU 采样表、`docs/147:97`、`docs/116:145`、`docs/284:23` |
| 已读脚本/数据 | `run_g3_v5core.sh`、`run_g3_v5core_c.sh`、`run_g3_v5core_d.sh`、`launch_v5_gui.sh`、run E `meta.json`、run D/E `stdout.log` 关键行、`audit_runtime_timing_305/records.txt`（171 行）与 `analysis.json` |
| 源码与二进制 | 源码基线 `E:/AIWorkspace/2026-12-15-14-25-59/emu-src/`；二进制 `E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe` 183,819,550 B，mtime 2026-12-21 08:30，SHA256 `6ef3c18924dc6af6fd374df16c108358a4938e7d965136d6a3e1398128a48771`（`docs/147:97`、`docs/116:145` 记为 **release**；源码与二进制同源仅为 INFERENCE，`docs/272:11`） |
| 输出目录 | `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r32_verify_cost/`（已建空目录，无脚本/大输出） |

## §2 机制存在性 vs 本轮是否启用（核心对照）

### 2.1 本机源码基线确实存在 PR #1942 所述机制（VERIFIED / 静态）

- `E:/AIWorkspace/2026-12-15-14-25-59/emu-src/crates/emulator/src/board/mod.rs:396-454`：`struct Settled { ... verify: u32, skipped: u32, skips: u64, full: u64 }`；`fn new()` 中 `verify: std::env::var("FUJIMOD_VERIFY_SETTLED").ok().and_then(|period| period.parse().ok()).unwrap_or(u32::from(cfg!(debug_assertions)))`；注释 `/// Recompute every verifyth skipped call and refuse any difference; zero never verifies. Debug builds verify every skip.`；`fn verifies(&mut self)` 以 `self.skipped.wrapping_add(1).is_multiple_of(self.verify)` 触发。
- 同文件 `:4667-4696` `fn verify_settled(&mut self, cpus: &[Rc<dyn Cpu>], pins: bool) -> Result<(), String>` 的 `observe` 闭包含 `s.interrupts.as_ref().map(|g| g.gic.save())`、pins/waiting/events/processor_deadlines/mprofile state/timeline.save()，做 `before != observe(self)` 深比较，错误串 `"settled interrupt bookkeeping changed state"`；调用点 `:5810-5818`、`:5900-5902`、`:6151-6155`、`:6214-6216`。
- `E:/AIWorkspace/2026-12-15-14-25-59/emu-src/crates/emulator-ip-arm/src/gicv3.rs:903-904`：`pub fn save(&self) -> Value { serde_json::to_value(&self.state).unwrap() }`；`Gic::new(affinities, 512, ...)` 见 `:1095`。即「`Settled` 周期校验 + `g.gic.save()` → `serde_json::to_value` 深比较」与 PR #1942 描述同构；但 `~10k 分配/指令` 与 `98.6% CPU` 仅为外部 PR 文本（本机未实测分配，UNTESTED）。

### 2.2 本轮 G3 未启用该路径（VERIFIED / 命令+日志+二进制属性）

| 核对项 | 结果 |
|---|---|
| `FUJIMOD_VERIFY_SETTLED` 在既有命令 | `run_g3_v5core.sh:25-26`、`run_g3_v5core_c.sh:25-26`、`run_g3_v5core_d.sh:25-26`、`launch_v5_gui.sh:13-14` 仅 `export FUJIMOD_SMAPH_CPU=1`、`FUJIMOD_DMP_CPU=1`；**0 处**设置 `FUJIMOD_VERIFY_SETTLED` 或 `FUJIMOD_EXECUTION_COUNTERS`；run E `meta.json` 无相关 env 覆盖。`docs/` 全目录 287 个 `.md` 中，除 `docs/307_FUJIFILM_TRACKING_2026-12-30.md:52,126` 转述 PR 外 **0 命中** |
| 二进制构建属性 | 183,819,550 B exe 为 release（`docs/147:97`、`docs/116:145`；较 1,465,505,791 B debug 快 ≈96–103×），故源码语义下 `u32::from(cfg!(debug_assertions)) = 0`；只读字节串扫描命中 `FUJIMOD_VERIFY_SETTLED` ×1、`settled interrupt bookkeeping changed state` ×1、`FUJIMOD_EXECUTION_COUNTERS` ×4，证实代码路径编入，但环境未开启 |
| 运行期痕迹 | `run_g3_v5core_d/stdout.log`（9,759,884 B）与 run E `stdout.log`（9,872,694 B）均 **0 次** `"settled interrupt bookkeeping changed state"`、**0 次** `"FUJIMOD execution counters: observer entries settled="`；无 `phase-timing.jsonl`。两轮 `stdout.log` 均记录 `"cpu_backend": "unicorn"`（run D:141、run E:399），与 `docs/272` 一致 |

**推论**：release 默认 `verify=0` + 无 env 覆盖 ⇒ 每指令 `serde_json::to_value(g.gic.save())` 深比较在 G3 各轮中**未被触发**（VERIFIED 静态源码+命令+日志；二进制实际默认 `verify` 值依赖源码-二进制同源 INFERENCE，未做动态观测）。

## §3 既有 G3 吞吐 / CPU 曲线 / PC 采样与「每指令固定开销」模型对照

| 指标（来源 `docs/304 §2`、`docs/264 §3`、`docs/301 §1,3`） | run B（3/280） | run C（5/480） | run D（8/720） | run E 隔离（8/720） |
|---|---:|---:|---:|---:|
| `stop_reason` | `guest-time-limit` | `wall-clock-limit` | `wall-clock-limit` | `guest-time-limit` |
| `guest_seconds` / `wall_seconds` | 3.0 / 213.1720068 | 4.637 / 468.5013613 | 2.601 / 698.6133843 | 8.0 / 636.7117031 |
| `wall_seconds_per_guest_second` | 71.0573 | 101.03544561138668 | **268.5941500576701** | **79.5889628875** |
| 状态行数 / 末条总指令 | 21 / 2,192,589,278 | 47 / 3,614,756,837 | 34 / 1,914,798,504 | 65 / 6,494,616,075 |
| 采样 cut / 全网格 `16,711,632` | 57.71% | 46.81% | 79.13% | 20.19% |

- **同构判据 1（隔离响应）**：run D→E 使用相同 exe、相同 env、相同 `--seconds 8 --wall-seconds 720`、相同输入字节，仅隔离宿主负载，吞吐即由 268.5942 降至 79.5890 host s/guest s（**3.37× 加速**，甚至优于 run C 的 101.0354），完整跑满 8.0 guest s 且墙钟余 83.3 s（`docs/301 §1,3`）。若存在每指令 ~10k 分配/深比较的固定宿主开销，仅隔离外部争用不可能带来 3.37× 回落。
- **同构判据 2（guest 单位工作量）**：C→D 每 guest 秒总指令数 783,829,627.345→738,253,876.586（**0.9419×**），`pl022` 访问/guest s 0.8221×、`imaging-resize` 0.6422×（`docs/264 §3`）；退化发生在每 guest 秒宿主执行代价，而非 guest 指令数膨胀；D 停顿期 guest 2.233→2.299，每 10 s 仅推进 0.001–0.020 guest s，但状态指令增量仍 1.55M–21.6M、`loop_accelerated_instructions` 全程 0（`docs/272 §2`）。
- **同构判据 3（宿主 CPU/内存曲线）**：`docs/262` 三次采样 `LoadPercentage` 68%/39%/58%（主要来自 `DSH NEXT` 多进程、`dwm`、`DSAService`、`HipsDaemon`、Edge，非模拟器残留）；`docs/264 §5` 08:49:07 达 **90%**、08:51:59 为 11%（多处理器均值 16%）；C→D 启动前 `avail_phys_kb` 3,749,912→3,564,956（-184,956 KB）、`avail_pagefile_kb` 15,652,520→15,351,040。`docs/272 §3.1` 成因排序为宿主 CPU 争用/调度器抢占（#1，机制 VERIFIED/触发 INFERENCE）、内存压力 + Unicorn Windows VEH 4 MiB/fault 提交与 5×128 MiB TCG（#2，触发 UNTESTED）、TB 失效与页钩子/全存储监视（#3，触发 UNTESTED）；已排除 Dynarmic 专属 watched_pages 陷阱、日志 I/O、SD I/O 与 loop 堆积。
- **同构判据 4（PC/指令采样）**：`audit_runtime_timing_305/records.txt`（B/C/D/E 共 171 行状态行采样，每行含 `dInstr`、CPU0 PC、函数名、`wait`）显示末态 PC 主要落在 `sample_wave_grid`/`render_wave_core_impl`/`0x018017f0` 等待循环（B 8/21、C 16/47、D 14/34、E 21/65 行取 `sample_wave_grid`）；单条状态行常见 `dInstr` 30M–120M / 约 0.08–0.1 s 墙钟（≈10⁹ instr/s 宿主量级），不存在每指令 JSON 序列化/深比较导致的固定塌陷特征。
- **反证边界**：run E 吞吐恢复的同时 G3.1/G3.5 仍 FAIL（画布 `125b102f…14bcc` == 恢复 dimmed 快照 ≠ C pass1 golden `1758d7ab…dc694`；`dump-1b000240.bin` `34f650cb…` ≠ v4 combo G3 期望 `73142309…`），且网格进度与 guest 秒数非单调脱钩（D 2.601 s 到 79.13%，E 8.0 s 仅 20.19%，`docs/301 §3`、`docs/304 §3–4`）。即 CPU 饱和与 G3.1 失败是两件事，均与 verify 开销无关。

## §4 分级结论

| 结论 | 等级 | 依据 / 作用域 |
|---|---|---|
| 本机源码基线存在 `Settled::new` 周期校验 + `verify_settled` 中 `g.gic.save()` → `serde_json::to_value` 深比较，与 PR #1942 缺陷 2 机制同构 | **VERIFIED（静态）** | `emu-src/crates/emulator/src/board/mod.rs:396-454,4667-4696`、`crates/emulator-ip-arm/src/gicv3.rs:903-904` |
| 本轮 G3 各轮命令未设置 `FUJIMOD_VERIFY_SETTLED`，exe 为 release、日志 0 条 settled 报错/observer 计数，故每指令深比较路径未启用 | **VERIFIED（脚本+日志+二进制属性）** + **INFERENCE（源码-二进制同源）** | `run_g3_v5core*.sh`、`launch_v5_gui.sh`、run D/E `stdout.log`、`docs/147:97`、`docs/116:145`、`docs/272:11` |
| **本轮 G3 host CPU 饱和与 PR #1942 每指令深比较/采样放大机制「不同构」**；G3 吞吐退化指向宿主 CPU 争用（及未证实触发的内存/VEH 次级因素），而非每指令序列化/深比较 | **INFERENCE（对照排除，强）** | 隔离 run E 同配置 3.37× 恢复、C→D guest 指令密度 0.9419×、CPU 68/39/58% 与 90% 曲线、PC/状态行 dInstr 采样；EMULATOR ONLY |
| PR 文本所述 ~10k 分配/指令、`now=2000000` 时 98.6% CPU 卡死及 cherry-pick `c4e943c35` 修复有效性 | **UNTESTED（本机未复现）** | 仅 `docs/307 §1 N5` 外部 PR 文本；不得平移到 X-H2S 7.30 |
| 本机 release exe 运行期 `verify` 实际数值的**动态**观测 | **UNTESTED** | 仅静态语义与 env 缺失推导，未启动模拟器 |
| G3.1 网格进度与 guest 秒数脱钩机制、真机 X-H2S 可用/可刷 | **UNTESTED / 禁止外推** | `docs/301 §3,5`、`docs/304 §4`；真机 NOT TESTED |

**总判定：不同构（机制存在于本机源码但未在本轮 G3 启用）；就本轮证据而言，「证据不足」不适用于不同构结论，但动态 `verify` 实测仍属 UNTESTED。**

## §5 对后续单次受控重跑参数的建议（只提建议，不执行）

- **不值得**依据 PR #1942 调整后续单次受控重跑的 `FUJIMOD_VERIFY_SETTLED`：本机为 release（默认 `verify=0`）且既有命令未设该 env，调它预期对吞吐与 G3.1/G3.5 判定均无收益；设为 `0` 只是把默认行为显式化，设为 `1024`/`1` 反而可能引入无谓校验风险。仅当未来改用 debug 构建时才需显式 `FUJIMOD_VERIFY_SETTLED=1024`（或维持 release）。
- 重跑仍应保持宿主隔离门禁（CPU 连续 ≤40%、无 `fujimod-emulator.exe`、充足可用内存），并保持 `--seconds 8 --wall-seconds 720`、`FUJIMOD_SMAPH_CPU=1`、`FUJIMOD_DMP_CPU=1` 与全部输入字节不变，避免引入额外变量。
- 如要进一步减少吞吐噪声，优先关注 `docs/272 §3.1` 的宿主争用与内存/VEH 提交，而非 verify 路径；但受控重跑的核心待解问题仍是 `sample_wave_grid` 网格推进/画布恢复触发条件（`docs/301 §6`）。

## §6 审计与唯一下一步

- 本轮创建前已核对 `docs/311` 同名不存在；新建本文与空目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r32_verify_cost/`。未追加 116，未改状态文件/旧文档/二进制/补丁/证据 CSV，未提交或推送 GitHub，未启动模拟器或重负载；已主动取消一次过慢的递归 grep 后台探查（`bash-295eb8da8927479c`），无悬挂进程。
- **唯一下一步**：维持不跑；若后续批准单次受控重跑，按 `docs/301 §6` 只读对比 run E 与 B/C/D 的 scratch cut 与 `sample_wave_grid` 推进/画布恢复触发条件（解释 E 在 8.0 guest s、墙钟余 83.3 s 时仅 20.19% 而 D 在 2.601 guest s 到 79.13%），不引入 `FUJIMOD_VERIFY_SETTLED` 参数变更；在此之前不得盲跑、不得宣称 G3 PASS，严禁外推到真机或 SD 写路径。
