# 261 — AF 门控 `P+0x169a0` 事件 `0x17e6` 下游指针消费有界静态追踪（第 18 轮）

> 口径：**STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED**。只读字节与反汇编，未跑模拟器/未补丁/未打包/未触碰真机、真实 SD 卡、固件 DAT 原件或刷写路径，未提交/推送 GitHub。证据等级严格分 `VERIFIED`（静态字节 + 反汇编）、`INFERENCE`（静态指针链 + 运行时参数假设）、`UNTESTED`（真机未经证实）、`CITED`（引用既有文档）。
> 前置：`research-history/docs/259_AF_GATE_FIELD_WRITERS_STATIC_2026-12-29.md`（§3/§5/§6）与 `research-history/docs/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md`。

## 1. 输入哈希与工具链（VERIFIED）

| 项 | 值 |
|---|---|
| APP 二进制 | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，base `0x2CCA000`，14,843,904 B |
| APP SHA256 | `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` |
| OS 二进制 | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，base `0x1421000`，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` |
| LAZY 二进制 | base `0x4ff7000`（仅用于立即数噪声排除） |
| 工具链 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe`（3.13.17）+ Capstone 5.0.7，全 Python 只读 |
| 目标全局 | `P = u64[ctx+0x3468]`，`ctx = 0x4b13620`；`P+0x169a0`：P1=`0x4bb7e08`→`0x4cb0fa8`、P2=`0x4929be8`→`0x4940588`、P3=`0x47f5830`→`0x48ec1d0`；运行时 P 取值 `UNTESTED`，本文按 docs/259 §6 以 P2/`0x4940588` 为目标（INFERENCE） |
| 本轮脚本/原始输出 | `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r18_event17e6/`（19 个 `.py` + 对应 `.out.txt`，未覆盖 `r18_event17e6` 外已有文件） |

## 2. 有界扫描口径：起点、窗口上限、排除条件（VERIFIED）

| 类别 | 起点 / 窗口上限 | 说明 |
|---|---|---|
| 立即数 `0x17e6` 扫描 | APP/OS/LAZY 全段线性反汇编（skipdata）；仅 `mov/movz` 写寄存器与 `cmp` 数值匹配 | APP 精确 2 处：`0x34498d8`（发射）、`0x3448ab0`（分派）；APP/OS/LAZY 另 8 处 `udf #0x17e6`/`ldrsh` 等编码噪声已排除 |
| `[sp,#0x58]` 核对 | `0x3447abc..0x3447ebc`（0x400 B 上限，起点=spill 点，终止=完整发送函数体） | 只查 `ldr/str/ldp/stp/add/sub` 对 `[sp,#0x58]` 的直接访问与 reload 后作 store 基址 |
| 发送链 | `0x3447ab0..0x3447af4`（0x44 B）、`0x34498b0..0x34498e4`（0x34 B）、`0x344958c..0x34495ec`（0x60 B）；OS `0x17eecb8..0x17eed58`（0xA0 B）、`0x17eef00..0x17eef98`（0x98 B）、`0x17f20c8..0x17f2108`（0x40 B） | 均按函数边界截断，不做跨函数全局 CFG |
| 接收/分派 | `0x34494fc..0x344958c`（0x90 B）、`0x3449544..0x344958c`（0x48 B）、`0x34489fc..0x3448af0`（0xF4 B）；全 APP `bl #0x344e734` 交叉引用 | 全 APP 到 `0x344e734` 的直接 BL 仅 `0x3448ac0` 1 处 |
| 消费者本体 | `0x344e734..0x344fc8c`（0x1558 B，1366 条指令，符号追踪上限 1500 ins / 147 条 store） | 起点 `x20 = [x19] = P+0x169a0` 符号 `T`，栈 spill/load 与 callee-saved 传播；call 保守清 caller-saved |
| 一参被调 | `0x3449964`、`0x3449a90`、`0x3449bac`、`0x344aebc`、`0x344bbe0`、`0x344c064`，各 ≤0x600 B / ≤500 ins（单函数下个 prologue 截断） | 起点 `x0 = T`（即 `P+0x169a0`），仅查经 x0 派生基址的 store |
| 排除条件 | 不建全局 CFG；不追运行期 `blr [x19]` 回调；不追队列/DMA 传输与未对齐/硬件写；不追 Q（`[x19+8]`）或 R 跨消息别名；不把 `udf`/立即数编码噪声当事件号 | 负结果仅在以上窗口内成立 |

## 3. 发送链与 `[sp,#0x58]` 核对（VERIFIED）

### 3.1 `0x3447ab0..0x3447abc` 指针生成与 spill（VERIFIED）

| 地址 | 原始字节 | 反汇编 | 切片 SHA256 |
|---|---|---|---|
| `0x3447ab0` | `80365af9` | `ldr x0, [x20, #0x3468]` | `96583762b342e8bf19088d071386c5f477633443953a070686cd4030a93effe8`（`0x3447ab0..0x3447ac0`, 16 B） |
| `0x3447ab4` | `00584091` | `add x0, x0, #0x16, lsl #12` | 同上 |
| `0x3447ab8` | `00802691` | `add x0, x0, #0x9a0` | 同上 |
| `0x3447abc` | `e02f00f9` | `str x0, [sp, #0x58]` | 同上 |

### 3.2 `[sp,#0x58]` 在 `0x3447abc..0x3447ebc`（0x400 B，SHA256 `9ad09fbe0368881950fe3f00f8f59a622271cc298224f82debfee2d8503506dc`）的消费（VERIFIED）

- 直接 `[sp,#0x58]` 访问仅 **2 处写、0 处直接 reload**：`0x3447abc e02f00f9 str x0,[sp,#0x58]`（P+0x169a0）与 `0x3447b24 e02f00f9 str x0,[sp,#0x58]`（另一分支上不同派生指针 `...+0x16a74`）。`ldr x?,[sp,#0x58]` = **0 命中**；以 reload 寄存器作 store 基址 = **0 命中**。
- `0x3447ae0 e1630191 add x1, sp, #0x58`（SHA256 `540ed61e54a67b908fc42162cba0c1fe6044a738242a2757adccb28c87eb7ccb`，`0x3447ae0..0x3447af0`）→ `0x3447aec 71070094 bl #0x34498b0`，即 **按地址传栈槽、由被调以 `ldp` 复制指针值**，而非解引用写。

### 3.3 包装 `0x34498b0` 与发射 `0x344958c`（VERIFIED）

| 地址 | 原始字节 | 反汇编 | 切片 SHA256 |
|---|---|---|---|
| `0x34498b8` | `e00300f9` | `str x0, [sp, #0x10]`（x0=`0x3447280`，回调/事件 `0x17de` 发射函数） | `78bd53f8b422ef2602b0bd8c1316578bbae0f6211d08c82e6184524a49a97f3f`（`0x34498b0..0x34498e4`, 52 B） |
| `0x34498bc` | `e44340a9` | `ldp x4, x5, [x1]` → x4=`P+0x169a0`, x5=`Q` | 同上 |
| `0x34498c0` | `e4830092` | `stp x4, x5, [sp, #0x18]` | 同上 |
| `0x34498c4` | `e00340f9` | `ldr x0, [x1, #0x10]`（R） | 同上 |
| `0x34498c8` | `e00300f9` | `str x0, [sp, #0x28]` | 同上 |
| `0x34498d8` | `c0fc8252` | `mov w0, #0x17e6` | 同上 |
| `0x34498dc` | `33030094` | `bl #0x344958c` | 同上 |
| `0x344958c` | `fd7bbca9` | `stp x29, x30, [sp, #-0x40]!` | `65f43564159b7618a5c4293111c7d5c160909235ac582489ec1bb11636c4a2cf`（`0x344958c..0x34495ec`, 96 B）；`3a04832ecceff7c870143df81d59ba9f47e2296e331a3e4397fffc60aa480d9c`（`0x344958c..0x34495dc`, 80 B） |
| `0x34495ac` | `734e0211` | `add w19, w19, #0x93`（queue `0x93`/`0x94`） | 同上 |
| `0x34495b0` | `e0630079` | `strh w0, [sp, #0x30]`（事件号 `0x17e6`） | 同上 |
| `0x34495c0` | `f53700b9` | `str w21, [sp, #0x34]`（payload 长 `0x20`） | 同上 |
| `0x34495c4` | `f41f00f9` | `str x20, [sp, #0x38]`（payload 指针） | 同上 |
| `0x34495d0` | `ba958e97` | `bl #0x17eecb8` | 同上 |

**结论（VERIFIED）**：发送链仅把 `P+0x169a0` 作为 0x20 B payload 的 `[+8]` 数据复制到 IPC 消息，未见任何以该指针为基址的 store；OS `0x17eecb8..0x17eed58`（SHA256 `102457e68e94931305f08d2b8b770e6044f4fba5a47be370a98ff205a86b348e`）仅复制消息头并 `bl #0x17f20c8` 搬 payload。

## 4. 事件 `0x17e6` 接收/分派与消费者读命中（VERIFIED + INFERENCE）

### 4.1 APP/OS 接收与分派（VERIFIED）

| 地址 | 原始字节 | 反汇编 | 切片 SHA256 |
|---|---|---|---|
| `0x34494fc..0x3449544` | — | queue `0x93` 循环，`str x0,[sp,#0x38]`（dest obj=`0x4c8ff78`），`bl #0x17eeee8` 后 `x1=obj`, `w0=ldrh[sp,#0x30]`, `bl #0x34489fc` | `ec511b14c9bdf9ae5743ac293e729bc92f446d1dcf9b26ba0ca3355e5890ce31`（`0x34494fc..0x344958c`, 144 B） |
| `0x3449544..0x344958c` | — | queue `0x94` 循环，dest obj=`0x4a5ca70`，同上 | `db2e94d9413c1204dc6a7792251651b9b65bd550d861d98fcb93a73f47a42db9`（72 B） |
| `0x17eef88` | `21200091` | `add x1, x1, #8` | `09faf10494cd84307f84675ce5eb3980bcdd1e062337f781ff88d1671fbef809`（`0x17eef00..0x17eef98`, 152 B） |
| `0x17eef8c` | `800640f9` | `ldr x0, [x20, #8]`（dest=`0x4c8ff78`/`0x4a5ca70`） | 同上 |
| `0x17eef90` | `4e0c0094` | `bl #0x17f20c8`（memcpy 0x20 B payload → obj） | `10403f0a62c5359e33ad6a237affc9900060833064aaf25f13c46dcd7dcf37d6`（`0x17f20c8..0x17f2108`, 64 B） |
| `0x3448ab0` | `c0fc8252` | `mov w0, #0x17e6` | `35b085b4edacbd4d3b0d4fd1a70c784457bc519ebef23a162ea63f55e5c67006`（`0x3448ab0..0x3448ad0`, 32 B）；`4eac0a1a87f741047847c7c82b87dfe2d571e3a7bccf022ac6d9c4805c47bdc3`（`0x3448a80..0x3448b00`, 128 B） |
| `0x3448ab4` | `5f00006b` | `cmp w2, w0` | 同上 |
| `0x3448abc` | `60220091` | `add x0, x19, #8` → `x0 = &obj[+8]` = payload+8 的地址 | 同上 |
| `0x3448ac0` | `1d170094` | `bl #0x344e734` | 同上 |
| `0x3448ac4` | `600240f9` | `ldr x0, [x19]` → `0x3447280` | 同上 |
| `0x3448acc` | `00003fd6` | `blr x0`（运行期回调，静态不可解，见 §6） | 同上 |

### 4.2 消费者 `0x344e734` 读 `P+0x169a0` 并区分 2/3/5/4（VERIFIED 字节 / INFERENCE 运行时值）

| 地址 | 原始字节 | 反汇编 | 切片 SHA256 |
|---|---|---|---|
| `0x344e744` | `f30300aa` | `mov x19, x0`（`x0 = &obj[+8]`） | `ab8f509b9bca2831ea3d84849298093a6efda9466b345dc7d4ff9ac97d28887a`（`0x344e734..0x344e784`, 80 B）；`c46d0719e8a329813463fb97fb2e5600a9b88e57ce8b9847533e7fa83f9e6b5f`（`0x344e734..0x344e794`, 96 B） |
| `0x344e760` | `740240f9` | `ldr x20, [x19]` → `x20 = [obj+8] = payload+8 = P+0x169a0`（P2 = `0x4940588`，INFERENCE） | `42bdc75c219d899bd5fdf6d2356714a6550bbaa38327841be278dd08af86e816`（`0x344e760..0x344e788`, 40 B） |
| `0x344e764` | `800240b9` | `ldr w0, [x20]` → **读全局 u32 `0x4940588`** | 同上 |
| `0x344e768` | `1f080071` | `cmp w0, #2` → `b.eq #0x344e86c` | 同上 |
| `0x344e770` | `1f0c0071` | `cmp w0, #3` → `b.eq #0x344eacc` | 同上 |
| `0x344e778` | `1f140071` | `cmp w0, #5` → `b.eq #0x344eb44` | 同上 |
| `0x344e780` | `1f100071` | `cmp w0, #4` → `b.eq #0x344eb58` | 同上 |
| `0x344e78c` | `750640f9` | `ldr x21, [x19, #8]` → `x21 = [obj+0x10] = payload+0x10 = Q`（**非目标指针**） | `c46d0719e8a329813463fb97fb2e5600a9b88e57ce8b9847533e7fa83f9e6b5f` |
| `0x344f5f8` | `740240f9` | `ldr x20, [x19]` 尾部再加载目标指针；仅用于 `0x344f644 95a24039 ldrb w21,[x20,#0x28]` 与 `0x344f670 80a24039 ldrb w0,[x20,#0x28]` 读，**0 store** | `168f36b4956319b74f754e9bd86375ab0c2752257d19e00bb5c471bb2f8be82a`（`0x344f5f8..0x344f608`, 16 B） |

**新发现（VERIFIED 静态图 / INFERENCE 运行时值）**：`0x4940588` 不只见于 Fix1 `cmp w1,#2`（`0x344835c`，docs/257）与 caller2 `cmp w0,#4`（`0x3327828`/`0x332783c`），也由事件 `0x17e6` 消费者 `0x344e764` 读入并按 **2 / 3 / 5 / 4** 四值分派；即该函数是该全局字的状态消费端之一，而非已证写端。

## 5. 写者判定与关键假阳性排除（VERIFIED，窗口内）

| 检查 | 结果 | 等级 |
|---|---|---|
| `0x344e734..0x344fc8c`（0x1558 B，SHA256 `9fd3c7ad3fed60503f50baafe69022b4b775ac2091bdd9d6174b31294e568988`）中直接以 `x20`（`P+0x169a0`）为基址的 `str/strh/strb/stp` | **0** | VERIFIED |
| 同窗口符号别名追踪（1366 条指令 / 147 条 store，起点 `x20=T`，栈 spill/load 与 callee-saved 传播，上限 1500 ins）中经 `T` 派生地址的 store | **0** | VERIFIED（有界） |
| 6 个以 `x20` 为 `x0` 的被调（`0x3449964`/`0x3449a90`/`0x3449bac`/`0x344aebc`/`0x344bbe0`/`0x344c064`，各 ≤0x600 B / ≤500 ins，起点 `x0=T`）经 `x0` 派生地址的 store | **0** | VERIFIED（有界） |
| 发送链 `0x3447abc..0x3447ebc` 中 `[sp,#0x58]` reload 后作 store 基址 | **0** | VERIFIED |
| 事件 `0x17e6` 下游链路对 `0x4940588` 的间接写（尤其写值 `2` 或 `4`） | **0 命中（窗口内未证写者）** | VERIFIED（负结果，受 §6 边界限制） |

**关键假阳性排除（VERIFIED）**：
- `0x344e9ac 40008052 mov w0, #2`；`0x344e9b0 a00200b9 str w0, [x21]`（SHA256 `af70ae7f4d523191e9985792c0a80b60c300d142072e8433ddbf82d1c83a4bbb`，`0x344e9a8..0x344e9b8`, 16 B）：这是**写常量 2**，但基址 `x21 = [x19+8] = Q`（`u64[ctx+0x3478]` 侧），**不是 `0x4940588`**；不可归因于目标全局。
- `0x344e748 1f0800b9 str wzr,[x0,#8]`、`0x344e754 1f1400b9 str wzr,[x0,#0x14]`、`0x344e758 1f1800b9 str wzr,[x0,#0x18]`（`x0=[x19+8]=Q`，SHA256 `c46d0719...`）；`0x344e888`（SHA256 `3385367351ffc142e5d67c4e73c4202ca9eab68f2dc6f1b402fce2ec7366d923`，`0x344e884..0x344e894`）；`0x344ea44 bf0200b9 str wzr,[x21]`（`cf29e363c96005641866a65e7ef6686136f827b30f75cf4f3096add83eec1f1b`）；`0x344eb28 000100b9 str w0,[x8]`（`b394bcd2848949e85b82ef6a29b994324e30ef8a3148851f4d7363df1a9ddb40`，`x8=Q`）；`0x344edec a20200b9 str w2,[x21]`（`e8d2e7eff5348c0d5649900b34a3377bb806c578b59dac8b9fa009a3439edb54`）：均写 Q 或 Q 派生数组，非目标。
- `0x344eee54` / `0x344eee7c` 的 `mov w1,#3` / `mov w1,#4` + `str w1,[x0,#0x7b4]` 写全局 `0x4d307b4`（docs/259 已排除），非 `0x4940588`。

## 6. 负结果边界与证据等级（显式声明）

**0 命中 ≠ 无写者。** 本轮结论仅为「在上述有界事件 `0x17e6` 下游路径内，未发现对 `0x4940588` 的间接写（含写值 2/4）」，不构成全局无写者证明。明确边界：
1. 未建全局 CFG；未追除 6 个一参被调外的二级/三级被调（如 `0x185c890`、`0x17bac60`、`0x190b780`、`0x337b42c`、`0x3380c98` 等公共库内可能的二级指针写）。
2. `0x3448ac4 ldr x0,[x19]; 0x3448acc blr x0` 为运行期回调（静态指向 payload+0 = `0x3447280` 属 INFERENCE），其运行期可替换目标 `UNTESTED`。
3. Q=`[x19+8]` / R=`[x19+0x10]` 与 P 的跨消息别名关系、PARAM 切片、未对齐写、DMA/硬件写、OS 内核态写入均未覆盖；P=P2（⇒`0x4940588`）仅为静态三候选之一（INFERENCE），真机 P 实际值 `UNTESTED`。
4. 未启动模拟器、未上机、未验证事件 `0x17e6` 是否真机触发或触发频率；所有运行时状态判断 `UNTESTED`。

**docs/259 §6 唯一下一步的处置**：该步「有界追事件 `0x17e6`/`0x34498b0`→`0x344958c` 下游指针消费，确认是否存在把 2/4 写入 `P+0x169a0` 的间接写者」**已按所定义界穷尽且为负结果**，因此**不再存在同一方向上的唯一下一步**。

**替代有界方向（供总控选择，均 STATIC ONLY）**：
- 方向 A（延续同族）：对 `0x344e734` 的 4 条状态分支体（`0x344e86c`、`0x344eacc`、`0x344eb44`、`0x344eb58`）及其一级被调做「Q/R/P 三候选指针别名 + 写值 2/4」有界符号追踪，判定 `0x4940588` 是否经 Q 侧间接写。
- 方向 B（作者侧反向）：从已证 `mov w0,#2`/`mov w0,#4` 且目标寄存器为写指令源操作数的 APP 指令集合出发，按 ≤2 级基址寄存器定义回溯是否可解析到 `u64[ctx+0x3468]+0x169a0`（严格有界，不建全局 CFG）。
- 方向 C（跨消息）：有界核对 `0x3447280`（事件 `0x17de` 发射）→ 其 OS 接收端是否把 `P+0x169a0` 作为另一字段写回，验证 P 的运行时来源 `INFERENCE→VERIFIED`。

## 7. 本轮产物与纪律（VERIFIED）

新增本文并追加 `research-history/docs/116_EVIDENCE_LEDGER_2026-12-23.md` 对应证据行；脚本与原始输出见 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r18_event17e6/`。未改 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、固件/DAT 原件或 GitHub 仓库；无模拟器和真机操作。
