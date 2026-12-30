# 273 · `arrebolmedia/xh2s-cine-mod` RE_AF / DEV_BOARD 锚点本地字节级对账与 SD 路线方法论对照（第 20 轮）

> **口径与红线**：纯只读 host 静态字节 + Capstone 5.0.7 反汇编；**STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED**。不跑模拟器、不补丁/打包、不触碰真机/真实 SD 卡/固件 DAT 原件/刷写路径、不提交或推送 GitHub、不改 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`/`docs/116`。不建全局 CFG；外部仓库仅作 `CITED` 输入，不作为本地验证。
> **证据等级**：`VERIFIED`＝亲读本地已校验镜像的静态字节/反汇编/SHA；`INFERENCE`＝基于静态控制流或指针链的推断；`UNTESTED`＝运行时/真机/效果未验证；`CITED`＝外部文档自述，本地未独立复现。
> **核心纪律**：下表所有「地址/编码核对通过」只证明字节存在与局部控制流结构，**地址核对通过 ≠ AF 语义已证**；不得据外部命名接受 AF/追焦业务归属，更不得生成补丁或刷写建议。
> **前置**：`docs/257`、`docs/259`、`docs/261`、`docs/263`、`docs/265`、`docs/267`、`docs/268`（`docs/116` 未追加）。

## 1. 输入、工具链与外部来源（VERIFIED / CITED）

| 项 | 值 |
|---|---|
| APP（stream_01，AF 任务） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，14,843,904 B，base `0x2CCA000`，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` |
| OS（stream_00，settings/levelsens） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，12,015,376 B，base `0x1421000`，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` |
| 工具链 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe`（3.13.17）+ Capstone 5.0.7；脚本/输出 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r20_arrebol/` |
| 外部来源（CITED） | `https://github.com/arrebolmedia/xh2s-cine-mod` HEAD `991dd91ce08d5f95e9ea1bf78f513ea847676ee2`（`2026-12-29T23:36:30Z`，与 `docs/265/267` 同一提交，无新增）；`docs/RE_AF.md`（blob `c76b6e99b653dfb5918323110cb34d0108dbe474`，3,878 B）、`docs/DEV_BOARD.md`（blob `5110696b627898f8fdcfc094ebbb8da85dc78245`，13,673 B）经 GitHub API 只读抓取（raw 直连超时，未落盘副本） |

## 2. 三分钟结论

1. **外部 RE_AF.md 的 13 类静态锚点中，地址/编码层 12 类 VERIFIED、1 类 CONFLICT（`+0x149a0` 应为 `+0x169a0`，与 `docs/267` 一致）**；所有「AF/defocus/镜头移动/设置」业务标签均为 `INFERENCE`/`UNTESTED`，**地址核对通过 ≠ AF 语义已证**。
2. **Fix1 极性最终判定（VERIFIED 控制流 / INFERENCE 业务极性）**：本地 `0x3448360 e0 00 00 54` = `b.eq #0x344837c`；把该 4 B 改为 `1f 20 03 d5`（NOP）后落入 `0x3448364` 的 hold-counter 自增路径，**绕过了 `0x344837c..0x34483f0` 的失效/5 点写块**，故 **外部 `RE_AF.md`/`FIX_SPEC_730.md` 的「NOP 强制 descarte」旧 caveat 与本地字节相反，判定 CONFLICT/已证伪；与 `docs/267`「NOP=保留测量」方向一致**。但「保留的是 AF 测量」「能改善 AF」仍为 `INFERENCE`/`UNTESTED`（真机未测；外部 emulator 不建模 AF）。
3. **外部 SD 交付路线不可解决我方问题**：他们做 SD 上的 `RAM` 小补丁交付（openfugaku `sd-boot-v1-startup --ram-patches` + `preloaded_ram_edits` trampolín `0x2c94`/`0x1fbc`，`xh2s-730 can_build=false`）；我方 `docs/268 §2.3` 的硬阻塞是**扩展 ffboot（+52,322,352 B）的 SD 接受/DRAM 映射/CRC/watchdog/回滚**。外部 emulator 明确不验 SD 卡交付，故仅可作方法论对照，**零可平移性**。

## 3. 外部 RE_AF.md / DEV_BOARD.md 锚点逐条本地对账表

> 每行均按「只核对存在/编码/局部控制流」执行；「结论」列针对**地址/编码/局部流**，业务归属另注。SHA 为对应本地切片 SHA256（全 64 位，见 `r20_arrebol/r20_anchor_check.out.txt`、`r20_anchor_fast.out.txt`）。

| # | 外部值（RE_AF.md / DEV_BOARD.md，CITED） | 本地实际（VERIFIED 字节/反汇编） | 结论 | 证据切片 SHA | 对本项目的参考用途（含语义边界） |
|---|---|---|---|---|---|
| 1 | `af_task_main @ VA 0x3447c48`，ThreadX pump，队列 `0x65`（recv `0x17eeee8`），16-bit 事件 `0x17d0–0x17e0` | `0x3447c48 fd7bb5a9 stp x29,x30,[sp,#-0xb0]!`；`0x3447c60 adrp x19,#0x4b13000` + `0x3447c64 add x19,x19,#0x620`（=ctx）；`0x3447c8c b #0x3447fdc` 主泵；后接 `0x3447c90..0x3447d1c` 事件 `cmp` 链 | **VERIFIED**（函数入口/序言/泵结构）；队列绑定 `0x65`↔`0x17eeee8` 为 **INFERENCE** | `0x3447c48..0x3447d20`（216 B）`760229d07b35c66ba4b1e9f638e6b9203a87238dce7aec93fda719c92d0920a9` | 定位 AF 任务泵入口；**地址核对通过 ≠ AF 语义已证**，`0x65` 仅作队列编号候选 |
| 2 | 事件队列 `0x65` | APP `0x3447000..0x344b000` 精确 `mov w0,#0x65`（`a00c8052`）6 处：`0x3447170`/`0x3447184`/`0x34473ec`/`0x3448478`/`0x3448484`；`0x3447fe0 b60c8052 mov w22,#0x65` | **VERIFIED**（常量存在与位置）；运行期该队列必为 AF 队列为 **INFERENCE** | `0x3447150..0x3447198`（72 B）`7bbc90a5d25f4b77068435bdf277d52307a67505e5d9b72f89474436e4159c32`（`docs/263 §4`：`a00c8052` @`0x3447150+0x20`=`0x3447170`，随后 `bl #0x17eecb8`） | 与 `docs/263 §4` 的 `0x17de` 队列封装同址印证；**≠ AF 语义已证** |
| 3 | 事件 `0x17d1` → `ctx+0x34a8` 快照 | `0x3447cd0 21fa8252 mov w1,#0x17d1` + `0x3447cd4 cmp w0,w1` + `0x3447cd8 b.ne`；命中分支 `0x3447cdc mov w0,#1; 0x3447ce0 str w0,[x19,#0x34a8]`；三处发送点见 `docs/257 §3`/`docs/263 §6`（`0x32e0e70`/`0x3327a9c`/`0x33f6250`） | **VERIFIED**（分派与 `ctx+0x34a8` 写入编码）；「状态快照」业务命名 **INFERENCE** | `0x3447c48..0x3447d20` `760229d0…0920a9`（同上） | 与 `docs/257/263` 的 `P=u64[ctx+0x3468]` 三候选来源衔接；**≠ AF 语义已证** |
| 4 | `0x17dd → 0x3448324`（MEDICIÓN/defocus，Fix1 所在） | `0x3447fe8 b4fb8252 mov w20,#0x17dd`（比较分派）；handler `0x3448324 add x0,sp,#0xa0; 0x3448328 bl #0x3447114; 0x344832c add x1,x19,w0,uxtw#3; 0x3448330 ldr w1,[x1,#0x2160]; 0x3448334 add x1,x19,x1,lsl#5; 0x3448338 mov w2,#3; 0x344833c str w2,[x1,#0x2538]; 0x3448340 cmp w0,#2; 0x3448344 b.eq #0x3448350` | **VERIFIED**（handler 入口与到 gate 的局部控制流）；「MEDICIÓN/defocus」标签 **INFERENCE** | `0x3448320..0x34483f8`（216 B）`c31eeac4c19a83ccf344c21ca76de739dd1fc17cbb19b5a452c86625a0adddfe` | 证实 `0x3448324` 为 `0x17dd` 分支且仅 `w0==2` 时进入 Fix1 gate；`cmp w0,#2` 是槽位索引比较，**非** `cmp w1,#2`；**≠ AF 语义已证** |
| 5 | Fix1 gate `0x3448360`（file_off `0x77e360`），`e0 00 00 54` `b.eq`，NOP `1f 20 03 d5` | `0x3448360 e0000054`，`word=0x540000e0`，`cond=0(EQ)`，`imm19=7` ⇒ `b.eq #0x344837c`；NOP 内存替换后 APP SHA256 `9a356f3842bde54499ca171071b8a4648bee862415bf48837bfc987689e92f4e`（与外部一致，仅 RAM 计算未写盘） | **VERIFIED** | `0x3448350..0x344837c`（44 B）`283b24402197c6ea27c4070b200329c5705d92135cfdb8f635511d9a9ab5d7aa` | 与 `docs/267 §3.1` 逐字节吻合；仅编码/定位，**≠ AF 语义或极性效果已证** |
| 6 | AF context 基址 `0x4b13620`（x19） | `0x3447c60 73b60090 adrp x19,#0x4b13000` + `0x3447c64 73821891 add x19,x19,#0x620`；另 `0x3447aa8 74b60090 adrp x20,#0x4b13000` + `0x3447aac 94821891 add x20,x20,#0x620` | **VERIFIED**（常量形成）；「AF context」业务归属 **INFERENCE** | `0x3447aa8..0x3447af4`（76 B）`437c9c5263b77e59ca4d22e8520ed39e4787c86119d8ba16002e2ff86d44a286` | 与 `docs/259 §3.2`、`docs/263 §1` 同一基址；**≠ AF 语义已证** |
| 7 | `ctx+0x3408` 1-byte 失效/hold 计数器 | `0x3448364 add x1,x19,#3,lsl#12` + `0x3448368 ldrb w0,[x1,#0x408]` + `0x344836c add w0,w0,#1` + `0x3448370 strb w0,[x1,#0x408]`（= `0x3408`）；`0x344837c add x1,x19,#3,lsl#12` + `0x3448380 ldrb w1,[x1,#0x408]` + `0x3448384 cbnz w1,#0x3448364`；失效块 `0x34483ac mov w1,#6; 0x34483b0 strb w1,[x0,#0x408]` | **VERIFIED**（字节宽度与读写编码）；「失效/hold」语义 **INFERENCE** | `0x3448320..0x34483f8` `c31eeac4…adddfe` | 说明 NOP 后仅自增、失效块写入 6；**≠ AF 语义已证** |
| 8 | `ctx+0x3468` / `+0x3460`/`+0x3478`/`+0x3488` 子结构指针 | `0x3448350 60365af9 ldr x0,[x19,#0x3468]`（P）；`0x3447ab0 80365af9 ldr x0,[x20,#0x3468]`；`0x3447ac0 ldr x0,[x20,#0x3478]`（Q）；`0x3447ac8 ldr x0,[x20,#0x3480]`（R）；`0x3448398 ldr x0,[x19,#0x3478]` | **VERIFIED**（指针槽位读取）；`P` 运行时三选一 **INFERENCE**，真机 **UNTESTED** | `0x3447aa8..0x3447af4` `437c9c52…4a286`；`0x3448350..0x344837c` `283b2440…d7aa` | 与 `docs/257/259/261/263` 的 P/Q/R 符号体系一致；**≠ AF 语义已证** |
| 9 | `ctx->[0x3468] + 0x149a0 = ESTADO AF`（gated `==2`）；`mod/patches.json` 亦写 `+0x149a0` | `0x3448354 01504091 add x1,x0,#0x14,lsl#12` + `0x3448358 21a069b9 ldr w1,[x1,#0x29a0]` ⇒ **`P + 0x169a0`**（`0x14000+0x29a0`），`0x344835c 3f080071 cmp w1,#2`；另一等价编码 `0x3447ab4 add x0,x0,#0x16,lsl#12; 0x3447ab8 add x0,x0,#0x9a0` ⇒ `P+0x169a0`。AF 窗口 `0x3447000..0x344b000` 内 `+0x149a0`（`#0x14,lsl#12`+`#0x9a0`）ADD 对 **0 命中** | **CONFLICT**（外部 `0x149a0` 为偏移笔误；本地实际 `+0x169a0`，与 `docs/267 §5` 判定的 `+0x169a0` 一致）；`0x4940588` 为多值 2/3/5/4 枚举而非「AF 二值状态」为 **VERIFIED**（`docs/261 §4.2`） | `0x3448350..0x344837c` `283b2440…d7aa`；`0x3447aa8..0x3447af4` `437c9c52…4a286` | **禁止沿用外部 `+0x149a0`**；沿用 `docs/257/259/261/263` 的 `P+0x169a0`/`0x4940588` 口径；**地址核对通过 ≠ AF 语义已证** |
| 10 | defocus 接受阈值参数 `0x10ba1` ×100 vs \|defocus\| | `0x34483f4 005cc079 ldrsh w0,[x0,#0x2e]`（Q+0x2e signed-16）→ `0x34483f8 cmp w0,#0; 0x34483fc cneg w0,w0,lt; 0x3448400 and w20,w0,#0xffff`；`0x3448404 20748152 mov w0,#0xba1` + `0x3448408 2000a072 movk w0,#1,lsl #16`（= `0x10ba1`，全 APP 复合编码唯一命中 1 处）；`0x344840c bl #0x17bac60`；`0x3448410 and w0,w0,#0xff; 0x3448414 mov w1,#0x64; 0x3448418 mul w0,w0,w1; 0x344841c cmp w20,w0; 0x3448420 b.le #0x3448364; 0x3448424 b #0x34483a8` | **VERIFIED**（`0x10ba1` 编码、×`0x64`=100、signed-16 读取与分支落侧）；「defocus 接受阈值」业务命名 **INFERENCE** | `0x34483f4..0x344842c`（56 B）`f8d50dc40d23bf72adab3d3c7e95726e728731868d0b3c552cb938dd2ff99ffc` | 为 `docs/267 §3.2` 的 defocus 分支补上 `0x10ba1`×100 精确字节链；**≠ AF 语义已证** |
| 11 | 槽位 `+0x2e` defocus signed-16；stride `0x2cc`；`+0x1c`/`+0x38` 失效字段 | `0x34483f4 ldrsh w0,[x0,#0x2e]`（signed-16）；`0x34483b8 855980d2 mov x5,#0x2cc`；`0x34483bc mov w4,#2`；`0x34483c0 mov w3,#0x800`；`0x34483c4 ldr x2,[x19,#0x3478]`（Q）；`0x34483cc mul x0,x0,x5; 0x34483d0 add x2,x2,x0; 0x34483d4 str w4,[x2,#0x1c]; 0x34483e0 str w3,[x0,#0x38]`；`w1=1..5` 五次循环（`cmp w1,#6; b.ne`），末尾 `0x34483f0 b #0x3448374` | **VERIFIED**（编码、stride、宽度与 5 点循环）；「槽位/失效字段」业务命名 **INFERENCE** | `0x3448320..0x34483f8` `c31eeac4…adddfe`；`0x34483f4..0x344842c` `f8d50dc4…99ffc` | 支撑 Fix1 极性判定的落侧字节；与 `docs/267 §3.2` 一致；**≠ AF 语义已证** |
| 12 | `DEV_BOARD.md` 设置分发 GET `0x14535ec` / SET `0x14535c4`（「AF 调整」） | 两者**不在 APP stream_01**，而在 **OS stream_00**：`0x14535c4 fd7bbfa9 stp …; 0x14535cc bl #0x15c8cb0; 0x14535d4 ret`；`0x14535ec fd7bbfa9 stp …; 0x14535f4 bl #0x15f51bc; 0x14535fc ret` — 均为 16 B 薄包装。与 `docs/188 §②` 所记通用设置读/写分发（调用者 5016/2305 处、ID 空间 15..3426）一致 | **VERIFIED**（地址存在、OS 归属与薄包装编码）；「AF 专用调整入口」为 **INFERENCE/未证**（实为全机通用设置分发） | `0x14535b8..0x1453610`（88 B，OS）`43c71834edede53c2489124d82601db19c8edaa8ac425056bc1764b07f8f3d8e` | 仅证明通用设置 API 存在，不可据此定位 AF 专用设置；**地址核对通过 ≠ AF 语义已证** |

**全局边界**：以上均为 4-byte 对齐 Capstone 线性反汇编 + 有界立即数/ADRP 预筛，**不建全局 CFG**；ADRP+ADD 全镜像扫描因 ADRP 立即数为 PC 相对页偏移（Capstone 已解码为绝对页地址）在本轮脚本口径下返回 0 命中，故 ctx ADRP+ADD 结论仅以 §3 中亲自反汇编的窗口为准，不作全局唯一性声明；`ctx+0x3468` 的运行时 P 三选一与 `0x4940588` 写者均沿用 `docs/257/259/261/263` 的有界负结果（「0 命中 ≠ 无写者」）。

## 4. Fix1 极性最终判定：`RE_AF.md` 旧 caveat vs `docs/267`

| 命题 | 外部 `docs/RE_AF.md` / `docs/DEV_BOARD.md`（CITED） | 本地 v7.30 字节与控制流（VERIFIED） | 最终判定与证据等级 |
|---|---|---|---|
| gate 字节 | `0x3448360` `e0 00 00 54` `b.eq` → `nop 1f 20 03 d5` | 完全一致，`b.eq #0x344837c`（`cond=0`，`imm19=7`）；`0x3448350..0x344837c` SHA `283b2440…d7aa` | **VERIFIED**（编码/落点） |
| NOP 后走哪一侧 | `RE_AF.md` 称「NOP 强制 descarte（丢弃）」；与同仓 HEAD `mod/patches.json`「NOP=CONSERVA」矛盾 | `b.eq` 被 NOP 后**必然 fall-through 到 `0x3448364`**：`u8[ctx+0x3408] += 1` → `bl 0x34476b8` → `b 0x3447fdc`；`0x3448364..0x3448378` SHA 可由 `0x3448350..0x344837c` 与 `0x344837c..0x34483f4` 复算 | **CONFLICT / 旧 caveat 证伪（VERIFIED 控制流）**：NOP 绕过、而非进入失效路径 |
| `b.eq` 落侧 `0x344837c` 是否「强制失效」 | `RE_AF.md` 称「b.eq 路由至 STATE==2 的评估/失效块」 | `0x344837c` 起须依次通过 `[ctx+0x3408]==0`（`0x3448384 cbnz→0x3448364`）、`u32[P+4]∈{0,7}`（`0x344838c/90/94 b.ne→0x3448364`），再由 `[Q+0x1c]>1` 或 `s16[Q+0x2e]` 经 `0x10ba1×100` 判定（`0x34483a4 b.ls→0x34483f4`、`0x3448420 b.le→0x3448364`），才进入 `0x34483a8..0x34483f0` 写 `ctx+0x3408=6` 与 5 点 `[Q+i*0x2cc+0x1c]=2`、`[Q+i*0x2cc+0x38]=0x800`；落侧非无条件直达 | **VERIFIED 控制流结构 / INFERENCE 业务极性**：方向与 `docs/267`、HEAD `patches.json` 一致，与 `RE_AF.md`、`FIX_SPEC_730.md` 旧 caveat 相反 |
| 真机 AF 效果 / 极性最终业务含义 | `RE_AF.md` 自承「NO demostrable estáticamente，模拟器不验证焦点，需真机或 Ghidra 更多上下文」 | 本地无真机、未跑模拟器；`0x4940588` 为 2/3/5/4 四值枚举且写者与业务归属未证（`docs/261/263`） | **UNTESTED**：不得写「NOP 改善 AF」或「NOP 强制丢弃」；禁用 `0x14000007` 无条件分支变体 |

**最终判定（一句话）**：以本地 7.30 字节为准，**NOP=`0x3448360` 绕过 `b.eq` 落入的失效块、落在 `0x3448364` 的 hold-counter 保留路径**；外部 `RE_AF.md` 旧 caveat「可能强制 descarte」**与本地控制流相反，予以否定**；该结论为 `VERIFIED（静态控制流）`，而「保留的是 AF 测量 / 改善 AF」仍为 `INFERENCE / UNTESTED`，与 `docs/267` 口径一致。

## 5. 外部 SD 交付路线 ↔ `docs/268 §2.3` SD 启动链路缺口：方法论对照表

> 仅做只读方法论对照；**未执行任何卡/启动步骤**。外部来源 `docs/DEV_BOARD.md` §1/§7 与 `docs/265 [3]`（HEAD `38843a8b…` / `991dd91…`），均为 `CITED`。

| 维度 | 外部 `arrebolmedia/xh2s-cine-mod` 路线（CITED） | 我方 `docs/268 §2.3` 硬阻塞（VERIFIED/CODE/CITED/未测） | 对照结论：可参考 / 不可参考 |
|---|---|---|---|
| 交付对象 | 不改 `FWUP0027.DAT`、不刷闪存；SD 卡放车机 loader + 补丁列表 + payload，**在 boot 时向 RAM 打小补丁**，file_off 仅作参考 | 扩展 `ffboot.bin`（combo **150,999,492 B**，相对 stock `98,672,640 B` 多 **+52,322,352 B**），含 combo 桥 468 B @`0x9000000`、core 7,086 B @`0x6000000`、frame 桥 452 B @`0x9001000`，依赖 boot ROM/loader 接受与大卡映射 | **不可参考**：对象层级不同（RAM 小补丁 vs 扩展 ffboot）；外部不触碰 +52,322,352 B 接受问题 |
| 启动机制 | `openfugaku sd-boot-v1-startup --ram-patches`（`RamPatches` 在 RAM 中应用）；`preloaded_ram_edits` trampolín：hook `0x2c94` `bl 0x2f3cc` → stub `0x1fbc` → NOP `0x3448360` 落在 section4 的 DMA 重映射 | `docs/268 §2.3` 已证伪绕行：`loader_image`+`run_to_rec=False` 绕 boot ROM（`open.rs:684-688`）；`--patch` 仅写 RAM 无 I-cache/TB 失效（`patch.rs::apply()`）；`PR #1815` 记 7.30 boot manifest 声明 DRAM `0x80000000+0x70000000`，而我方载荷 `0x6000000`/`0x9000000`/`0x9001000` 不在声明区间 | **可参考（方法论）**：确认「RAM patch 交付」与「扩展 ffboot 加载」是两条独立链路；**不可参考**：`0x2c94`/`0x1fbc` 是外部 toolchain 特定 hook/重映射槽，不可搬用到我方映射与页权限缺口 |
| 构建可用性 | `openfugaku` 标 `xh2s-730 can_build=false`（缺 2 个 binding：version-independent stock updater 接受、X-T5 setup/header 无唯一对齐 AArch64 reset-register-clear 序列）；用手工 `recipe_xh2s_final.json`，卡按 RECOMMENDED MANUAL 构造 | 我方 G2 静态/打包自洽 PASS 但不证明启动；G3 v5 固定底图 FAIL（run B/C/D），SD 启动链路接受/DRAM 映射/CRC/watchdog/回滚 **未测** | **可参考（风险命名）**：双方都遇到开放工具链缺少 7.30 原生构建绑定；**不可参考**：外部绕开方式不验证我方卡的 loader/CRC/watchdog |
| 验证与恢复 | emulator 从 `.DAT` 经 SetupHandoff 启动，`ffboot`/`marble_init` 不进 DRAM，**不验证 SD 卡交付**；计划 staged `ISO+REC` check 卡（绿灯）与 `DISP/BACK` + stock `FWUP0027.DAT`（SHA `87c566c1…b13f731b`）恢复卡，均未真机执行 | `docs/268 §2.3` 引 `PR #1781`「绿灯后黑屏可超 1 min、勿断电」；`docs/120`/`266` 规定 G4 真机前不得宣称可刷；无任何真机 SD 接受/回滚实测 | **可参考（分层验证理念）**：分阶段 check 卡 + stock 恢复卡的灰度思路可作未来真机授权后的 SOP 候选；**不可参考**：外部承认其 SD 卡路径未验证，不能作为我方 SD 启动链路缺口的闭合证据 |

**分界一句话**：他们解决的是**「不改 DAT 的 RAM 小补丁交付」**，我方未解决的是**「扩展 ffboot（+52,322,352 B）被 SD 启动链接受、DRAM 映射、CRC/watchdog 与回滚」**；两者问题域不重合，外部路线**对我方 §2.3 硬阻塞零可平移性**。

## 6. 唯一下一步（仅静态、唯一）

按 `docs/263 §6` 既有唯一下一步执行：有界核对 `0x345aeec` 三处 event `0x17d1` 直接调用点 `0x32e0e70`（P1）、`0x3327a9c`（P2）、`0x33f6250`（P3）的上级触发条件/事件来源，判定运行时哪一路 P 被选中；在此之前不再叠加无确定目标的 `0x4940588` 写者扫描，也不生成补丁或任何上机动作。**本文本身不新增 AF 注入/SD 启动动作。**

## 7. 本轮产物与纪律（VERIFIED）

- 新建本文 `research-history/docs/273_ARREBOL_RE_AF_CROSSCHECK_2026-12-30.md`（UTF-8 无 BOM / LF），新增前已核对同名文件不存在。
- 脚本与原始输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r20_arrebol/`（`r20_anchor_check.py`、`r20_anchor_check.out.txt`、`r20_anchor_fast.py`、`r20_anchor_fast.out.txt`）。外部文档经 GitHub API 只读抓取，仅作 `CITED`。
- 未追加 `docs/116`，未改 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`；未提交/推送 GitHub；未运行模拟器；未补丁/打包；未触碰真机、真实 SD 卡、固件 DAT 原件或刷写路径。
