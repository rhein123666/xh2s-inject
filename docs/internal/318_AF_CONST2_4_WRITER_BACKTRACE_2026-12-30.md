# 318 · APP 常量 2/4 写者 ≤2 级基址回溯与 `0x4940588` AF 归属判定（v7.30，STATIC ONLY，2026-12-30）

> **纪律与分级**：仅 host 只读静态字节 + Capstone 5.0.7 反汇编；**STATIC ONLY / X-H2S v7.30**，**真机 NOT TESTED**。不跑模拟器、不补丁/打包/写 SD、不触真机或固件 DAT 原件、不改旧文档/`116`/状态文件、不提交或推送 GitHub。证据分级：`VERIFIED`（静态字节/反汇编）、`CONFLICT`（与既有负结果冲突的命中，本轮为 0）、`UNTESTED`（有界未覆盖/业务语义）。用户优先级 AF/追焦，但**不为迎合优先级强行命名状态机**。
> **承接**：`docs/316_AF_EVENT17E6_POINTER_CONSUMPTION_2026-12-30.md` §6 方向 A 与 `docs/259_AF_GATE_FIELD_WRITERS_STATIC_2026-12-29.md` §5–§6 基线。

## 1. 基线、工具链与产物（VERIFIED）

- 基线：`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`；VA == 文件偏移，只读。APP 切片 `0x2cca000..0x3af2000`（14,843,904 B）SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`，与 `docs/257`/`259` 的 `stream-00840274_app.bin` 字节完全一致。
- Python `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。
- 新增脚本/输出目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r33_af_const_writers/`：`r33_const_writer_backtrace.py`（主扫描，含 `--control` 正对照）、`r33_const_writer_backtrace.out.txt`、`r33_run.log`、`r33_consumer_alias.py` / `.out.txt`、`r33_probe_consumer.py`、`probe.py`。

## 2. 有界搜索范围与口径（VERIFIED）

| 项 | 口径与实测 |
|---|---|
| 范围 | APP 全段 `0x2cca000..0x3af2000`，14,496 个 `<=0x400 B` 线性解码块，3,710,976 条指令；不含 OS/LAZY/PARAM 切片 |
| 常量 2/4 源 | `mov`/`movz`/`orr wzr,#imm`/`add wzr,#imm` 与 PC 相对字面量加载值 ∈ {2,4}；实测 **19,005** 条定义；基本块内常量传播（分支/调用清表）+ 寄存器拷贝 |
| store 候选 | 全段 **240,070** 条 store 中源寄存器带常量 2/4 者 **4,045** 条（`str/strh/strb/stp/stur` 等） |
| ≤2 级基址回溯 | 每候选取 `<=0x400 B` 反向窗口；第 1 级为 store 基址寄存器的直接定义（同寄存器 `add/sub` 常量链折叠，含 `lsl #12`），第 2 级为该源寄存器/锚点的上一次定义（`adrp` 绝对锚点或 `ldr Xd,[Xk,#0x3468]` 的 P 装载）；`ret/svc/br/eret` 停，调用处仅对 caller-saved x0–x18 停（AAPCS64 callee-saved 可穿越） |
| 目标判据 | `MATCH_ABS`：绝对地址 == `0x4940588`（=`0x49297c0+0x169a0`）；`MATCH_P_169A0`：`P=u64[ctx+0x3468]`、`ctx=0x4b13620` 且偏移合计 == `0x169a0` |
| 显式排除 | **不建全局 CFG**，不做全镜像无界指针传播；不含索引 store 的全域枚举、跨消息 Q/R/P 别名、运行期回调 `blr` 目标、OS/DMA/硬件写、未对齐/部分宽度隐式别名 |

**正对照校准（VERIFIED）**：为排除「检测器失效导致 0 命中」，`--control` 对两条已知链运行同一回溯器：`0x3327828 00c86db9 ldr w0,[x0,#0x2dc8]` 基址链（`0x3327824 60524091 add x0,x19,#0x14,lsl #12` → `0x3327758 73021f91 add x19,x19,#0x7c0` → `0x3327754 13b000d0 adrp x19,#0x4929000`）返回 `MATCH_ABS=0x4940588`（切片 `0x3327824..0x332782c`，8 B，SHA `72bcb512c9ae72d7d61f97dc7673ad848e2a17a9d019a33b40f7a1b423f72d51`；上下文 `0x3327750..0x332783c`，0x8c B，SHA `ea10796d712283bdf4509c0d2aac68ea4e6fab6a67eb25859aa1fa51f4f9eaae`）；在 `0x3447ab8 00802691 add x0,x0,#0x9a0` 后虚拟 store `[x0,#0]` 的链返回 `MATCH_P_169A0=0x169a0`（切片 `0x3447ab0..0x3447ac0`，16 B，SHA `96583762b342e8bf19088d071386c5f477633443953a070686cd4030a93effe8`）。检测器对两类目标均有效。

## 3. 方向 A 结果：有界 0 命中（VERIFIED）

4,045 条候选的回溯分布：`ABS_OTHER=2625`（解析为其他绝对地址）、`UNRESOLVED_NO_DEF=1199`、`UNRESOLVED_LOAD=61`、`UNRESOLVED_OTHER=154`、`UNRESOLVED_STACK=2`、`UNRESOLVED_DEPTH=4`；**`MATCH_ABS=0`、`MATCH_P_169A0=0`、`CONFLICT=0`**。最接近目标的已解析绝对地址为 `0x3304668` 写入 `0x4928510`（差 `0x18078`），其余均相距 ≥`0x11b1b0`。

**结论：在本轮定义的有界口径内，未找到向 `0x4940588` 写入常量 2 或 4 的 APP 指令；有界 0 命中 ≠ 不存在。**

## 4. `0x344e734` 四分支体内 Q/R/P/T 别名复核（VERIFIED）

消费者 `0x344e734..0x344fc8c`（`0x1558 B`，SHA `9fd3c7ad3fed60503f50baafe69022b4b775ac2091bdd9d6174b31294e568988`）分 6 个 `<=0x400 B` 块共 1,366 条指令；入口 `0x344e760 740240f9 ldr x20,[x19]` ⇒ `x20=T=P+0x169a0`（切片 `0x344e734..0x344e774`，0x40 B，SHA `213994542778ebbd173cd09db9120bb78ba05493f9dd7be4f07c71516e3256c9`），`0x344e78c 750640f9 ldr x21,[x19,#8]` ⇒ `x21=Q`。6 块内以 `x20` 为基址的 store **0 条**；常量 2/4 直接接 store 的 5 组全部落到非 T 对象：

| VA / 原始字节 | 指令 | 目标与判定 | 切片 SHA256 |
|---|---|---|---|
| `0x344e9ac 40008052` / `0x344e9b0 a00200b9` | `mov w0,#2` / `str w0,[x21]` | `x21=Q`，**非** `0x4940588`；`0x344e9a8..0x344e9b8` SHA `af70ae7f4d523191e9985792c0a80b60c300d142072e8433ddbf82d1c83a4bbb`（docs/316 已记） | `0x344e9b0..0x344e9f0`（0x40 B）`f23127d81a3499b8f2d8075e05442651f3630b0e123bf767b58b1d82e9a99741` |
| `0x344ee7c 81008052` / `0x344ee80 01b407b9` | `mov w1,#4` / `str w1,[x0,#0x7b4]` | `x0=adrp #0x4d30000` ⇒ `0x4d307b4`，**非**目标（docs/316 已记） | `0x344ee80..0x344eec0`（0x40 B）`377fcbcdf59ea124efddef64742dfeab4a5250c79fac200138c11f5d25212433` |
| `0x344f90c 47008052` / `0x344f910 470800b9` | `mov w7,#2` / `str w7,[x2,#8]` | `x2` 为局部对象指针，非 `x20/T`；≤2 级内未解析到 P+`0x169a0`（`UNTESTED` 别名） | `0x344f910..0x344f950`（0x40 B）`5f28364db13ff460ded44f16361b2748401147c68b84f641c69b8be7bbca7af6` |
| `0x344fa68 40008052` / `0x344fa6c 401000b9` | `mov w0,#2` / `str w0,[x2,#0x10]` | 同上，非 `x20/T` | `0x344fa6c..0x344faac`（0x40 B）`b1789aa364d0c5fef3f87d49fe7c3eb078a6319dd72406b4ca0d0616c6f7bc4f` |
| `0x344fa68 40008052` / `0x344fa70 401400b9` | `mov w0,#2` / `str w0,[x2,#0x14]` | 同上，非 `x20/T` | `0x344fa70..0x344fab0`（0x40 B）`f0208bf56d5f90e1c33230cb03256f59e956837950fe98466b8c6c0ea763fed6` |

## 5. AF/追焦归属判定与负结果边界

| 命题 | 等级 | 依据 |
|---|---|---|
| 上述有界集合内无 `0x4940588` 的常量 2/4 直接写者；四分支体无经 `T=P+0x169a0` 的写 | **VERIFIED（有界 0 命中）** | §3–§4，正对照已校准 |
| `0x4940588` 的 2/4 值属于 AF/追焦状态机 | **UNTESTED / 未证实** | 无作者侧直接字节证据；`docs/254` 记 `mov w0,#2` 为通用成功码；`docs/316` §4 未闭合 |

**结论：AF 归属未闭合，门禁（AF 补丁冻结 / 禁止刷写建议 / 真机 NOT TESTED）不变。** 有界 0 命中 ≠ 不存在：未覆盖 OS/DMA/硬件写、索引 store 全域枚举、跨函数指针 spill 与运行期 `blr` 回调目标、未对齐/部分宽度别名、以及需要先经算术/查表得到 2/4 的写者；`P=P2` 运行时取值仍为 `INFERENCE`。

## 6. 唯一下一步（仅静态、有界）

将常量 2/4 源扩展到「由 `mov w0,#2/#4` 经同基本块算术/查表/寄存器合并后写入」并纳入索引 store `[Xn,Xm,{shift}]` 的有界枚举（仍 `<=0x400 B` 窗口、不建全局 CFG），同时覆盖 OS/LAZY 切片中与 `ctx+0x3468` 相邻的初始化流；在找到直接写者及其业务锚点前，AF 名称与补丁操作继续冻结。

## 7. 本轮产物与纪律

新增本文；脚本与原始输出存于 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r33_af_const_writers/`。未改 `docs/116`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、旧文档、固件/DAT 原件或 GitHub 仓库；无模拟器、无补丁/打包/SD/真机操作。
