# 263 · AF 目标字 0x4940588 的下游别名写者 / 常量作者反向回溯 / 事件 0x17de 接收端有界静态核对（2026-12-30）

> **勘误/作废注记（第21轮，依据 docs/270 与 docs/275，STATIC ONLY）**：本文 §1 表中 P3+`0x169a0`=`0x48ec1d0` 为算术笔误，已作废，正确值 `0x480c1d0`（`0x47f5830+0x169a0`）。
> **勘误/作废注记（续）**：§4/§5/§6「P 在静态上为三选一（INFERENCE）」及 §6 唯一下一步的「三选一」表述已作废——三个独立 caller（C1 `0x32e0a5c`/C2 `0x33275b8`/C3 `0x33f5e24`）谁最后发 `0x17d1` 谁写 `u64[ctx+0x3468]`；P=P2 仍 INFERENCE。
> **口径**：STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED。未跑模拟器、未补丁、未打包、未触碰真机/真实 SD 卡/固件 DAT 原件/刷写路径、未提交或推送 GitHub、未改 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md` 或 116 证据表。不建全局 CFG；所有窗口上限、起点数、排除条件显式列出。
> **证据等级**：`VERIFIED` = 本轮落盘字节/Capstone 5.0.7 反汇编可直接复查的静态事实；`INFERENCE` = 基于既有静态链与窗口的推断（含 P=P2）；`UNTESTED` = 需运行期/真机或未加载切片才能判定。
> **承接**：`docs/261_AF_GATE_EVENT17E6_DOWNSTREAM_STATIC_2026-12-30.md` §6「替代有界方向」A/B/C；前置 `docs/257`、`docs/259`、`docs/245/246`。

## 1. 输入与基线（VERIFIED）

| 项 | 值 |
|---|---|
| APP | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，base `0x2CCA000`，14,843,904 B / 3,710,976 ins，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` |
| OS | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，base `0x1421000`，12,015,376 B / 3,003,844 ins，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` |
| 工具 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7（`detail=True, skipdata=True`；全镜像粗扫用 `detail=False, skipdata=True`） |
| 目标字 | `P+0x169a0`，`P = u64[ctx+0x3468]`，`ctx = 0x4b13620`；P1=`0x4bb7e08`→`0x4cb0fa8`，P2=`0x4929be8`→`0x4940588`，P3=`0x47f5830`→`0x48ec1d0`；发送端结构窗口 `0x3447ab0..0x3447af4` SHA `350e865e4fab791ee9ffb2fbfaa8bb41ddef5094c9c9744f8c99855415cda537`（`80365af9 ldr x0,[x20,#0x3468]`；`00584091 add x0,x0,#0x16,lsl#12`；`00802691 add x0,x0,#0x9a0`；Q=`[x20+0x3478]`，R=`[x20+0x3480]`）。运行时 P=P2 为 `INFERENCE`，真机 `UNTESTED`。 |

## 2. 方向 A：`0x344e734` 四分支与一级被调的 Q/R/P 别名写（VERIFIED 有界负结果）

窗口：`0x344e734..0x344fc8c`（0x1558 B / 1366 ins，Capstone 线性、无 CFG）。符号状态把 `T=[x19]=P+0x169a0`、`Q=[x19+8]`、`R=[x19+0x10]`、`CTX=0x4b13620` 与栈槽分开建模；BL 处清空 caller-saved 寄存器并保留 callee-saved/栈，被调单独以 ≤0x600 B / ≤500 ins / 首 `ret` 为上界分析。

| 分支 | 体范围 | 切片 SHA256 | 关键字节/反汇编与写者判定 |
|---|---|---|---|
| `cmp #2` | `0x344e86c..0x344e8b4` | `f620f6710c66792a099a2c9927f50eda4c85e2dd2a36e8158d3ba160a1cbc223` | `x21=[x19+8]=Q`、`x22=[x19+0x10]=R`、`x20=T`；`0x344e888 a00200b9 str w0,[x21]` / `0x344e890 a00a0079 strh w0,[x21,#4]` / `0x344e894 bf1e0039 strb wzr,[x21,#7]` / `0x344e89c a01a0039 strb w0,[x21,#6]`；`0x344e9b0 a00200b9 str w0,[x21]` 写常量 2 到 **Q+0**（`0x344e9a8..0x344e9b8` SHA `af70ae7f4d523191e9985792c0a80b60c300d142072e8433ddbf82d1c83a4bbb`，`0a000014 40008052 a00200b9 13000014`），非目标字 |
| `cmp #3` | `0x344eacc..0x344eb44` | `ed979c953ec66dcaedcdd4bfc22e292928c746c861fc81803d376722d1636dec` | `x8=Q`；`0x344eb28 000100b9 str w0,[x8]`、`0x344eb30 00090079 strh w0,[x8,#4]`、`0x344eb34 071d0039 strb w7,[x8,#7]`、`0x344eb3c 00190039 strb w0,[x8,#6]`；无 BL；0 T-based store |
| `cmp #5` | `0x344eb44..0x344eb58` | `5e4c14de6c27fa203813b2d05982e02f5c2df4498a46bf3e2262adc592b3aabb` | `620a40f9 ldr x2,[x19,#0x10]`=R；`610640f9 ldr x1,[x19,#8]`=Q；`e00314aa mov x0,x20`=T；`45f5ff97 bl #0x344c064`；`ab000014 b #0x344ee00` |
| `cmp #4` | `0x344eb58..0x344eb74` | `a4a330d0125906d2c2d76e6dc553ce28322ac6eda94d7b113645e66f41bc96ac` | `610640f9 ldr x1,[x19,#8]`=Q；`e00314aa mov x0,x20`=T；`20f4ff97 bl #0x344bbe0`；`a7000014 b #0x344ee00` |

- **消费者本体**：共 83 条 store，**0 条 T（`P+0x169a0`）派生 store**。`0x344fa94 801400b9 str w0,[x4,#0x14]`（写值 2）为线性反汇编假阳性：其 `w0` 来自 `0x344fa90 00504039 ldrb w0,[x0,#0x14]`（T+0x14 的 u8），且受 `0x344fa88 cbnz w6,#0x344fb5c` 门控，不是常量 2。`0x344ee80 01b407b9 str w1,[x0,#0x7b4]`（值 4）写全局 `0x4d307b4`，docs/259 已排除。
- **一级被调（有界）**：
  - `0x185c890`（OS，212 B / SHA `6dab8ec54c8600734bfa8fe13ae8fffb7ebcd3866543686e0a220d2bc6252144`）：7 store，全为栈/prologue，0 命中。
  - `0x344aebc..0x344b4bc`（APP，1536 B / 384 ins / 无 ret，SHA `1d0f6a5caad7fef6b05d26370cf016c6709412e4fa83f0b3ddf1188d6058238a`，`x0=T,x1=Q,x2=R`）：46 store，其中 `0x344af14 41008052 mov w1,#2` + `0x344af18 610200b9 str w1,[x19]`（`x19=Q+0`，SHA `a2d7521047a5a9c8636e25568edbb7e0e77f494f16e36435e496f0c90a1fd2b7`）写 **2 到 Q**；`0x344b0bc 60a00d39 strb w0,[x3,#0x368]` 写 2 字节到 `0x45c6358`（SHA `3138f8b6ba374a8abeff75713295dc2671cdcda0ca4adcc59e95ffc18690096b`）；0 T-based store。
  - `0x344c064..0x344c310`（APP，684 B / SHA `6ec715955d5c594e52197d65674650d36e96ce72ad0b90fb4c5be19044e5617b`，`x19=T,x20=Q,x21=R`）：27 store，9 Q-based，0 T-based；关键 `0x344c140..0x344c178` SHA `009b5080a6a9f658eaa639497cd70f9121af73e43d268528bd3bd3755c3a2353`：`e0079f1a cset w0,ne` + `00781f53 lsl w0,w0,#1` + `800200b9 str w0,[x20]` ⇒ 写 **0 或 2 到 Q+0**（数据依赖 `cmp w0,#1`）。
  - `0x344bbe0..0x344bf2c`（APP，844 B / SHA `72d76106b147e63421bc01f6ea8262c295959d9c5bda4d901e11a55fa8172bae`，`x20=T,x19=Q`）：18 store，6 Q-based，0 T-based。
  - 其余一级被调 `0x3449bac`（0 store）、`0x3449a90`（3）、`0x3449964`（1）、OS `0x17bac60`（2）、OS `0x190b780`（0）：0 命中。
- **A 结论（VERIFIED）**：四分支体与已列一级被调内，**写值 2/4 到 `0x4940588`（`P+0x169a0`）者 0 命中**；存在多处写 2 到 `Q+0`（`0x344e9b0`、`0x344af18`、`0x344c158`）。Q/R 与 P 的跨消息别名属 `INFERENCE`/`UNTESTED`：发送端 `Q=u64[ctx+0x3478]` 与 `T=u64[ctx+0x3468]+0x169a0` 为不同槽，ctx 头块及 `0x4940588` 在落盘切片无可读初始化字节（docs/259 §5）。二级/三级被调未追（如 `0x3380c98`、`0x337b42c`、`0x185bca0`、`0x17f22b8`、`0x17f2298`、`0x17ba9c0`）。

## 3. 方向 B：APP 全镜像 `mov w0,#2/#4` → `str w0` 基址 ≤2 级回溯（VERIFIED 有界负结果）

- **编码与窗口**：精确字节匹配 `40008052`（`mov w0,#2` = `movz w0,#2`）与 `80008052`（`mov w0,#4`），4-byte 对齐；起点数 **8,378**（#2/#4 分离统计见输出）；前向 **≤4 ins**（严格紧邻 idx+1 = **1,112**，含 w0 未被改写的 ≤4 ins 候选 = **1,328**：#2 959 / #4 369）；排除条件：前向出现任何 `w0` 重定义即停止，非 `str w0` 内存 store 排除（本集合无此类），`sp` 基址判为栈写排除；每个候选后向 **0x200 B / ≤128 ins**，基址寄存器定义链做 ≤2 级严格解析（扩展 ≤4 级仅做敏感度对照），解析 `adrp`/`mov`/`add(含 lsl#12)`/`ldr 64-bit`；命中判据为 `P+0x169a0`、`0x4940588`/`0x4cb0fa8`/`0x48ec1d0`。输入 APP 3,710,976 ins，SHA 同上。
- **1,328 候选在 ≤2 级解析后的分类**：`SP` 栈写 **688**、`U` 未在窗口内可解析基址定义 **496**、`G` 可解析全局基址 **138**（80 个不同全局值，**0 个落在 `0x40000000..0x4c000000`**，故无一为 P 候选或 `P+0x169a0`）、`C` 常量基址 **6**。≤4 级扩展仅 38 例表达式变化，**HITS_STRICT_2LEVEL = 0，HITS_EXT_4LEVEL = 0**。
- **代表性记录（VERIFIED）**：
  - `CAND 02ccff98 40008052` → `STORE 02ccff9c e0b30079 w0,[sp,#0x58]`，`<=2: SP` ⇒ 栈写排除。
  - `CAND 02cd9304 80008052` → `STORE 02cd9308 800200b9 w0,[x20]`，`<=2: U(cbz@02cd9280)` ⇒ 控制流合流处基址不在直链内排除。
  - `CAND 02cfbb7c 40008052` → `STORE 02cfbb80 80060039 w0,[x20,#1]`，`<=2: G(0x3b67248)` ⇒ 非目标全局排除。
  - 已知假阳性复现：`CAND 0344e9ac 40008052` → `STORE 0344e9b0 a00200b9 w0,[x21]`，`<=2: U(load@0344e86c)`（x21=Q），未构造出 P 链排除。
- **B 结论（VERIFIED）**：在该编码/窗口/回溯深度下，APP 内可解析到 `u64[ctx+0x3468]+0x169a0`（含 `+0x14,lsl#12` / `+0x16,lsl#12` 等价编码）的 `mov w0,#2/#4` 写者 **0 命中**。分辨率受限于 0x200 B 直链窗口与常量寄存器传播，故保守解析为 `U` 的 496 例不能视为已排除存在复杂别名。

## 4. 方向 C：事件 `0x17de`（`0x3447280`）→ OS 接收端是否回写 P 字段（VERIFIED 有界负结果；P=P2 仍 INFERENCE）

- **发射端（APP，VERIFIED）**：`0x3447280..0x344729c`（32 B，SHA `8f983632c72b91fda3a01f0d690a6349a4966c895a3ce60ab8c80257965a47f3`）：`fd7bbfa9 stp x29,x30,[sp,#-0x10]!`；`02008052 mov w2,#0`；`010080d2 mov x1,#0`；`c0fb8252 mov w0,#0x17de`；`afffff97 bl #0x3447150`；`fd7bc1a8 ldp`；`c0035fd6 ret`。另有 `0x3447f08 c1fb8252 mov w1,#0x17de`（APP 全镜像 `0x17de` 精确立即数共 8 条，其中 5 条 `udf #0x17de` 为数据噪声）。
- **队列封装（APP `0x3447150..0x3447198`，72 B，SHA `7bbc90a5d25f4b77068435bdf277d52307a67505e5d9b72f89474436e4159c32`）**：`e0430079 strh w0,[sp,#0x20]`（event `0x17de`）；`d09b8e97 bl #0x17ee0a8`（填 `[sp+0x22]`）；`a00c8052 mov w0,#0x65`（queue）；`e08f0039 strb w0,[sp,#0x23]`；`f42700b9 str w20,[sp,#0x24]`（length 0）；`f31700f9 str x19,[sp,#0x28]`（payload 0）；`e1830091 add x1,sp,#0x20`；`cc9e8e97 bl #0x17eecb8`（OS 消息原语）。
- **OS 接收端（OS `0x17eecb8..0x17eed7c`，196 B，SHA `a3212460451de1721e32286cc1911a79f8ce8ddbc4972a93c1e8fce2413e13ae`）**：按消息类型 `w0=0x65` 查表并校验长度；`017eecf0 a03c00b0 adrp x0,#0x1f83000` + `017eecf4 01b046f9 ldr x1,[x0,#0xd60]` 取出 `0x1f83d60` 处 `24d97e0100000000` = `0x17ed924`（SHA `3a4f9b26fd016a59bae40718791766c21d8f05d4414cc2432b78560561fd137d`），`017eecfc 20003fd6 blr x1` 指向 `0x17ed924 c0035fd6 ret`（空 stub，SHA `0ed02ccfff9bfdd685c74e61a398162b209357c8bf690de228f403bbe80d99a7`）；随后 `017eed14 9b84a197 bl #0x4ff80`（**落在此 OS 切片之外**，低于 OS base `0x1421000`）取目标缓冲 `[sp+0x38]`，并执行 12 B 拷贝：`017eed28 01000079 strh w1,[x0]`（回写 `0x17de`）、`017eed30 01080039 strb w1,[x0,#2]`、`017eed38 010c0039 strb w1,[x0,#3]`、`017eed40 020400b9 str w2,[x0,#4]`。该目标缓冲由消息类型 0x65 的接收表决定，未见 `P+0x169a0` 参与。
- **全 OS/APP 线性对照（VERIFIED，cap=全镜像，无 CFG）**：OS 3,003,844 ins 中精确 `0x17de` 立即数 3 条（均 `udf #0x17de` 噪声）；`ldr/str ...,#0x3468` 仅 2 条（`0x161a6dc 336834b9 str w19,[x1,#0x3468]`、`0x161a6f8 006874b9 ldr w0,[x0,#0x3468]`，均为 32-bit，非 64-bit `P=u64[ctx+0x3468]`）；OS 中 `ADRP+ADD` / `ADRP+[mem]` 解析到 P1/P2/P3/`P+0x169a0`/`ctx` 者 **0 命中**。APP 3,710,976 ins 同样 0 条 `ADRP+ADD` 指向三个 `P+0x169a0` 绝对候选，42 条 `ADRP+ADD` 仅指向 P1/P2/P3/ctx 基址，且集中于 `0x32e08xx`/`0x33275xx`/`0x33f5fxx`（对应 docs/246 event `0x17d1` 三处 `0x345aeec` 调用点 `0x32e0e70`/`0x3327a9c`/`0x33f6250`）。
- **C 结论（VERIFIED）**：事件 `0x17de` 路径**未发现 OS 接收端把 `P+0x169a0` 作为另一字段写回的证据**，因此**不能**据此把 `P=P2`（`0x4940588`）从 `INFERENCE` 升为 `VERIFIED`。结合 docs/257/246，`P=u64[ctx+0x3468]` 来自 event `0x17d1` 的 x2 参数，其三个静态发送点分别携带 P1/P2/P3；故 P 在静态上为三选一（`INFERENCE`），真机取值 `UNTESTED`。

## 5. 全局写命中汇总、负结果边界与证据等级

- **是否存在任何对 `0x4940588` 的写命中：否（0 命中，VERIFIED 于本轮全部有界窗口）**。A 的分支体与一级被调、B 的 1,328 个常量作者候选、C 的 `0x17de`→OS 接收链与全 OS 线性扫，均未命中写 `0x4940588`；A/B 中的「写 2」命中全部归于 Q 或无关全局（`0x45c6358`、`0x4d307b4`）。
- **「0 命中 ≠ 无写者」**：上述结论不构成全局无写者证明。边界：(1) 全程未建全局 CFG，B 的 496 例 `U` 与 A 的二级/三级被调（公共库指针写）未覆盖；(2) OS 接收原语 `0x4ff80` 位于本 OS 切片之外，LAZY/PARAM 切片与第一级回调表未加载；(3) Q/R 跨消息别名、未对齐写、DMA/硬件写、OS 内核态其它路径与运行时指针替换均未覆盖；(4) 未运行模拟器/真机，`P=P2` 仍 `INFERENCE`，事件 `0x17e6`/`0x17de` 真机触发与频率 `UNTESTED`。
- **证据等级总表**：A 字节与写者归属 `VERIFIED`；Q→P 跨消息别名 `INFERENCE`；B 编码扫描/分类/0 命中 `VERIFIED`；C 发射与 OS 接收拷贝字节 `VERIFIED`，OS 接收端未回写 P 字段限于已加载两切片 `VERIFIED`，`P=P2` `INFERENCE`，真机 `UNTESTED`。

## 6. 唯一下一步（STATIC ONLY，供总控决策）

在 docs/246 已闭合 `P = event 0x17d1 的 x2` 的前提下，**有界核对 `0x345aeec` 三处直接调用点 `0x32e0e70`（P1）、`0x3327a9c`（P2）、`0x33f6250`（P3）的上级触发条件/事件来源，判定运行时哪一路实际被选中**；只有先把 P 从「三选一 INFERENCE」收敛到具体指针，才对 `0x4940588` 的写者搜索具备确定目标。在此之前，不应继续在同一「写 2/4 到 `0x4940588`」方向上叠加无目标界定的扫描，也不得据此生成任何补丁或真机动作。

## 7. 本轮产物与纪律（VERIFIED）

脚本与原始输出目录：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r19_alias/`（均为本轮新建，未覆盖既有文件）：`r19_common.py`、`r19_sym.py`、`r19_a0_map.py`、`r19_a1_branches.py`、`r19_a2_callees.py`、`r19_a3_callee_prologues.py`、`r19_a4_symbolic.py`、`r19_a5_spotchecks.py`、`r19_b0_scan.py`（ superseded）、`r19_b1_backtrace.py`（+ `.out.txt`）、`r19_c1_event17de.py`、`r19_c2_dispatch.py`、`r19_c3_osrecv.py`、`r19_c4_os_sweep.py`、`r19_c5_os_refine.py`、`r19_c6_os_handler.py`（各附 `.out.txt`）。仅新增本文；未追加 116 证据表，未改 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`，未提交 GitHub。
