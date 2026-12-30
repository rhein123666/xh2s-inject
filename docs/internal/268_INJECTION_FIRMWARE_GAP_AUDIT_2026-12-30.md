# 268 · 「SD 卡注入固件」差距审计：前任产物、继承后卡点与可用准出门禁（2026-12-30）

> 文档性质：**只读差距审计 / 综述**，不追加 `docs/116_EVIDENCE_LEDGER_2026-12-23.md`，不改 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、116，不提交/推送 GitHub，不运行模拟器，不触真机、真实 SD 卡、固件/DAT 原件或刷写路径。
> 证据等级口径（沿用 `AGENTS.md:15-21`、`STATUS.md:4`、`docs/100` §0）：`官方原文` > `VERIFIED-RUN`（本机实测输出）> `VERIFIED`（亲读静态字节/反汇编）> `CODE` > `INFERRED` > `未测` > `已证伪` > `CITED`。
> 作用域：**`EMULATOR ONLY` / `STATIC ONLY` / `HOST OVERLAY`；真机 X-H2S 全程 `NOT TESTED`**。本文件不构成可刷机包、不构成真机可用或安全可上机结论。
> 来源：用户 m05299 问「之前在用这个 agent 客户端之前，另一个 agent 说已经可以产出 SD 卡注入的固件了，你重新接手并且继承记录后，还有什么卡住的地方，达到可用的注入固件还差什么」。审计以继承记录为准，按 `AGENTS.md` → `PROJECT_STATE.md` → `CONTINUOUS_TASKS.md` → `docs/100` → `docs/116` 尾部 → `docs/120` → `docs/122` → `docs/115` → 仓库 `STATUS.md` / `docs/02-progress.md` → `docs/250`–`267` 核对。

---

## 0. 一句话结论

**现在不能称为「可用/可刷的 SD 卡注入固件」**。以继承记录可核对的产物边界，当前只能称为「**离线研究用 combo 实验卡 + 模拟器 G1/G2 部分验证、G3 FAIL、AF 未证、真机未测**」。前任所谓「可以产出 SD 卡注入固件」对应的是**能打包出静态自洽的 SD 卡镜像（G1/G2）并做过模拟器 `--patch` 等价字节注入（G3 单次 EXIT=0）**，而继承后逐项核出的硬阻塞仍在 G3 收敛、SD 启动链路、AF 语义与 G4 真机四处。

---

## 1. 前任「可产出 SD 卡注入固件」对应的真实产物与门禁边界滑动

### 1.1 可核对的真实产物清单

| 阶段 / 文档 | 卡目录与 `ffboot.bin` | 桥 / 核心 / 补丁 | 当时声称的门禁结果 | 真实边界 |
|---|---|---|---|---|
| v5.1 plain（12-25，`docs/214`/`217`/`219`） | `E:/AIWorkspace/cache/tmp/wave_bridge/card_out_v51/`（文档沿革称 v5.1 plain）；`ffboot.bin` SHA `155d6d3d…c0ed8` | 308 B 桥；最小回退基线 | `docs/214:10` 称「**唯一可交付版本**」；`docs/217:19,44`、`docs/219:32` 称「可交付」；G2 `33/0/0` | 当时即 `EMULATOR ONLY` / 真机未测；`docs/243` 已将其降为历史沿革「非真机可用」 |
| observe（12-28，`docs/239`） | `card_out_v51_observe/ffboot.bin` **150,999,492 B**，SHA `e2613440…8fec`（`docs/115` §6） | 396 B 恒渲染 + 几何读回桥，`4086fbfc…0d3b` | G2 `34/0`；有 G3 记录 | 几何读回与观察；`STATUS.md:64-66` 记为「默认口称改为 observe，非真机可用」 |
| **combo（12-28/29，`docs/241`/`242`）** | **`E:/AIWorkspace/cache/tmp/wave_bridge/combo/card_out_v51_combo/`**；`ffboot.bin` **150,999,492 B**，SHA **`ec5d7436009cfc6f6a3add49aaec1e2b673d76e1e8e176be52858efa8509b3d5`**；相对 stock `98,672,640 B` 多 **+52,322,352 B** | combo 桥 **468 B** @`0x9000000` SHA **`a5cd33f09a8cb4fc78f7ccfdfbfb561fef4f8ebddd11231195c37e3e61c70aab`**（rustc 独立复现逐字节一致）；core **7,114 B** @`0x6000000` SHA `3193df46…`；frame 桥 **452 B** @`0x9001000` SHA `020f3121…`；G3 补丁 `combo/patch_v51_combo_g3.toml` SHA **`236422296982f3afd2b966e2c7d323c44e0fba6d06495728df9169f34e1caf91`**；卡差异仅 `0x179ef78`/`0x179f0e8` 两处 4 B hook + core/VG/frame 三段 payload，`0x1705344` 保留 stock `0x79401660` | **G2 静态 6 PASS/0 FAIL/2 NOT_RUN；卡级 4/0/0；verify_card 34/0/0**；G3 单次 `EXIT=0`、276 s、`guest-time-limit`、magic `0xDEADBEEF`、rc=0、enter=27、geom_zero=27、ctrl0(`0x1B000260`)=0、ctrl1(`0x1B000264`)=1、both_zero(`0x1B000268`)=0；画布相对 seed 差 11,650/298,422 px、bbox `(723,182)–(955,231)`；G4 未测 | `STATUS.md:21,57,66`、`docs/02-progress.md:49-52`、`docs/243` 均明确它是「**host 打包卡 + 模拟器运行时注入的运行证据，不是真机可用卡**」；qwen 伪造 gate 报告已移入 `_polluted_qwen_2026-12-28/` |
| wave_core v5（12-29，`docs/250`–`253`、`256`、`258`） | 未生成新卡镜像；最新补丁 `E:/AIWorkspace/cache/tmp/wave_core_v5/patch_v51_combo_v5core_g3.toml` **4,807,786 B** SHA **`69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`**；v5 core **7,086 B** SHA **`1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`**；桥 `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f` | 双桥同步：combo 桥 `0x9000000+0x15D` 与 frame 桥 `0x9001000+0x101` 均 `0xE1→0xF5`（`10e182d2`→`10f582d2`，入口 `0x17A8`）；frame 桥 SHA `4944ecb2…`；`verify_v5_static.py` V5.1..V5.10 全 PASS；快照头 `0x63AEEFA4` | **G1 PASS（V5.1..V5.10）、G2 补丁静态自洽；G3 `run_g3_v5core_b/c/d` 全部 FAIL；G4 零进度** | `docs/253` §6、`STATUS.md:18,57`；不得标 G3 PASS |
| 已作废污染卡（禁参考） | `card_out_r2` | 含非载荷 AF 基线污染 `0x1705344=0x52817700` | `docs/211` 曾误称「可交付、7 项全 PASS」 | 已标 **SUPERSEDED**，禁止上机；`docs/243`、`STATUS.md:68` |

### 1.2 前任把哪些环节算作「已通过」——以及表述边界滑动

1. **G1 静态 / G2 打包的 PASS 被滑读为「可产出固件」**：`docs/120:77` 早已写死「**G3 通过前不得标『可刷卡』**」；`docs/125:19`、`docs/129:57`、`docs/131`/`134`/`135`/`138` 反复纠正「真机可用/可刷卡」越界；`docs/02-progress.md:67` 明确「G1/G2 的 PASS 只证明『卡镜像逐字节自洽』，不能外推为『卡能上机工作』」。但沿革中 `docs/214:10`、`217:19,44`、`219:32` 出现「唯一可交付版本/可交付」，是**称号口径滑动**，不是门禁升级。
2. **`--patch` 等价注入 ≠ 真实 patched ffboot SD 冷启动**：`STATUS.md:30` 与 `docs/266` §0 明确 G3 命令为 `fujimod-emulator.exe boot --camera … --patch combo/patch_v51_combo_g3.toml …`，是**运行时 `--patch` 注入等价字节**，**不是**从模拟器或相机加载 patched `ffboot.bin`；且 `--patch` 带一块**卡内不存在的 1,193,688 B 合成画布 seed**。因此 combo G3 的 `EXIT=0`、`0xDEADBEEF`、11,650 px 差异**不证明 SD 卡上的 ffboot 被 boot ROM/loader 接受**。
3. **v4 combo 单次 G3 ≠ v5 固定底图 G3**：前任 combo 的 G3 是 v4 core（7114 B，累积非幂等压暗，`docs/250` 归因 15 vs 26 pass 差 47 px）；接手后改为 v5 固定底图 core（7086 B，双桥同步），`run_g3_v5core_b/c/d` 均 **FAIL**，从未存在「v5 G3 PASS」的实测。
4. **G2/G3 也不等于 G4**：`docs/120` §3 明定 `v1.0.0`「宣称可用」**必须真机 G4**；`docs/266` §1 明定「G4 前不得宣称可用或可刷」。`STATUS.md:31`、`docs/02-progress.md:48` 持续记「G4 真机：未开始（BLOCKED，无真机）；没有任何真机验证的可用交付」。
5. **「已通过」在历史台账中的实际含义**：仅 = 静态字节/哈希/区间自洽（G1、G2）+ 模拟器 `--patch` 等价字节注入下 hook/桥/核跑通与部分 dump 读回；**从未包含** SD 启动接受、MMU/页权限、真机 OSD 可见性、AF 效果或回滚恢复。

---

## 2. 接手继承后逐项核出的「卡住的地方」

### 2.1 G3：v5 固定底图未闭合（硬阻塞）

| 轮次 / 来源 | 预算与终止 | 实测数值 | G3 分项 |
|---|---|---|---|
| run B（`docs/253` §4） | 3 s guest / 280 s wall，`guest-time-limit`，EXIT 0、228 s，T0=`1798534641`/T1=`1798534869`；~71 host s/guest s；末态 CPU0 PC `0x6000698` | 末次 core 57.67% 处截断，row 162（0-based）/ x=178、`hist_sum=9644488` | G3.1 FAIL（画布 `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` = 恢复的压暗快照；无琥珀边框/绿波形墨迹/F-Log2C 标签；rc word `0x6800000+4`=0），G3.2–G3.5 PASS |
| run C（`docs/256` §2） | 5 s / 480 s，`timeout 540`，**`wall-clock-limit`**，`guest_seconds=4.637`、`wall_seconds=468.5013613`、101.0354 host s/guest s，EXIT 0、`elapsed_s=484` | row 131 / x=576，`hist_sum=7823144`（host 全量 `16711632`，46.81%）；edges 前 466 B SHA `53e2118b…6bc278`；`dump-1b000240.bin` SHA `582b21f5…126cd3`（开头 `35000000...`） | G3.1 FAIL（同 `125b102f…14bcc`，首差字节 `776028`）、G3.2/3/4 PASS、G3.5 5/6 PASS；**订正 `docs/255` §4/§5/§6「5 s/480 s 是正确最小修复」** |
| run D（`docs/258` §2、`116` L467–471） | 8 s / 720 s，`timeout 780`，**`wall-clock-limit`**，`guest_seconds=2.601`（`now=2601000000` ns）、`wall_seconds=698.6133843`、**268.5941500576701 host s/guest s**（较 C 退化 **2.66x**），T0=`1798536600`/T1=`1798537329`、EXIT 0、`elapsed_s=729`；CPU0 PC `0x60006b0` | row 222 / x=382、`hist_sum=13224232`（79.13%，vs 全网格 `16711632`）；edges 前 466 B SHA `355c4433…2b14`；`dump-1b000240.bin` SHA `a4a833d2…12b4`（开头 `14000000...`）；`diag_g31` `dimmed best_l1 21448 at_row 222 diff_words 721` | G3.1 FAIL（同 `125b102f…14bcc` ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`）、G3.2/3/4 PASS、G3.5 5/6 PASS；rc `0x1b00104=0`/`0x1b00124=0`；**G3 整体 FAIL** |
| 退化定位（`docs/264` §2–§4） | 输入 SHA、commit_gate（`ok=true`、`min_commit_kb=10000000`、`emulator_procs=0`）、DUMP 列表全同；7/9 dump SHA 一致；仅 `OUT`/`timeout`/预算 3 处替换 | `first_frame` C 7.7429897 s vs D 7.3621249 s、`shooting_screen` C 91.2670102 s vs D 88.8219494 s（前段 D 略快）；**后段 118.070219 → 526.135837 host s/guest s（4.4561x）**；每 guest s 总指令 0.9419x、`pl022` 0.8221x、`imaging-resize` 0.6422x；D 自 guest ~2.23 s 起推进由 ~0.08 s/行骤降至 0.001–0.02 s/行 | 退化发生在**每 guest 秒宿主执行代价**，非 guest 代码进入更重计算；墙钟截断解释「为何未收尾」，不解释 2.66x 速率比。宿主 CPU 争用为 **`INFERRED`**：`docs/262` 08:31/08:33:57/08:36:02 实测 68%/39%/58%（`DSH NEXT`/dwm/Intel/msedge/火绒，非模拟器残留），`docs/264` 08:49:07 90%、08:51:59 11%，未稳定隔离 |
| run E（`docs/262` §2、`docs/264` §5） | **未启动** | 条件「连续两次 CPU ≤40% 且 `fujimod-emulator.exe=0`」未满足；未复制 `run_g3_v5core_e.sh`、无新 dump | 仍以 run D 为最新基线，G3 FAIL |

- **证据等级**：`VERIFIED-RUN`（模拟器，`EMULATOR ONLY`）+ `VERIFIED`（静态 SHA / host 增量对照）；吞吐退化归因 `INFERRED`；run E 与 G3 PASS `UNTESTED`。
- **阻塞程度**：**硬阻塞**（G4 前的必过门禁；v5 core 尚未在模拟器完成一次完整 ≥8 guest s 渲染）。

### 2.2 AF 状态字 `0x4940588` 写者与业务归属未证（硬阻塞：仅限 AF 功能；对波形主线为条件阻塞）

- **静态已证（`VERIFIED` / `STATIC ONLY` / v7.30）**：
  - APP 切片 `stream-00840274_app.bin` **14,843,904 B**，base `0x2CCA000`，SHA `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`；OS 切片 `stream-00300274_os.bin` **12,015,376 B**，base `0x1421000`，SHA `a32a90b7…0c16`。
  - Fix1 门控切片 `0x3448350..0x344837c`（`0x2C` B）SHA `283b24402197c6ea27c4070b200329c5705d92135cfdb8f635511d9a9ab5d7aa`：`0x3448354 add x1,x0,#0x14,lsl#12` + `0x3448358 ldr w1,[x1,#0x29a0]` = **`u32[P+0x169a0]`**（`ctx=0x4b13620`、`P=[ctx+0x3468]`；即全局字 **`0x4940588`**），`0x344835c cmp w1,#2`，`0x3448360 b.eq 0x344837c`；fall-through `0x3448364..0x3448370` 仅 `[ctx+0x3408]` 自增。
  - **同字多值消费**：caller2 `0x3327828 ldr w0,[x0,#0x2dc8]`（基 `0x493d7c0`）→ `cmp w0,#4` → `strb w1=1,[x20,#0xc7a]`，切片 `0x3327754..0x332783c` SHA `78001e70…c427`；事件 `0x17e6` 消费者 `0x344e734` 读 `x20=[x19]=payload+8=P+0x169a0` → `cmp w0,#2/#3/#5/#4`（`0x344e768/70/78/80`，SHA `42bdc75c…e816`）。即 `2/3/5/4` 四值状态/枚举而非布尔；**业务命名与 AF/追焦归属仍 `INFERENCE`、未证**。
  - **有界写者负结果（≠无写者）**：`docs/257`（3,710,976 条线性追踪、1,050 ADRP 起点前向 `0x140` B 内 1 读 0 直接写）；`docs/259`（Pass A 835 起点 + Pass B 11 + Pass C 44，约 11 万条解码窗口，直接 str 写者 0、索引 store 0；发现 `0x3447ab0..0x3447abc` 形成 `P+0x169a0` 指针并 spill 到 `[sp,#0x58]`，SHA `96583762…fe8`）；`docs/261`（事件 `0x17e6` 精确 2 处 `0x34498d8` 发射 / `0x3448ab0` 分派，发送/接收链 `0x34498b0..0x34498e4` SHA `78bd53f8…`、`0x344958c..0x34495ec` SHA `65f43564…` 与 OS `0x17eecb8`/`0x17eef88..0x17eef90`/`0x17f20c8` 仅搬运指针值；消费者 `0x344e734..0x344fc8c` 0x1558 B 内 1366 指令/147 store 与 6 个一参被调 0 条派生写；排除 `0x344e9ac mov w0,#2` + `0x344e9b0 str w0,[x21]` 写常量 2 到 Q 及 `0x344eee54/0x344eee7c` 写 3/4 到 `0x4d307b4`）。**0 命中不含全局 CFG、二级被调、运行期回调 `blr [x19]`、Q/R 跨消息别名、PARAM/未对齐/硬件写**，不能称「无写者」。
- **外部 12-29 Fix1 极性反转（`docs/267`，`STATIC ONLY` / CITED 外部锚点）**：外部仓库 `arrebolmedia/xh2s-cine-mod` HEAD `991dd91…`、boot-safety `be26656…` 与原 `FIX_SPEC_730.md` 冲突。本地把 `0x3448360 b.eq 0x344837c`（`e0000054`）改 NOP `0xd503201f` 后 APP SHA `9a356f3842bde54499ca171071b8a4648bee862415bf48837bfc987689e92f4e` 与外部一致；改 NOP 后仅在 `[ctx+0x3408]==0`、`u32[P+4]∈{0,7}`、`s16[Q+0x1c]>1` 三重条件下进入 `0x34483a8..0x34483f0` 5 点写 `2`/`0x800`。**控制流方向与 HEAD `patches.json`「NOP=CONSERVA」一致，与 `FIX_SPEC_730.md` 旧 caveat「NOP 可能强制 descarte」矛盾**；业务标签/极性效果仍 `INFERENCE` / `UNTESTED`；禁用 `0x14000007` 无条件分支变体。
- **外部 Fix2 被否（`docs/265` L34、`docs/267`）**：外部 `0x2394238`/`0x2394234` 是 `0x1701a10` 内部 latch，物理镜头写经 `0x1708e54` 间接 `blr x2`；五处 `36000`（`0x17021fc`/`0x1702394`/`0x17024a0`/`0x17024c0`/`0x1702888`）在 OS stream_00 为 `mov w?,#0x8ca0`，配倒数 `0x7482296b asr#46` 模 36000 与 `levelsens` @`0x1c2f4c0`，即 **360.00° 电子水平角，非 36 ms 定时器**；APP 门控邻域 `0x3447000..0x3449000` 命中 0 ⇒ **禁止应用 Fix2**。外部 `0x4940588`「estado==2＝镜头移动」与本地四值 `2/3/5/4` 消费端粒度矛盾；外部 `0x149a0` 属偏移笔误（本地 `+0x14,lsl#12 + #0x29a0 = +0x169a0`）。
- **证据等级**：`VERIFIED`（静态字节/CFG/同字等价）+ `INFERENCE`（业务归属/极性）+ `UNTESTED`（运行时值、AF 命中率、真机）；外部锚点 `CITED`。
- **阻塞程度**：**硬阻塞**（AF 优化交付）；对波形主线为**条件阻塞**（波形卡不依赖 AF 补丁，但历史 `card_out_r2` 已因混入 AF 基线被废，任何 AF 改动必须先闭合语义与写者链）。

### 2.3 SD 启动链路证据缺口（硬阻塞）

- **已证伪（`docs/120` §5、`docs/02-progress.md` §4、`STATUS.md` §4）**：`loader_image` + `run_to_rec=False` 绕 boot ROM（`open.rs:684-688` 硬拒 XP5，identity 门先于该分支）；运行时 `--patch` 改代码段（`patch.rs::apply()` 只写 RAM 无 I-cache/TB 失效，Unicorn TB 缓存阻断；`docs/100` §1、`docs/37`/`38`）；平移 GFX100 II / X100VI 地址。
- **未测（`STATUS.md:31,80-86`、`docs/02-progress.md:85-99`、`docs/115` §7.2）**：
  - SD Slot2 启动、loader/CRC/watchdog 与回滚恢复；**+52,322,352 B**（`150,999,492 − 98,672,640 B`）的卡是否被接受（社区仅验过 stock 尺寸；`docs/163:39`、`docs/02-progress.md:98`）。
  - 订正注记（2026-12-30，`docs/277` §3）：「社区只在 stock 尺寸上验过」应订正为「X-H2S 本体未验，跨机型（X100VI ~110 MB、X-E5 ~1.03 GB）与 1 GiB 上界已有据；本项目卡仍真机未测」。本地字段自洽（`@0x1fa10` 长度 / `@0x1fa18` CRC-32 / 10 段 64 KiB 零 run）不等于真机可启动/可刷。
  - 真机 boot manifest 与载荷映射冲突：`PR #1815` 记 X-H2S 7.30 boot manifest 声明 DRAM `0x80000000 + 0x70000000`，而载荷落点 `0x6000000`/`0x9000000`/`0x9001000` 不在声明区间，SD 启动链映射未核清；`PR #1781` 记绿灯后黑屏可超 1 min、勿断电。
  - G2 打包只证明声明/逐字节/区间/哈希，**不证明 loader/MMU/启动**（`STATUS.md:56`、`docs/266` §1）。
- **证据等级**：`已证伪`（绕行路线）+ `CODE`（`open.rs`/`patch.rs`）+ `CITED`（PR #1815/#1781）+ `未测`（接受/回滚）。
- **阻塞程度**：**硬阻塞**（卡能打包 ≠ 卡能启动；决定整个 SD 注入路径是否成立）。

### 2.4 G4 真机零进度与无真机条件（硬阻塞）

- `STATUS.md:5,31,58`、`docs/02-progress.md:48,65`、`docs/266` §1：G4 **未开始 / BLOCKED（目前没有真机，非永久禁止）**；真机可见性、像素 format/stride、控制字真值、页可写/可执行、OSD 可见性、MMIO 读安全性、启动与回滚**全部 `未测`**。
- `docs/115` §1–§2、§5、§6.3：真机 7.30 依赖 `control_dump` 探针轮 48 B 读 `0xff990060`/`0xff9a0068` 与影子 `0x29b9c74`，`format=(ctrl>>16)&3`；`format=2/3` 禁 RGBA 直写；`vgImageSubData` 越读 `stride_px ≥ 4786` 可能 data abort；真机 ROM SHA、步幅尺寸、B3、B1 待补；core 7,114 B @`0xf4a000`（`replaces`=7114 零字节 SHA `8505875a…cf83`）与 304 B v3 bridge 仍为真机待验证配置（与当前 v5 7086 B / 468 B combo 桥并非同一已打包真机方案）。
- **证据等级**：`未测`（真机 X-H2S）；`docs/115` 为 SOP 规程，**非实测报告**。
- **阻塞程度**：**硬阻塞**（`docs/120` §3、`docs/266` §1 规定 v1.0.0「宣称可用」必须 G4）。

### 2.5 7.30 / 7.31 不可平移（条件阻塞）

- `docs/115` §0、`AGENTS.md:18`、`STATUS.md:86`、`docs/02-progress.md:94`：官方最新 7.31（2026-11-10）与 7.30 相差 **19,073,738 B**，地址不可平移；本地 `FWUP0027-730catalog.DAT`/`FWUP0027.DAT` 按 SHA 均为 7.30（`0x208=0x30`），**7.31 样本不在本地**（`docs/120` §7）。外部 7.31 gate `0x3448504` 与失效块 `0x344854c`/fall-through `0x3448508` 仅 `CITED`（`docs/267`）。
- **证据等级**：`VERIFIED`（SHA/差异）+ `CITED`（外部 7.31 地址）+ `未测`（7.31 本地定位）。**阻塞程度**：**条件阻塞**（7.30 真机验证不依赖 7.31，但任何跨版本平移被禁止）。

### 2.6 外部项目不可平移（条件阻塞）

- `docs/260`、`docs/265`、`docs/267`、`STATUS.md:10`：官方 X-H2S 下载页无新增；`fujimod.com/bodies/x-h2s/` 静态 9/9、Emulator 4/15、Camera 4/5、FujiMod 2/82，AUTOFOCUS builds 与 SD boot v1 FujiMod SD image 仍 `Not run`；`OpenGateXT5` v0.3.0 属 X-T5 Ver.4.32、`ocf-archive/fujifilm-x-h2s-firmware-tools` 属 v7.49 且第三方写明「Nothing here is ready to install on a camera」、`openfugaku-tools#1526` 属 X-E5 1.12；社区 15.9→24 次/秒来自 X-S20 而非 X-H2S。
- **证据等级**：`CITED` / `PUBLIC REPO`（外部自述未经本地复现）；**阻塞程度**：**条件阻塞**（可作线索不可作交付依据）。

### 2.7 法律 / 保修门禁（条件阻塞）

- `docs/115` §7.1：富士 2026-12-14 官方《Important Notice Regarding Software Modification Tools》声明不验证第三方修改工具，安装非正版软件可能导致无法启动、图像/视频损坏、永久损坏与保修失效（https://fujifilm-x.com/global/news/important-notice-regarding-software-modification-tools/）；`docs/260` 经 Fuji Rumors 转载同一警告；`docs/266` L4 定义「永不自动刷写」红线；`AGENTS.md:15` 禁止把模拟器/静态/他机结果写成真机可用或安全可刷。
- **证据等级**：`官方原文`（公告内容）/ `CITED`（转载 URL）；**阻塞程度**：**条件阻塞**（真机操作前必须用户知情与授权，本项目不自动执行）。

### 2.8 其他未闭合真机前提（`STATUS.md:78-86`；`未测` / 条件阻塞）

真机 pixel format `(ctrl>>16)&3`；ctrl0/ctrl1 真值与 MMIO `ldr` 是否安全（combo `ctrl0=0` 本身不区分「写 0」与「未写」、`both_zero=0` 非独立证据）；OSD stride/像素排布与 OpenVG surface→OSD 平面映射（B1/C4，alpha=0）；`0x6000000`/`0x6100000`/`0x9000000`/`0x9001000` 段归属与页表 AP 权限；真机几何 `0x4fb6990` 运行期值与发布者（模拟器钩子时刻恒 0）；enter=27 与 26 pass 差 1 的时序原因；逐帧时机与 live-view 帧来源。

### 2.9 阻塞汇总

| 卡点 | 证据等级 | 阻塞程度 |
|---|---|---|
| G3 v5 固定底图未闭合（run B/C/D FAIL、2.66x 吞吐退化、CPU 争用、run E 未启动） | `VERIFIED-RUN` + `VERIFIED`（`EMULATOR ONLY`）；归因 `INFERRED` | **硬阻塞** |
| SD 启动链路（+52,322,352 B 接受/回滚、boot manifest 映射、loader/CRC/watchdog） | `已证伪`（绕行）+ `CODE` + `CITED` + `未测` | **硬阻塞** |
| G4 真机零进度 / 无真机条件（format/stride/ctrl/MMIO/OSD/页权限） | `未测` | **硬阻塞** |
| AF `0x4940588` 写者与业务归属未证（含外部极性反转、Fix2 被否、FIX_SPEC_730 矛盾） | `VERIFIED`（静态有界）+ `INFERENCE` + `UNTESTED` | **硬阻塞（AF 功能）** / 条件阻塞（波形主线） |
| 7.30/7.31 不可平移 | `VERIFIED` + `CITED` + `未测` | 条件阻塞 |
| 外部项目不可平移 | `CITED` / `PUBLIC REPO` | 条件阻塞 |
| 法律 / 保修 / 自动刷写红线 | `官方原文` / `CITED` | 条件阻塞 |

---

## 3. 达到「可用的注入固件」还差什么：分层准出门禁

按 `docs/120`、`docs/266` §1 与 `docs/115` 的 G1→G2→G3→G4 门禁，并补 SD 启动链路与 AF 语义两层；**任一层不得跳级宣称**。

### 3.1 G1 静态（当前 PASS，维持条件）

- 条件：BL 编码可反解、`replaces` 规则、区间不重叠、0 FP/SIMD、0 重定位、桥↔核机器绑定、双桥入口同步；v5 当前 `verify_v5_static.py` **V5.1..V5.10 全 PASS**（combo 桥 `0x9000000+0x15D` 与 frame 桥 `0x9001000+0x101` 均 `10e182d2→10f582d2`）。若后续改 core/桥，须重跑全部静态项并更新哈希。

### 3.2 G2 打包（当前静态自洽 PASS，但不证明启动）

- 条件：整卡 < 256 MiB（文件长度）、与 stock 差异全落声明区间、逐字节 payload/哈希一致、`verify_card` 全 PASS；combo 曾卡级 4/0/0、verify_card 34/0/0。**仍须明确声明**：G2 只证明镜像声明/逐字节/区间/哈希，不证明 loader/MMU/启动；新 v5 core（7086 B）尚未生成对应新卡镜像与卡级 verify_card 结果。

### 3.3 SD 启动链路（新增必过层，当前未测）

- 条件（按证据分级逐项闭合）：
  1. 从**卡上 patched `ffboot.bin`** 冷启动（不是 `boot --camera … --patch …` 运行时等价注入），并核对加载时卡内 `0x6000000`/`0x6100000`/`0x9000000`/`0x9001000` 落点与 boot manifest/loader 映射不冲突（回应 `PR #1815`）。
  2. 验证 loader/CRC/watchdog 接受 **+52,322,352 B** 的卡（150,999,492 B vs stock 98,672,640 B）并进入就绪状态。
  3. 验证回滚：恢复 stock 卡可正常启动，且异常绿灯后黑屏按 `PR #1781` 等待 >1 min 不误断电、有明确 stock 回滚路径。
- **当前状态**：`未测` / 硬阻塞；`loader_image` 绕 boot ROM 与运行时改代码段已证伪，不得重试。

### 3.4 G3 模拟器（当前 FAIL；完整 ≥8 guest s PASS 数值条件）

- **宿主前置（`docs/262` §5、`docs/264` §5）**：连续多次采样 `Win32_Processor.LoadPercentage ≤40%` 且 `fujimod-emulator.exe` 进程数为 0；仅以 `OUT` 为差异复制 `run_g3_v5core_d.sh` → `run_g3_v5core_e.sh`，`timeout 780`、`--seconds 8 --wall-seconds 720`，补丁 `69052f04…e732`、core `1681869f…c402`、桥 `f0dcd7fe…500f`、camera `step4_smoke/camera_vg_smoke.json`、env `FUJIMOD_SMAPH_CPU=1, FUJIMOD_DMP_CPU=1`、DUMP 列表与 G3.1 门禁字节不变。
- **必须同时满足的可验证条件（以 `tools/analyze_v5_g3.py run_g3_v5core_e` 输出 `RESULT=PASS` 为准）**：
  - `stop_reason=guest-time-limit`（不得为 `wall-clock-limit`），guest 完整推进 ≥8 s 或至少跑完 1062×281 = 298,422 像素全网格；吞吐 `wall_seconds_per_guest_second` 回落至 ≤~101 host s/guest s（若仍 ≈268.59 则先定位宿主退化源，不得盲跑）。
  - **G3.1** `dump-6100000.bin`（1,193,688 B）SHA == C pass1 golden **`1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`**（当前 `125b102f…14bcc` 为恢复的 dimmed 快照，首差 `776028`）。
  - **G3.2** 头 `[0x57415635, 1062, 281, 0x400069]` @`0x63aefa4`；**G3.3** payload SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`；**G3.4** 46,616 B（16 B 头 + 46,600 B payload）。
  - **G3.5** 6/6 PASS，含 `dump-1b000240.bin` 等于 v4 combo G3 `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`（当前 C `582b21f5…`、D `a4a833d2…` 均 FAIL）。
  - scratch `dump-6300000.bin` `hist_sum=16711632`（host 全网格）、全量 SHA `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`；edges 全量 SHA `a89eeceb35dfdb9592352ea747079b97be7b62632f17b74c406ae3af013b8bfc`；rc 字 `0x1b00104=0`/`0x1b00124=0`。
- **通过后的作用域仍有限**：仅 `VERIFIED-RUN` / `EMULATOR ONLY`，仍是 `--patch` 等价字节注入 + 卡内不存在的 1,193,688 B 合成画布 seed，**不等于 SD 启动、不等于真机可见**。

### 3.5 AF 语义层（AF 功能必过；当前未证）

- 条件：在有界搜索之外闭合 `0x4940588`（`u32[P+0x169a0]`）的**实际写者链**（含全局 CFG、二级被调、运行期 `blr [x19]` 回调、Q/R 跨消息别名、PARAM/未对齐/硬件写），把静态读到的 `2/3/5/4` 四值映射到明确 AF/追焦业务状态；澄清外部 Fix1「NOP=CONSERVA」与 `FIX_SPEC_730.md` 的极性矛盾；证明 Fix2 不适用（已由 `docs/267` 静态否证，禁止应用）；唯在语义和写者链闭合后才允许讨论 AF 补丁，且仍须独立过 G1→G4 与真机 AF 命中率对照。
- **当前状态**：`STATIC ONLY`、有界负结果、`UNTESTED`；无 AF 载荷/补丁/模拟器/真机证据。

### 3.6 G4 真机（最终门禁；当前零进度）

- 条件（按 `docs/115` 与 `docs/266` §1）：
  1. 具备指定 7.30 机身、stock 卡与回滚条件；核验真机 ROM/固件 SHA 与 `FWUP0027-730catalog.DAT` 一致，7.31 不得套用 7.30 地址。
  2. **探针轮**：`control_dump.bin` 48 B 读 MMIO `0xff990060`/`0xff9a0068` 与影子 `0x29b9c74`，得 `format=(ctrl>>16)&3` 真值；若 `format∈{2,3}` 禁 RGBA 直写；确认 MMIO `ldr` 安全性与 stride/像素排布。
  3. **波形轮**：按 SOP 校验 304 B v3 bridge / 7114 B core @`0xf4a000`（`replaces`=7114 零字节 SHA `8505875a…cf83`）或经 G1–G3 重验的 v5 对应包；核对 `x2/x6/x7`、D-cache 自刷（`dc cvac`/`dsb`/`ic ivau`/`isb`）、`vgImageSubData` 越读边界 `stride_px < 4786`；判据 a–d 中 **d（OSD 平面出现波形像素）必须为真机实测**；推进 B1/C4 消费链、B3 `vgCreateImage(...,4)` 枚举与真机几何 `0x4fb6990`。
  4. **冷启动 + 回滚**：7.30 Slot2 冷启动由卡上 patched `ffboot.bin` 启动（与 §3.3 合并验证），记录启动日志、绿灯后等待与 stock 卡恢复回滚证据。
- **当前状态**：`未测` / 硬阻塞；`docs/115` 是 SOP 而非实测结果。

### 3.7 证据分级与台账同步条件

- 每条新结论必须标证据等级与作用域（`真机 X-H2S` / `模拟器 fujimod` / `host` / `社区他机`），按 `AGENTS.md:21` 同步 `STATUS.md`、`CHANGELOG.md`、`docs/02-progress.md`、对应 `docs/internal/` 证据文档与 `docs/116` 证据总表，并保留原字节、目标字节、地址、哈希、回滚路径和门禁结论；外部来源仅记 `CITED`，不得升格为本地证据。
- **本项目不自动完成的部分（红线）**：不自动执行真机、真实 SD 卡写路径、固件/DAT 原件修改、刷写与回滚操作；不把模拟器/静态/他机结果写成真机可用或安全可刷。当前不执行真机是因为**暂无真机**，非永久禁止；后续须由用户在具备指定机身与回滚条件下按 `docs/115` 独立门禁授权推进。

---

## 4. 明确结论与前任说法的差异表

**结论**：现在**不能**称为「可用/可刷的 SD 卡注入固件」；只能称为「**离线研究用 combo 实验卡 + 模拟器 G1/G2 部分验证、G3 FAIL、AF 未证、真机未测**」。G1 静态 PASS、G2 静态自洽 PASS（combo 卡级 4/0/0、verify_card 34/0/0），G3 最新基线 `run_g3_v5core_d/RESULT.md` **FAIL**，G4 零进度。

| 维度 | 前任说法 / 历史称号 | 继承后核实结论 | 证据 |
|---|---|---|---|
| 产物性质 | 「唯一可交付版本」「可交付」「最新实验候选」 | 仅为离线研究用实验卡/补丁；无任何真机验证的可用交付 | `docs/214:10`、`217:19,44`、`219:32`、`STATUS.md:64-68`、`docs/243` |
| G1/G2 | 「已通过」 | 静态 PASS 仅证明镜像自洽；不证明 loader/MMU/启动、不证明真机可用 | `docs/120:77`、`docs/02-progress.md:67`、`STATUS.md:56` |
| G3 注入方式 | 模拟器 G3「跑通」 | 是 `boot --camera … --patch …` 运行时等价字节注入 + 卡内不存在的 1,193,688 B 合成 seed，**不是**从 SD 启动 patched ffboot | `STATUS.md:30`、`docs/266` §0 |
| G3 结果 | v4 combo 单次 `EXIT=0`、magic/ctrl 读回 | v5 固定底图 run B/C/D **全 FAIL**；G3.1 画布恒为恢复 dimmed 快照 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`；G3.5 5/6；run D 吞吐退化 2.66x、run E 未启动 | `docs/253`/`256`/`258`/`262`/`264`、`116` L467–471 |
| AF | 外部 Fix1 / Fix2 被当「AF 改善」线索 | `0x4940588` 写者与业务归属未证；Fix1 极性反转与 `FIX_SPEC_730.md` 矛盾；Fix2 实为 360.00° 电子水平角被否；无 AF 补丁/模拟器/真机证据 | `docs/257`/`259`/`261`/`265`/`267` |
| SD 启动 | 「可产出 SD 卡注入固件」 | +52,322,352 B 卡接受/回滚、boot manifest 映射、loader/CRC/watchdog 全部 `未测`；绕行路线已证伪 | `STATUS.md:31,80-86`、`docs/02-progress.md:98,105`、`docs/115` §7.2 |
| 真机 | 隐含可上机 | G4 零进度 / BLOCKED（目前无真机）；官方公告提示永久损坏与保修失效风险 | `STATUS.md:5,31,58`、`docs/115` §7.1、`docs/266` L4 |
| 跨版本/外部 | 可作依据 | 7.30/7.31 地址不可平移；外部 X-T5/v7.49/X-E5 成果不可平移，仅 `CITED` | `AGENTS.md:18`、`docs/115` §0、`docs/260`/`265` |

---

## 5. 唯一下一步

**隔离宿主 CPU 争用后，在满足「连续多次 CPU ≤40% 且 `fujimod-emulator.exe=0`」时，仅以 `OUT` 为差异从 `run_g3_v5core_d.sh` 派生 `run_g3_v5core_e.sh`（`timeout 780`、`--seconds 8 --wall-seconds 720`，其余输入字节与 G3.1 门禁完全不变），执行一次完整 ≥8 guest s 的隔离 run E，并用 `tools/analyze_v5_g3.py run_g3_v5core_e` 核对 §3.4 全部数值条件**；若吞吐仍 ≈268.59 host s/guest s，则先定位宿主退化来源，不盲跑、不宣称 G3 PASS、不进入真机/SD 写路径（`docs/262` §5、`docs/264` §6、`STATUS.md:9,102`）。

---

## 6. 核对材料索引（按继承顺序）

`E:/AIWorkspace/projects/XH2S_firmware/AGENTS.md`、`PROJECT_STATE.md`、`CONTINUOUS_TASKS.md`、`research-history/docs/100_SESSION_INHERITANCE_AND_WAVE_DECISION_2026-12-23.md`、`research-history/docs/116_EVIDENCE_LEDGER_2026-12-23.md`（440–509 行）、`research-history/docs/120_INJECT_FW_FEATURE_ROADMAP_2026-12-23.md`、`research-history/docs/122_XH2S_COMPLAINTS_TO_UPGRADES_2026-12-23.md`、`research-history/docs/115_REAL_DEVICE_TEST_SOP_2026-12-23.md`、`E:/AIWorkspace/github/xh2s-inject/STATUS.md`、`E:/AIWorkspace/github/xh2s-inject/docs/02-progress.md`、`research-history/docs/242_COMBO_G3_EMULATOR_2026-12-29.md`、`research-history/docs/243_FULL_AUDIT_AND_NEXT_CANDIDATE_2026-12-29.md`、`research-history/docs/250`–`253`、`255`–`262`、`264`–`267`。
