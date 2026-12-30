# 267 — 外部 12-29 Fix1 极性 / Fix2 否定结论与本地 v7.30 静态交叉核对（第 19 轮）

> **口径与红线**：纯只读 host 静态字节 + Capstone 反汇编；**STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED**。未修改 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、`docs/116` 证据表、固件/DAT 原件或任何镜像文件；未提交/推送 GitHub；未运行模拟器（含 openfugaku/Unicorn）；未补丁、未打包；未触碰真机、真实 SD 卡、固件 DAT 原件或刷写路径。外部网页/仓库只作 `CITED` 输入，不作为本地证明。
> **证据分级**：`VERIFIED`＝亲读本地已校验镜像的静态字节/反汇编/SHA；`INFERENCE`＝基于静态控制流或指针链的推断（含运行时参数假设）；`UNTESTED`＝真机/运行时/效果未验证；`CITED`＝外部仓库或文档自述，本地未独立复现。
> **前置文档**：`docs/265_FUJIFILM_TRACKING_2026-12-30.md`、`docs/244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md`、`docs/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md`、`docs/259_AF_GATE_FIELD_WRITERS_STATIC_2026-12-29.md`、`docs/261_AF_GATE_EVENT17E6_DOWNSTREAM_STATIC_2026-12-30.md`。

## 1. 输入、工具链与哈希（VERIFIED）

| 项 | 值 |
|---|---|
| APP（stream_01，AF 任务） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，14,843,904 B，base `0x2CCA000`，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` |
| OS（stream_00，lenscom/levelsens） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，12,015,376 B，base `0x1421000`，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` |
| 工具链 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe`（3.13.17）+ Capstone 5.0.7 |
| 外部锚点 | `arrebolmedia/xh2s-cine-mod` HEAD `991dd91ce08d5f95e9ea1bf78f513ea847676ee2`（`mod/patches.json`）与 `be26656ccbdc36aafee3044357af22252c175de9`（emulator boot-safety）；`patches/FIX_SPEC_730.md`（HEAD 仍为旧文稿） |
| 脚本与原始输出 | `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r19_crosscheck/`：`r19_gate_controlflow.py/.out.txt`、`r19_fix2_36000.py/.out.txt`、`r19_fix2_xref.py/.out.txt`、`r19_levelsens_ref.py/.out.txt`、`r19_patched_sha_memory.py/.out.txt` |

## 2. 三分钟结论

1. **Fix1 门控与外部 7.30 锚点逐字节同一（VERIFIED）**：本地 APP `0x3448350..0x344837c`（`0x2c` B）SHA256 `283b24402197c6ea27c4070b200329c5705d92135cfdb8f635511d9a9ab5d7aa`；`0x3448360` 字节 `e0 00 00 54`（word `0x540000e0`）＝`b.eq #0x344837c`，NOP 新字 `0xd503201f`（`1f 20 03 d5`）。内存中单字替换后的 APP SHA256 `9a356f3842bde54499ca171071b8a4648bee862415bf48837bfc987689e92f4e`，与外部 `9a356f38…` 一致（仅在 RAM 计算，未落盘）。
2. **控制流结构支持外部「b.eq 侧→失效块、fall-through→保留测量」的方向，但语义标签仍为 INFERENCE（VERIFIED 字节 / INFERENCE 语义）**：`0x344837c` 不是无条件跳入失效块，须连续通过 `[ctx+0x3408]==0`、`u32[P+4]∈{0,7}`、`s16[Q+0x1c]>1`（或 defocus 阈值分支）三重条件才进入 `0x34483a8` 起的 5 点 `2`/`0x800` 失效写入循环；否则回到 `0x3448364`。`0x3448364` fall-through 仅 `u8[ctx+0x3408] += 1` 并继续后处理。外部「`estado==2`＝镜头移动」的业务命名仍无本地证明。
3. **Fix2 五处 `36000` 确认存在于本地 OS（stream_00），不在 APP stream_01（VERIFIED）**：VA `0x17021fc`/`0x1702394`/`0x17024a0`/`0x17024c0`/`0x1702888` 全部为 `movz w?,#0x8ca0 (=36000)`， accompanies `0x7482296b asr#46` 模 36000 除法与 `levelsens` 字符串 @`0x1c2f4c0`；属 ThreadX `levelsens` 电子水平角 `360.00°`（厘度），非 36 ms 定时器。与 AF 节奏无关的静态判据成立（`INFERENCE`），运行时仍 `UNTESTED`；**禁止应用 Fix2**。
4. **外部文档自相矛盾**：HEAD `mod/patches.json` 已标 Fix2 `refuted` 且 Fix1「极性已解（NOP=CONSERVA）」，但 HEAD `patches/FIX_SPEC_730.md` 仍写 Fix2 36→32 ms「active」及「NOP 可能强制 descarte」旧极性 caveat；本项目不得依据 `FIX_SPEC_730.md` 应用 Fix2 或据旧极性下结论。
5. **AF 效果与极性仍 UNTESTED（真机未测）**：外部 openfugaku/Unicorn 7.30 stock 与 +Fix1 截图 pixel-identical，仅证 boot-safety；emulator 不建模 AF 焦点，故 AF 实际改善、极性最终判定与 SD 卡交付均只能真机判定（外部 `CITED`；本项目未运行模拟器、未上机）。

## 3. 任务一：Fix1 门控字节与控制流（VERIFIED 字节 / INFERENCE 语义）

### 3.1 精确字节与哈希（VERIFIED）

| 地址 | 原始字节（LE） | 指令 / 含义 |
|---|---|---|
| `0x3448350` | `60365af9` | `ldr x0, [x19, #0x3468]` ⇒ `P` |
| `0x3448354` | `01504091` | `add x1, x0, #0x14, lsl #12` ⇒ `P+0x14000` |
| `0x3448358` | `21a069b9` | `ldr w1, [x1, #0x29a0]` ⇒ `u32[P+0x169a0]` |
| `0x344835c` | `3f080071` | `cmp w1, #2` |
| **`0x3448360`** | **`e0000054`** | **`b.eq #0x344837c`**（word `0x540000e0`，cond=0，imm19=7；Fix1 目标；NOP=`1f 20 03 d5` / `0xd503201f`） |
| `0x3448364` | `610e4091` | `add x1, x19, #3, lsl #12`（fall-through / 保留路径） |
| `0x3448368` | `20205039` | `ldrb w0, [x1, #0x408]` ⇒ `u8[ctx+0x3408]` |
| `0x344836c` | `00040011` | `add w0, w0, #1` |
| `0x3448370` | `20201039` | `strb w0, [x1, #0x408]`（hold-counter +1） |
| `0x3448374` | `d1fcff97` | `bl #0x34476b8` |
| `0x3448378` | `19ffff17` | `b #0x3447fdc`（回泵循环） |

- 切片 SHA256（VERIFIED）：`0x3448350..0x344837c` = `283b2440…d7aa`（与 docs/257 §2 一致）；`0x3448320..0x34483c0` = `4216d6e2…0f9`（与 docs/257 §2 一致）；`0x344837c..0x34483b8` = `e8f0e622…1c7`；`0x34483b8..0x344854c` = `1714d37f…ed09f`；`0x3448364..0x3448508` = `ff539ec1…74b2`；`0x3448508..0x344854c` = `752a8d47…048d`。
- 外部 `mod/patches.json` 称 Fix1 gate 在 file_off `0x77e360` / VA `0x3448360`，锚点 `mov x5,#0x2cc; mov w4,#2; mov w3,#0x800` 在 file_off `0x77e3b8` / VA `0x34483b8`（gate = 锚点−`0x58`）；换算 `0x34483b8 - 0x2CCA000 = 0x77E3B8`、**逐字节吻合（VERIFIED）**。外部 7.30 patched stream_01 SHA `9a356f38…` 亦由本轮内存替换复算匹配（仅 RAM，未写盘）。

### 3.2 `b.eq` 落入路径与 fall-through 路径（VERIFIED 字节 / INFERENCE 语义）

**`b.eq` 落入侧（`0x344837c` → `0x34483f0`）**——并非无条件跳到失效块，链路为：

1. `0x344837c ldrb w1,[ctx+0x3408]`；`0x3448384 cbnz w1, #0x3448364` ⇒ hold 字节非零即回保留路径。
2. `0x3448388 ldr w0,[x0,#4]`；`0x344838c cmp w0,#0`；`0x3448390 ccmp w0,#7,#4,ne`；`0x3448394 b.ne #0x3448364` ⇒ `u32[P+4]` 非 `0`/`7` 即回保留路径。
3. 通过后 `0x3448398 ldr x0,[x19,#0x3478]`（Q）；`0x344839c ldr w1,[x0,#0x1c]`；`0x34483a0 cmp w1,#1`；`0x34483a4 b.ls #0x34483f4`（转入 `0x34483f4..0x3448424` 的 defocus 阈值 `0x10ba1` 判定，可回 `0x3448364` 或进 `0x34483a8`）。
4. `0x34483a8` 起为失效块：`add x0,x19,#3,lsl#12; mov w1,#6; strb w1,[x0,#0x408]`；**`0x34483b8 mov x5,#0x2cc; 0x34483bc mov w4,#2; 0x34483c0 mov w3,#0x800`**；`0x34483c4..0x34483ec` 循环 `w1=1..5`，五次向 `[Q + w1*0x2cc + 0x1c]` 写 `2`、向 `[Q + w1*0x2cc + 0x38]` 写 `0x800`，`0x34483f0 b #0x3448374` 汇入 `bl 0x34476b8; b 0x3447fdc`。

**fall-through / NOP 后路径（`0x3448364..0x3448378`）**：只将 `u8[ctx+0x3408]` 加 1，`bl 0x34476b8`，`b 0x3447fdc`；未见 5 点 `2`/`0x800` 失效写入。

**判定**：外部 HEAD `mod/patches.json` 所称「`b.eq`（estado==2）路由至失效块、fall-through 仅增 hold-counter 并 CONSERVA 测量」与本地 7.30 反汇编的**控制流结构方向一致**，且推翻了 `FIX_SPEC_730.md` 旧 caveat「NOP 可能强制 descarte」；但「`estado==2`＝镜头移动」「CONSERVA＝AF 测量保留并改善」的**业务语义与极性最终效果均为 INFERENCE / UNTESTED**，因为 `ctx+0x3408`、`u32[P+4]`、`s16[Q+0x1c]` 和 `u32[P+0x169a0]` 值的业务命名未经证实。`0x14000007` 无条件分支变体（外部警告会丢弃全部测量）**不得采用**。

### 3.3 外部 7.31 地址与本地 7.30 地址的边界（CITED / 未本地验证）

外部描述中的 `0x344854c`（失效块）、`0x3448508`（fall-through）为 **7.31** APP 地址（7.31 gate `0x77e504` / VA `0x3448504`）；本地手头只有 7.30，对应失效块起于 `0x34483a8`（常量锚点 `0x34483b8`）、fall-through `0x3448364`。按 7.31 gate−7.30 gate = `0x1a4` 换算，`0x3448364 + 0x1a4 = 0x3448508`（吻合），`0x34483a8 + 0x1a4 = 0x344854c`（吻合），但 7.31 镜像不在本地，**7.31「gate word 与上下文 byte-identical」仅为外部 CITED，不作为 7.30 已证的 7.31 结论**。任务描述中把 `0x344837c..0x344854c` 与 `0x3448508` 并列时应按 7.30/7.31 地址分别解读，不得混用。

## 4. 任务二：Fix2 五处 `36000` 常量上下文与 AF 节奏（VERIFIED 字节 / INFERENCE 归属）

### 4.1 口径修正与五处精确字节（VERIFIED）

**五处均不在 APP `stream_01`（`86c8c9f0…`）中，而在本地 OS `stream_00`（`a32a90b7…`，base `0x1421000`）**；外部 `mod/patches.json` 给出的 file_off 与本地换算完全一致：

| VA（OS） | file_off | 原始字节（LE） | word | 指令 | 24 B 上下文 SHA256 |
|---|---|---|---|---|---|
| `0x17021fc` | `0x2e11fc` | `15 94 91 52` | `0x52919415` | `mov w21, #0x8ca0` | `af453c786273a77872ad16173c1a1f3a66b6a37caa4b466cb3eb19a897378b38` |
| `0x1702394` | `0x2e1394` | `02 94 91 52` | `0x52919402` | `mov w2, #0x8ca0` | `fe77742a3bf594cd936e9a986f3dc47241dde84059472d83cdb6302b77869636` |
| `0x17024a0` | `0x2e14a0` | `15 94 91 52` | `0x52919415` | `mov w21, #0x8ca0` | `b4906948bf911d69d3532d27fb2a75d9d8e4841fdfa2cd4b4eae19e62109ef9d` |
| `0x17024c0` | `0x2e14c0` | `00 94 91 52` | `0x52919400` | `mov w0, #0x8ca0` | `10b668eb75bf8da60f8a070e3f088645c10e7dd47fb4cff77f94f67efc794783` |
| `0x1702888` | `0x2e1888` | `01 94 91 52` | `0x52919401` | `mov w1, #0x8ca0` | `92228ef6f7b412ae534bbfcfb6dc1e56f140b24d8af28c7f3a0876e0c67d0593` |

APP 门控邻域 `0x3447000..0x3449000` 内 `movz w?,#0x8ca0` 命中 **0**（VERIFIED，有界）。

### 4.2 `levelsens` 360.00° 电子水平角证据链（VERIFIED 字节 / INFERENCE 任务归属）

- `0x1702380 mov w0,#0x296b` + `0x1702384 movk w0,#0x7482,lsl#16` 组成倒数常量 `0x7482296b`（同样见于 `0x1702874/0x1702878`）；`2^46 / 0x7482296b = 35999.999987 ≈ 36000`，随后 `smull x0,w21,w0; asr x0,x0,#0x2e; sub w0,w0,w21,asr#31; msub w21,w0,w2/w1,w21` 即 **模 36000 取余**。`0x17021fc` 处 `sub w0,w21,w0` / `0x17024a0` 处 `sub w21,w21,w0` / `0x17024c0` 处 `sub w0,w0,w1` 与 `0x1702394`/`0x1702888` 的 `msub` 均以 `36000` 为**整周 360.00°（厘度）**做环绕/取模。
- OS rodata 字符串 `levelsens` 确实位于 `0x1c2f4c0`（file `0x80e4c0`，VERIFIED）；任务入口 `0x1701a10` 为 ThreadX 风格 prologue + `mov w21,#0x41; bl #0x17eeee8`（消息队列接收，timeout=-1），其内 `x19 = 0x2394258`。
- **有界负结果**：在 OS/APP 两切片中未发现指向 `0x1c2f4c0` 的直接 `adrp` 页 `0x1c2f4000` 或 `u64` 立即指针（0 命中），故「`0x1701a10` 任务名＝`levelsens`」的绑定为 **INFERENCE / CITED（与外部一致，但本地未闭合字符串 xref）**。
- 旧 Fix2 三处 `0x17021fc`/`0x17024a0`/`0x17024c0` 改 `0x8ca0→0x7d00` 仅在内存中复算得 OS SHA256 `28fd18d0dab7e0138e8b6840bf4173d27aac0241ed556e9800a4271c19ff140f`，与 `FIX_SPEC_730.md` 的 `28fd18d0…` 一致——**这只证明旧文稿的 3 字编码，不证明计时语义**；因只改 5 处中的 3 处，会注入约 `40°` 偏置并破坏电子水平，对 AF 无作用。

### 4.3 与 AF 节奏的关系（INFERENCE / UNTESTED）

- 在 `0x1701a10..0x1702900` 有界范围内，`MOVZ w?,#0x17d1` / `#0x17dd` / `#0x17e6` 命中均为 **0**（VERIFIED）；`0x4940588` 门控与事件 `0x17d1`/`0x17dd`/`0x17e6` 链路均在 APP `stream_01`（docs/257/259/261），与 OS `levelsens` 常量无静态交集。
- 外部所述「AF 测量节奏由 sensor/ISP/PDAF 帧时钟驱动（msg `0x17d1` 每帧；`0x17dd` 是无静态 caller 的 SW callback），ARM 中无可补丁 timing 常量」与本轮静态观察不矛盾，但「每帧」「无静态 caller」及「无任何间接 AF 影响」的运行时结论仍为 **INFERENCE / UNTESTED**（有界静态不能证明全局无关）。
- **结论**：Fix2 五处 `36000` 与电子水平角相关、与 AF 节奏无静态关联；**禁止按 `FIX_SPEC_730.md` 或 docs/244 §1.1/§2.2 的「36→32 ms」口径应用 Fix2**。

## 5. 任务三：外部 12-29 结论 ↔ 本地 docs/257/259/261（含 docs/244）对照表

| 议题 | 外部 12-29 结论（`991dd91…` / `be26656…` / `FIX_SPEC_730.md`，CITED） | 本地 v7.30 静态证据（VERIFIED / INFERENCE） | 一致性 / 矛盾与证据等级 |
|---|---|---|---|
| Fix1 gate 字节 | `0x3448360` `0x540000e0 b.eq 0x344837c`→`nop 0xd503201f`；file_off `0x77e360`；patched stream_01 SHA `9a356f38…` | `0x3448350..0x344837c` SHA `283b2440…d7aa`，`0x3448360 e0000054`，内存 patched SHA `9a356f3842bde…` | **完全一致（VERIFIED 字节）**；仅编码与定位，不证效果 |
| 极性：`b.eq` 侧 vs fall-through | HEAD `patches.json`：NOP=CONSERVA，`b.eq`（estado==2）→失效块 `0x34483b8`（写 `2`/`0x800` 到 5 点），fall-through `0x3448364` 仅增 hold-counter；旧 `FIX_SPEC_730.md` 却写「NOP 可能强制 descarte」 | `0x344837c` 经 `[ctx+0x3408]==0`、`u32[P+4]∈{0,7}`、`s16[Q+0x1c]>1` 三重条件才进 `0x34483a8..0x34483f0` 5 点写 `2`/`0x800`；fall-through `0x3448364` 仅 `u8[ctx+0x3408]+=1` | **控制流方向与 HEAD `patches.json` 一致、与旧 `FIX_SPEC_730.md` 矛盾**；`b.eq` 侧非无条件直达失效块；业务极性标签仍 **INFERENCE / UNTESTED** |
| 「状态==2＝镜头移动」 ↔ `0x4940588` 四值消费端 | `estado==2`（lente 移动）作为单一 AF 状态判据；`patches.json` 的 `af_levers_future.hook_points` 甚至写成 `ctx->[0x3468]+0x149a0` | **docs/257**：`P2+0x169a0 = 0x4940588` 受 `0x344835c cmp w1,#2` 与 `0x332782c cmp w0,#4` 区分；**docs/261 §4.2**：事件 `0x17e6` 消费者 `0x344e734` 在 `0x344e764 ldr w0,[x20]` 后于 **`0x344e768 cmp w0,#2` / `0x344e770 cmp w0,#3` / `0x344e778 cmp w0,#5` / `0x344e780 cmp w0,#4`**（切片 `0x344e760..0x344e788` SHA `42bdc75c…8e816`）四值分派；**docs/259/261**：有界范围内 0 条写 `2`/`4` 的静态写者 | **数值 2 门控一致，语义粒度矛盾/外部过度简化**：同一全局字至少按 2/3/5/4 四值分派，不是「仅二值＝镜头移动」；外部 `0x149a0` 属偏移笔误（本地 `0x3448354` `#0x14,lsl#12` + `#0x29a0` = `+0x169a0`）。业务归属（AF/追焦）**UNTESTED/未证实** |
| Fix1 业务归属与写者 | `af_task_main @0x3447c48`、AF ctx `0x4b13620`、msg `0x17dd→0x3448324` 被标作 „MEDICIÓN/defocus“ | docs/257/259/261 证实 `0x4940588` 为 caller2 event `0x17d1` 发送路径与 `0x17dd` 门控、event `0x17e6` 消费路径共享的多值状态字；0 条直接/索引写者（有界），`0x3447abc` 仅把指针当数据 spill；AF 归属未证实 | **机制不矛盾，归属未证**：外部命名比本地证据强；本地不得据外部描述宣称 AF/追焦状态机或写者已定位（**INFERENCE / UNTESTED**） |
| Fix2 `36000` | HEAD `patches.json`：`refuted`，`levelsens` 360.00°，5 处 @ `0x2e11fc/0x2e1394/0x2e14a0/0x2e14c0/0x2e1888`；旧 `FIX_SPEC_730.md` 仍写 Fix2 36→32 ms「active」 | 本轮 5 处逐字节匹配，`0x7482296b asr#46` 模 36000、`levelsens` @`0x1c2f4c0`、APP 邻域 0 命中 | **与 HEAD `patches.json` 一致、与 `FIX_SPEC_730.md` 及 docs/244 §1.1/§2.2 矛盾**；**禁止据 `FIX_SPEC_730.md` 应用 Fix2**（VERIFIED 字节 / INFERENCE 无关性） |
| 7.30 vs 7.31 | 外部称 gate word 与上下文 byte-identical，并基于 7.31 控制流复核外推 7.30 | 本地只有 7.30；7.30 门控与 5 点失效循环已证，7.31 无本地镜像 | **不可本地复核 7.31**，按 7.30 独立结论记账；不得把外部 7.31 结论写成 7.30 已证（**CITED**） |
| emulator 与真机 | `be26656…`：openfugaku/Unicorn 7.30 stock 与 +Fix1（RAM poke `0x3448360=1f 20 03 d5`）均达 live-view Movie，截图 **pixel-identical**、8 frames nonblack、无 crash、`--dump` 证 NOP 驻留；明确 emulator 不建模 AF，SD 卡交付未验证 | 本项目未运行模拟器、未上机；纯静态证据无法判定行为效果 | **外部 boot-safety 为 CITED，非本地复现**；pixel-identical 只说明启动画面无差异，**AF 实际效果/极性与真机安全性均 UNTESTED** |

### 5.1 外部文档内部矛盾与禁用声明（CITED + 本地交叉验证）

- HEAD `patches/FIX_SPEC_730.md`（`https://raw.githubusercontent.com/arrebolmedia/xh2s-cine-mod/main/patches/FIX_SPEC_730.md`）仍保留：①「Fix 2 — Timing 36→32 ms（stream_00）」3 字修改表与 patched OS SHA `28fd18d0…`（本轮证实只是 36000→32000 的电子水平偏置）；②「CAVEAT FUERTE sobre Fix 1」旧极性称 NOP 可能强制 descarte；③「Pendiente 3: Prueba en cámara real」等旧状态。与同仓 HEAD `mod/patches.json` 的「Fix2 REFUTADO、POLARIDAD RESUELTA（NOP=CONSERVA）」**直接矛盾**。
- **本项目纪律：禁止依据 `FIX_SPEC_730.md` 应用 Fix2，禁止采用其旧极性 caveats 或 `0x14000007` 无条件分支变体，禁止把外部 X-S20 的 15→20→24 次/秒数字写成 X-H2S 结果。**

## 6. 文末：docs/244 AF 归属跟进的只读修订建议（待总控决定，不在本任务改动 docs/244）

以下仅为**只读修订建议**，本任务未改动 `docs/244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md`，是否执行**待总控决定**：

1. 建议把 `docs/244 §1.1` 的 Fix2「36→32 ms」表述降级为「**历史错误归因（CITED/REFUTED）**」，注明 5 处 `36000` 实为 OS stream_00 `levelsens` 的 `360.00°` 电子水平角，**禁止应用**；§2.2 保留字节/立即数编码复核，但删除或加注「非计时窗口」。
2. 建议在 `docs/244 §2.3` 后补一句静态控制流细化：`0x3448360 b.eq 0x344837c` 的落入侧须经 `[ctx+0x3408]==0`、`u32[P+4]∈{0,7}`、`s16[Q+0x1c]>1` 才进 `0x34483a8..0x34483f0` 的 5 点 `2`/`0x800` 失效写入；fall-through `0x3448364` 仅增 `u8[ctx+0x3408]`。据此可把 §2.3 的「像是让这种状态走计数/延迟路径」更新为「与 HEAD `patches.json` 所述 NOP=保留路径方向一致（INFERENCE），但业务极性与 AF 效果仍 UNTESTED」。
3. 建议在 `docs/244 §5` 唯一下一步或 §6 后增加「外部 12-29 增量交叉核对指针」：引用本文 `docs/267` 与 `docs/257/259/261`，明确 `0x4940588` 的四值消费端（`cmp w0,#2/#3/#5/#4` @ `0x344e768..0x344e780`）与外部「状态==2＝镜头移动」的语义粒度矛盾，AF 归属仍未证实。
4. 建议保留 §0/§3 边界口径并加注：外部 Unicorn 7.30 stock 与 +Fix1 截图 pixel-identical 仅证 boot-safety，emulator 不建模 AF；真机 AF 效果、极性与 SD 卡交付全部 **UNTESTED**，G3 判定不被替代。

## 7. 本轮产物与纪律（VERIFIED）

- 新建本文 `research-history/docs/267_EXTERNAL_FIX1_POLARITY_CROSSCHECK_2026-12-30.md`（UTF-8 无 BOM / LF），新增前已核对同名文件不存在。
- 脚本与原始输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r19_crosscheck/`（`r19_gate_controlflow`、`r19_fix2_36000`、`r19_fix2_xref`、`r19_levelsens_ref`、`r19_patched_sha_memory` 共 5 组 `.py`/`.out.txt`）。假设补丁 SHA 仅在内存中复算，**未写出任何补丁镜像**。
- 未改 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、`docs/116` 证据表、`docs/244`；未提交/推送 GitHub；无模拟器、无补丁/打包、无真机/真实 SD 卡/固件 DAT 原件/刷写路径操作。
