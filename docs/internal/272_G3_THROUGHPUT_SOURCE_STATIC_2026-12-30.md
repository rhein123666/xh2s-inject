# 272 — G3 run D 吞吐退化的静态源码成因定位与最小缓解候选（第 20 轮）

日期：2026-12-30。性质：**纯静态源码与既有日志分析**，未启动模拟器、未运行 G3/G2、未执行高 CPU 全镜像扫描、未修改任何 core/patch/bridge/camera/DUMP/门禁字节、未触碰真机/SD/原件、未提交或推送 GitHub、未改台账与 `docs/116`。本文不宣称 G3 PASS，不宣称真机可用。

## 0. 输入与证据边界

- `docs/264_G3_THROUGHPUT_DIAG_AND_RUN_E_2026-12-30.md`（run C/D 逐项对比、宿主 CPU/内存采样与 run E 前置条件）。
- `docs/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md` §G3 硬阻塞段（`--patch` 等价注入 ≠ 真实 patched ffboot SD 冷启动；G3/G2 ≠ G4；G3.1 门禁字节未弱化）。
- `docs/266_SHORT_MID_LONG_TERM_ROADMAP_2026-12-30.md` §6.1（run E 准出判据：≥8 guest s、非 `wall-clock-limit`、G3.1 画布 SHA `1758d7ab…c694`、`hist_sum=16711632`、G3.5 6/6、吞吐回落 ~101 host s/guest s；转向条件）。
- run D：`E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_d/timing.txt`（`T0=...`、`EXIT=0`、`elapsed_s=729`）、`RESULT.md`（`stop_reason=wall-clock-limit`、`guest_seconds=2.601`、`wall_seconds=698.6133843`、`268.5941500576701` host s/guest s），以及 `stdout.log`（9,759,884 B）、`run_g3_v5core_d.sh`（34 行）。
- 源码基线：`E:/AIWorkspace/2026-12-15-14-25-59/emu-src/`（下称 `emu-src`）。二进制为 `E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe`（183,819,550 B，mtime 2026-12-21 08:30），源码与二进制同源仅为 **INFERENCE**（未做哈希或符号对应验证）。
- 证据等级定义：**VERIFIED**＝源码或日志直接可见；**INFERENCE**＝由 VERIFIED 事实按机制推断；**UNTESTED**＝需运行时计数器/性能采样才能证实，本文未测。

## 1. 吞吐口径与计时实现核验（VERIFIED：无重复计时、无时钟源差异）

`emu-src/crates/emulator/src/board/run_report.rs`：

- `:9-10` 注释明确 `wall_seconds` 只累计调度器调用及其设备工作，不含调用者暂停时间。
- `:47-55` `Timing { tick_rate, elapsed, active: Option<(u64, Instant)>, before, instructions, first_frame, shooting_screen }`；`:82-87` `begin()` 在每次调度窗口起点取一次 `Instant::now()`；`:89-100` `elapsed(tick)` 用 `self.elapsed.wall + wall.elapsed()` 累加、guest 增量用 `tick.saturating_sub(start)`；`:103-114` `end()` 固化该窗口。
- `:128-151` `report()`：`guest_seconds = guest_ticks / tick_rate`，`wall_seconds = elapsed.wall.as_secs_f64()`，**`:139` `wall_seconds_per_guest_second = wall_seconds / guest_seconds`**（仅当 `guest_seconds > 0`）。
- `:154-181` `AccessCost` 每 1024 次访问才取一次 `Instant::now()` 采样，仅用于设备耗时估计，不参与 `wall_seconds`。

`emu-src/crates/emulator-boot/src/host.rs`：

- `:77-84` `Limits.wall: Option<Instant>` 是独立墙钟截止；`:146-150` `with_wall` 用 `Instant::now().checked_add(wall)`；`:157-168` `stop_reason` 按 GuestTime → Instructions → WallClock 判定；`:185-203` `drive` 在每个 `run_window` 前后检查。该 `Instant` 与 `Timing` 同为单调主机时钟，只是**截止判定**，不重复计入 `wall_seconds`。

`emu-src/crates/emulator/src/board/interactive.rs:260-325`：`interactive_window` 的 `Instant::now()`（`:267`）只累加 `interactive_host_duration_ns`（`:319-323`）供状态 observation 显示，不参与调度与吞吐。

**结论（VERIFIED）**：`101.0354 → 268.5942` 与后段 `118.070219 → 526.135837`（4.4561x）是真实的**每 guest 秒主机执行耗时增长**；不存在重复计时、墙钟与 guest 时钟混用或吞吐口径变化。墙钟上限（`--wall-seconds 720`）只解释为何 run D 在 2.601 guest s 被截断，不解释 2.66x 速率退化。

## 2. 退化形态与 guest 侧工作量核对（VERIFIED）

- 状态行：`emu-src/crates/emulator-boot/src/xp5/run.rs:251` `WALL_STATUS_EVERY = 10 s`；`:834-843` 每 10 s 主机墙钟输出 `FUJIMOD XP5 status:` 并调用 `phase.record("status", ...)` 与 `board.status_observation()`。run D 共 34 条（C 47 条）。D 的 status #21–28（guest 2.233→2.299 s）每 10 s 仅推进 0.001–0.020 guest s，而 #29–33 恢复 0.053–0.069；C 全程稳定 ~0.08–0.10 guest s/status。停顿期 CPU0 PC 集中在 `0x60005ac–0x6000784`（补丁代码区），CPU1–4 `0x18017f0` waiting。
- 同一停顿期每状态指令增量 1.55M–21.6M（约 1.2–1.7M instr/guest s，与 C 同量级），MMIO 回调增量亦随 guest 下降。C/D 累计指令 `[2239280619,287343683,88183812,368626111,631322612]` / `[1059222709,194113249,88183812,278512008,294766726]`；`loops_by_core` 中 `loop_spin_walks` C 432→815497、D 432→544067，`loop_spin_held_instructions` C 0→1620428、D 0→1610428，`loop_accelerated_instructions` 全程 0。
- `docs/264` 已证每 guest s 总指令 0.9419x、`pl022` 0.8221x、`imaging-resize` 0.6422x，即 **guest 侧工作量反降**。因此必须找 host 侧单位指令/单位时间成本上升的原因，而非 guest 代码路径变重。

## 3. 主执行循环与宿主热点逐项筛选

### 3.1 主要候选（可解释超线性/突发退化）

| # | 机制与源码位置 | 等级 | 与 C/D 证据的契合度 |
|---|---|---|---|
| 1 | **宿主 CPU 争用 / 调度器被抢占**：`emu-src/crates/emulator/src/board/interactive.rs:260-325,327-414` 每个 cohort 迭代要同步 `apply_memory`、`refresh_processors`（`board/mod.rs:4128-4170`）、`due`（`:4186-4232`）、`push_pins`（`:4527`），随后 `prepare_turn`/`interactive_segment` 调用 Unicorn 执行；`emu-src/crates/emulator-boot/src/host.rs:157-168` 每窗口检查墙钟。guest 时间完全由指令派生（`emu-src/crates/emulator-cpu/src/timeline.rs:1-10`），宿主被抢占时 guest 推进立即变慢，而每状态指令数随 guest 下降。 | 机制 **VERIFIED**；run D 具体触发 **INFERENCE**（`docs/264` 宿主 CPU 08:49:07 90%、08:51:59 11%，`docs/262` 68%/39%/58%，未稳定隔离） | 高度契合「突发、后段 4.4561x、guest 工作量反降、前段 D 略快」。墙钟状态行恰每 10 s 采样一次，10 s 内 CPU 被抢占可直接表现为 0.001–0.020 guest s/行。 |
| 2 | **内存压力 + Unicorn Windows VEH 按需提交 TCG 页**：`emu-src/crates/emulator/src/board/factory.rs:77` `TRANSLATION_CACHE_BYTES = 128 << 20`；`:241-257` 每核 128 MiB；`:984-986` 传给 core。XP5 5 核 ⇒ 5×128 MiB＝640 MiB TCG 预留。`emu-src/crates/emulator-cpu-unicorn/src/lib.rs:232-241` 明确注释「Unicorn's Windows VEH commits 4 MiB (COMMIT_COUNT * 4096) per fault and miscomputes the tail clamp when the reserved TCG buffer is smaller」，Windows 上 `uc_ctl(13,1,1,tcg_bytes)` 至少 4 MiB。`docs/264` 启动前 `avail_phys_kb` 3,749,912→3,564,956 KB（-184,956 KB），`avail_pagefile_kb` 15,652,520→15,351,040 KB（-301,480 KB）。 | 机制 **VERIFIED**；触发为主因 **UNTESTED**（无运行期 page-fault/工作集采样） | 宿主可用物理内存下降约 185 MB 与 640 MiB TCG + VEH 4 MiB/fault 按需提交量级匹配；工作集被修剪后，每次新 TB 编译/VEH 提交引发硬页错误，会显著抬高每 guest 秒 host 成本，且随已翻译代码增多呈超线性倾向。 |
| 3 | **TB 缓存失效 / 页钩子 / 全存储监视开销**：`emu-src/crates/emulator-cpu-unicorn/src/lib.rs:1551-1590` `invalidate_code` 走 `uc_ctl(9,2,1,start,end)` 或 `uc_ctl(10,0,1)` 全清并同步 `code_tracking`；`aprofile.rs:188,297-317` 在 `pending_interrupts.is_some()` 时启用 `uc_embedder_watch_all_stores(raw, true)` 且除 `FUJIMOD_A64_ALL_STORES` 外启用 `set_page_hooks(true)`（translation filter 监视每个已翻译页）；`aprofile/backend.rs:719-737,769` 安装/移除 hook 可触发全 TB 清空。 | 机制 **VERIFIED**；run D 失效频率 **UNTESTED** | 若宿主内存压力下 TB 缓存/页表被反复冲刷，会放大 #2 的页错误与重翻译成本；但 C/D 输入与 `--patch/--seconds/--wall-seconds` 预算、env 均同，静态源码看不到随 guest 时间单调增加的全 TB 失效触发器，故列次要/放大项。 |

### 3.2 已排除或仅次要的机制（VERIFIED）

- **计时/墙钟口径**：见 §1，排除重复计时与时钟源差异。
- **状态日志/phase 记录**：`xp5/run.rs:835-855` 每 10 s 一次状态行（D 34 行、C 47 行）；`stdout.log` 9,759,884 B 中 `FUJIMOD patch:` 启动行转储 4.8 MB 补丁前后 hex（C/D 相同），状态行仅 34×~3.2 KB≈110 KB。`xp5/phase.rs:43-52,103-105` 的 `phase.record` 仅在 `FUJIMOD_EXECUTION_COUNTERS` 设置时落盘，`run_g3_v5core_d.sh:24-29` 未设，故为 no-op。排除为 4.4561x 主因。
- **帧桥/画布写回/PNG**：`xp5/run.rs:798-824` 每窗口 `take_frames` + `frames.push(frame.clone())` + `outputs.frame(frame)`；`emulator-boot/src/output.rs:118-149` PNG 写盘循环查重；`emulator-boot/src/png_writer.rs:22` 无界 `mpsc::channel`、每 bank 一线程、每帧 4 次文件写。run D `display-ff990000` 仅 1 个文件、`display-ff9a0000` 仅 8 个（C 为 1/11），帧量极低，排除为主因；`frames` Vec 无界增长属次要线性内存占用风险。
- **SD 卡与大卡镜像 I/O**：`emulator-boot/src/media.rs:10-63` 启动期一次 `File::open` + 4 MiB `SCAN_CHUNK` 扫描稀疏扇区到内存 `Card`，运行中无 mmap/文件映射（全仓无 `memmap2`；`emulator-cpu/src/memory/native.rs:15,44` 仅匿名 `mmap`）。`emulator-devices/src/parts/sd_card.rs:17-23,175-247` 为 `BTreeMap<u32, Arc<[u8]>>`，`MAX_NONZERO_SECTORS = 1<<21`（`media.rs:11`，约 1 GiB 上限），单次 O(log N)，C/D 写入量未增，排除为主因。
- **loop/spin 与 timeline 事件堆积**：loop 加速计数全程 0；`emulator-cpu/src/timeline.rs:1-12,383` 使用 `BTreeSet` 且在 `board/mod.rs:4205-4210` 弹出已到期事件、`refresh_processors` 用 generation 取消旧 deadline，无随 guest 时间无界累积。
- **Dynarmic 专属 watched_pages 陷阱**：`emulator-cpu/src/code.rs:10-13,254-290,334-339` 的 `List`「published once and never removed」与 `watched_pages` 单调遍历主要由 `emulator-cpu-dynarmic/src/lib.rs:1607-1608,1890-1891` 调用；run D `stdout.log:141,143` 确认 `"cpu_backend": "unicorn"`、`"engine": "unicorn"`，故该路径不适用。
- **CPU-only 渲染开关**：`run_g3_v5core_d.sh:25-26` 设置 `FUJIMOD_SMAPH_CPU=1`、`FUJIMOD_DMP_CPU=1`，对应 `emulator-ip-dmp/src/smaph/mod.rs:1401-1411`、`emulator-ip-dmp/src/gles/mod.rs:112` 强制 CPU 绘制路径；C/D 相同，属基线成本而非退化增量。

## 4. 最可能成因排序与证据等级

1. **宿主 CPU 争用 / 调度器抢占**（**INFERENCE**，机制 VERIFIED，`docs/264` 与状态行时间形态强支持）——最能解释前段持平、后段突变 4.4561x 且 guest 工作量反降。
2. **宿主可用内存下降触发 Unicorn Windows VEH 4 MiB/fault 提交、5×128 MiB TCG 工作集分页**（机制 **VERIFIED** 于 `lib.rs:232-241` 与 `factory.rs:77,241-257`；run D 触发 **UNTESTED**）——最能解释「为何宿主争用会造成远超线性比例的速率退化」。
3. **TB 失效 + 页数钩子 / 全存储监视放大**（机制 **VERIFIED**，触发频率 **UNTESTED**）——作为 #1/#2 的放大器，无证据表明存在随 guest 时间单调增加的独立失效源。

**是否有源码可确证的具体热点**：**没有单一源码行可确证为 run D 的 2.66x 热点**。可确证的是计时口径无缺陷（`run_report.rs:139`）、存在 Windows 上 4 MiB/fault 的 TCG 提交路径（`lib.rs:232-241`）和每核 128 MiB 的 TCG 预留（`factory.rs:77,241-257`），以及每窗口同步宿主调度开销（`interactive.rs:260-414`）；具体是哪一项主导必须靠隔离窗口运行期计数器判定，本文未运行。

## 5. 三条不改变 guest 语义与门禁判据的最小缓解候选

三条均**不修改** core/patch/bridge/camera/DUMP 字节、不修改 `emu-src` 或 `fujimod-emulator.exe`、不降低 `docs/266` §6.1 的 G3 准出判据；仅在宿主侧调整执行环境。

1. **宿主 CPU 亲和与优先级隔离（首选）**
   - 做法：在满足 `docs/264` §5 前置（连续两次 `Win32_Processor.LoadPercentage ≤40%` 且 `fujimod-emulator.exe=0`）后，给 `fujimod-emulator.exe` 设置进程优先级 AboveNormal（不改亲和或只绑定到连续 ≥2 个空闲物理核心，保留窗口/PNG 写线程余量），并在隔离窗口内避免并行高 CPU 任务。
   - 可验证指标：run 期间宿主总 CPU 占用曲线、每 10 s 状态行 `now` 增量恢复 ~0.08–0.10 guest s、全程 `wall_seconds_per_guest_second` 回落 ~101、`first_frame`/`shooting_screen` 与后段比不再出现 4.4561x；`G3.1` 画布 SHA 与 G3.5 由既定判据独立核对。
   - 风险：亲和过窄可能挤压 Windows VEH/PNG 写线程导致反而变慢；AboveNormal 可能拖慢同机 UI 与采样脚本；仍受宿主内存与换页影响。

2. **宿主内存余量保障与工作集预热（针对 #2）**
   - 做法：启动前关闭非必要高占用进程，使 `avail_phys_kb` ≥ run C 基线 3,749,912 KB（并留 ≥640 MiB TCG 预留 + 卡镜像余量）；可选在外部启动器中短时预热/触碰模拟器工作集或提高最小工作集配额，避免首次触达大量 TCG 页时集中 VEH 4 MiB/fault 提交。不改镜像、卡内容或模拟器源码。
   - 可验证指标：启动前后 `avail_phys_kb` / `avail_pagefile_kb` 差值、运行期硬页错误率与提交字节增长、`mean_interactive_window_host_duration_ns`、每 10 s 状态行推进速率与 `wall_seconds_per_guest_second`。
   - 风险：预触摸/提高工作集会抬高常驻内存，若宿主物理内存不足反而加剧换页；外部调整工作集配额对 VEH 提交行为是否有效 **UNTESTED**。

3. **stdout/日志 I/O 降压（仅作诊断辅助，非主缓解）**
   - 做法：将 `stdout.log` 重定向到低负载磁盘，且不改动模拟器与判定输出文件；若下游确认不消费 `FUJIMOD patch:` 十六进制转储行，可在外部 wrapper 中过滤该启动行（4.8 MB）后再落盘。状态行频率（`WALL_STATUS_EVERY = 10 s`）本身保持默认，不改 guest 语义。
   - 可验证指标：stdout 写入速率与磁盘队列长度、每 10 s 状态行的写入耗时（与 `now` 增量相关性）、`wall_seconds` 与 `elapsed_s` 差值。
   - 风险：过滤启动行可能破坏依赖 `FUJIMOD patch:` 的审计/校验脚本；该路径已被 §3.2 排除为主因，预期收益小，不应替代 #1/#2。

## 6. 唯一建议的下一步（不在本轮执行）

在隔离窗口满足 `CPU ≤40%` 且 `fujimod-emulator.exe=0` 后，按 `docs/264` §5 / `docs/268` §run E 前置仅以 `OUT` 为差异派生隔离 run E（预算 `timeout 780`、`--seconds 8 --wall-seconds 720`，所有输入与 G3.1 门禁字节不变），并同步采集宿主 CPU/可用物理内存/硬页错误率；若吞吐仍 ≈268.59 host s/guest s，立即停止盲跑，按 §3.1 #2/#3 的运行期计数器进一步定位，不得宣称 G3 PASS 或真机可用。
