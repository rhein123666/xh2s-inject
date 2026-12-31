# 334 · event 0x17d1 三处提交者 payload 第 3 qword 反向追查与 P2/0x4940588 证达判定（v7.30，STATIC ONLY，2026-12-31）

> **纪律与分级**：仅 host 只读静态字节 + Capstone 5.0.7 反汇编；**STATIC ONLY / X-H2S v7.30**，**真机 NOT TESTED**。每解码窗 ≤0x400 B，≤2 级局部别名回溯，不建全局 CFG；不跑模拟器、不补丁/打包/写 SD、不触真机或固件 DAT 原件、不改旧文档/`116`/状态文件、不提交或推送 GitHub、不生成图片。证据分级：`VERIFIED`（静态字节/反汇编/算术）、`CONFLICT`（与既有负结果冲突的命中）、`UNTESTED`（有界未覆盖/运行期/业务归属）。**有界 0 命中 ≠ 运行期不存在**；严禁命名 `0x4940588` 为 AF/追焦状态机。
> **承接**：`docs/330_AF_CTX_P_SLOT_ORIGIN_2026-12-31.md` §6–§7（唯一下一步）、`docs/246_AF_FIX1_EVENT_17D1_WRITER_CHAIN_2026-12-29.md` §2–§3、`docs/247_AF_FIX1_CALLER_CFG_CORRECTION_AND_PARENTS_2026-12-29.md`。

## 1. 基线、工具链与产物（VERIFIED）

- 基线：`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`；VA == 文件偏移，只读。
- Python `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。
- 新增脚本/输出目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r37_af_payload/`：`r37_windows.py` / `.out.txt`、`r37_windows2.py` / `.out.txt`、`r37_xrefs.py` / `.out.txt`、`r37_ea_scan.py` / `.out.txt`。

## 2. 提交者集合复核（VERIFIED，有界直接分支）

- APP `0x2cca000..0x3af2000` 按 ≤0x400 B 分窗（14,496 窗），4 B 对齐解码 B/BL 立即数目标 = 发送 wrapper `0x345aeec`：仅 **3 条 BL、0 条 B、0 条 8 B 对齐 qword 字面量**，与 `docs/246` §2.2 一致；不排除间接跳转/运行时表调用（UNTESTED）。
  - `0x32e0e70 1fe80594 bl #0x345aeec`（窗 `0x32e0c00..0x32e1000`，SHA256 `676e64641a7670910f258e425472495a997d176eccad6c1bebe7e3feb143f375`）
  - `0x3327a9c 14cd0494 bl #0x345aeec`（窗 `0x3327800..0x3327c00`，SHA256 `55a58509c66f57cc8463804008aad44ed09470b5e8c73ffbf6beaf29fe53c358`）
  - `0x33f6250 27930194 bl #0x345aeec`（窗 `0x33f6000..0x33f6400`，SHA256 `7ce03c04952dbdc794341465515cd5cfd5641e301a5e587f3f62c54725333203`）
- 发送 wrapper `0x345aeec`（窗 `0x345aec0..0x345af60`，0xa0 B，SHA256 `d441940ffb2d67cb1863d1fa1d4256c1a96793461b6d9cc567f3953b7568b602`）：`0x345aef4 e00b00f9 str x0,[sp,#0x10]`、`0x345aef8 e10f00f9 str x1,[sp,#0x18]`、**`0x345aefc e21300f9 str x2,[sp,#0x20]`**、`0x345af00..0x345af08` 存 x3..x5 至 `sp+0x28..0x38`；`0x345af0c 20fa8252 mov w0,#0x17d1` + `0x345af10 e0830079 strh w0,[sp,#0x40]`；`0x345af20 e00f0139 strb w0,[sp,#0x43]`（0x65）；`0x345af24 00068052 mov w0,#0x30` + `0x345af28 e04700b9 str w0,[sp,#0x44]`；`0x345af2c e0430091 add x0,sp,#0x10` + `0x345af30 e02700f9 str x0,[sp,#0x48]`；`0x345af3c 5f4f8e97 bl #0x17eecb8`。⇒ **payload 第 3 qword = 提交者 `x2`，位于 `sp+0x20` = payload+0x10（VERIFIED）**。

## 3. 三处提交者第 3 qword 实参（VERIFIED 静态字面量形成）

| 调用点 | 所在函数入口 | x2 形成指令（原始字节） | x2 值 | 局部窗 SHA256 |
|---|---|---|---:|---|
| `0x32e0e70` | `0x32e0a5c` | `0x32e0e58 a2c600f0 adrp x2,#0x4bb7000`；`0x32e0e5c 42203891 add x2,x2,#0xe08` | `0x4bb7e08` | `0x32e0e20..0x32e0ea0` (0x80 B) `a4a519a521fa53fed4f08fe49c77ee7d40ca17e02faad0144e383e8a3b59f717` |
| `0x3327a9c` | `0x33275b8` | **`0x3327a84 02b000d0 adrp x2,#0x4929000`；`0x3327a88 42a02f91 add x2,x2,#0xbe8`** | **`0x4929be8`（= P2）** | `0x3327a40..0x3327ac0` (0x80 B) `d1ce4d9e552edde5dd7c5d04e047f19d71174ee0fa6123d326733060b64cbffa` |
| `0x33f6250` | `0x33f5e24` | `0x33f6238 e29f00f0 adrp x2,#0x47f5000`；`0x33f623c 42c02091 add x2,x2,#0x830` | `0x47f5830` | `0x33f6100..0x33f6290` (0x190 B) `48e1e2cb89f40eea9ee189dee0be66de5fb6b36627073ee63e7f8ac0519acd07` |

- 三个 x2 均在调用前由同窗纯静态 `adrp+add` 形成，无 `bl`  intervening 覆写（VERIFIED）；调用者函数入口沿用 `docs/246` 经 `docs/247` 订正的结果。
- 算术关系（VERIFIED）：`0x49297c0 + 0x428 = 0x4929be8`（P2 形成关系，与 `docs/330` §4 一致）；**`0x4929be8 + 0x169a0 = 0x4940588`**；`0x4b13630 - 0x4929be8 = 0x1e9a48`；`0x4940588 - 0x4b13630 = -0x1d30a8`。三处 x2（及全部六槽实参）**均不等于 `0x4940588`**。

## 4. 第 3 qword → `u64[0x4b13630]` → P 的有界闭合（VERIFIED 指令流 / INFERRED memcpy）

- OS 发送 `0x17eecb8`（窗 `0x17eed00..0x17eedf0`，0xf0 B，SHA256 `898d1e6914dbd1465c2c75fc1665fb4e6b6b7d46fbfd0b64c6e7faa342acdbbe`）：`0x17eed3c 820640b9 ldr w2,[x20,#4]`、`0x17eed44 22050035 cbnz w2,#0x17eede8`、`0x17eede8 810640f9 ldr x1,[x20,#8]`（= wrapper `sp+0x10`）、`0x17eedec 00200091 add x0,x0,#0x8`、`0x17eedf0 b60c0094 bl #0x17f20c8`。
- Handler `0x3447c48` 预置目的：`0x3447c68 f35700f9 str x19,[sp,#0xa8]`（`x19=0x4b13620`，`0x3447c78/0x3447c7c`，窗 `0x3447c00..0x3448000` 0x400 B，SHA256 `70efb9ac253ab9a01e4e02fd262a9c27979251b4cb95211dee32937abc651b93`）；`0x3447ff0 e1830291 add x1,sp,#0xa0`、`0x3447ff4 e003162a mov w0,w22`、`0x3447ff8 bc9b8e97 bl #0x17eeee8`（窗 `0x3447fdc..0x3448008`，0x2c B，SHA256 `0163ce14a119747f981369b3e994401080378da032388627cdcf67ff005d097a`）。
- OS 接收 `0x17eeee8`（窗 `0x17eedc0..0x17eefc0`，0x200 B，SHA256 `c417febdc72cb970f614f068a167ea9dab41fca8ffcdfe60597dc01488970ca4`）：`0x17eef38 220440b9 ldr w2,[x1,#4]`、`0x17eef40 42020035 cbnz w2,#0x17eef88`、`0x17eef88 21200091 add x1,x1,#0x8`、`0x17eef8c 800640f9 ldr x0,[x20,#8]`（= `0x4b13620`）、`0x17eef90 4e0c0094 bl #0x17f20c8`。
- OS 复制 helper `0x17f20c8`（窗 `0x17f2080..0x17f2190`，0x110 B，SHA256 `14bc256ae1acaeccdf683b43d09b7831e60aa1f26c405b3de80db31d9e53c1b8`）：`0x17f20f4 24686338 ldrb w4,[x1,x3]` / `0x17f20f8 04682338 strb w4,[x0,x3]` 及 `0x17f2148 247862f8 ldr x4,[x1,x2]` / `0x17f214c 047822f8 str x4,[x0,x2]`（memcpy 语义 **INFERRED**，字节/指令方向 VERIFIED）。⇒ payload+0x10 落到 `ctx+0x10 = 0x4b13630`。
- Handler event `0x17d1` 分支 `0x3447cdc`（同 `0x3447c00..0x3448000` 窗）：`0x3447cec 620e41a9 ldp x2,x3,[x19,#0x10]`、`0x3447cf0 028f06a9 stp x2,x3,[x24,#0x68]`（`x24=0x4b16a20` ⇒ EA `0x4b16a88 = ctx+0x3468`，即 `P`）；`0x3447cfc 600a40f9 ldr x0,[x19,#0x10]`、`0x3447d00 000440b9 ldr w0,[x0,#4]`（`0x3447d04/0x3447d08/0x3447d30` 比较 0/7/4/5，不据此命名业务）。**若被消费的是 caller2 的消息，则 `P = 0x4929be8 = P2`，且 `P + 0x169a0 = 0x4940588`（VERIFIED 数据流边 + 算术）**。

## 5. `0x4940588` 直接证达与上下文旁证（有界口径）

- 三处提交者 x0..x5 六槽实参中 `0x4940588` **0 命中**；APP 14,496 个 ≤0x400 B 窗内 8 B 对齐 qword 字面量 `0x4929be8` / `0x4940588` / `0x4b13630` / `0x4b13620` 均 **0 命中**；静态数据 `u64[0x4929be8]=u64[0x4940588]=u64[0x4b13630]=0`（VERIFIED 有界，非运行期结论）。
- APP 局部 ≤2 级 `adrp/add`+访存位移扫描（14,496 窗、2,594,286 条指令，不含移位立即数与跨指令双段相加）：EA=`0x4929be8` 2 条 32 位读（`0x3325bec 00e84bb9`、`0x3325fa4 00e84bb9`，窗 SHA256 分别 `3a0a54ce793151731201fa1c8710b2ae79a11fbcccd44792bd63b43a4715b173` / `c48b1035d4899c0cc0e09138dabb2aa100dc25b3d50a3020b78b3ef7190cd16a`，均把 `u32[0x4929be8]` 当条件位使用）；EA=`0x4940588` 该简化口径 0 命中。
- **正对照（VERIFIED，修正该简化口径的 0 命中）**：窗 `0x3327740..0x33278c0`（0x180 B，SHA256 `7eb26f921125ec0ef78040e41361b743ef71a4b0fe07d0770ec70a4def97a545`，属 caller2 所在函数 `0x33275b8`）：`0x3327754 13b000d0 adrp x19,#0x4929000` + `0x3327758 73021f91 add x19,x19,#0x7c0` ⇒ `x19=0x49297c0`；`0x3327824 60524091 add x0,x19,#0x14,lsl #12` ⇒ `0x493d7c0`；`0x3327828 00c86db9 ldr w0,[x0,#0x2dc8]` 的 EA = `0x4940588`。即同函数既直接读 `0x4940588`（u32），又提交 `x2=0x4929be8`；但 `P+0x169a0` 是否被静态解引用仍 **UNTESTED**（`docs/330` §5 全镜像扩展常量 2/4 写 `0x4940588`/`P+0x169a0` 为有界 0 命中）；**已作废/限定（docs/335 §3 CONFLICT）：P+0x169a0 在事件 0x17dd 分支有精确 u32 静态读，但不在 0x17d1 的 0/4/5/7 直接分支体内且运行期未证达**。

## 6. 判定与门禁

| 命题 | 等级 | 依据 |
|---|---|---|
| event `0x17d1` 直接 BL 提交者恰 3 处，第 3 qword 分别为 `0x4bb7e08` / `0x4929be8` / `0x47f5830` | **VERIFIED** | §2–§3，14,496 窗直接分支 + 局部 `adrp/add` |
| caller2 `0x3327a9c` 的 `x2=0x4929be8`(=P2) 经 wrapper/OS 复制/handler 写到 `P` 槽的完整静态数据流边 | **VERIFIED（字节/指令/算术）/ INFERRED（memcpy 语义）** | §3–§4；**条件可达**，三处提交者取值互斥，运行期哪条消息被消费 UNTESTED |
| 三处提交者直接或经 `P+0x169a0` 静态给出 `P=0x4940588` | **有界 0 命中 / NOT PROVEN** | §3、§5：六槽无 `0x4940588`，无 `P+0x169a0` 静态解引用证据；有界 0 ≠ 运行期不存在；**已作废/限定（docs/335 §3 CONFLICT）：P+0x169a0 在事件 0x17dd 分支有精确 u32 静态读，但不在 0x17d1 的 0/4/5/7 直接分支体内且运行期未证达** |
| `0x4940588` 的 AF/追焦状态机归属、`P=P2` 的全局唯一性 | **UNTESTED / INFERENCE** | §5 正对照仅证 u32 读与同函数共现；不命名、不据此补丁 |

**结论：本轮把 `ctx+0x10` 第 3 qword 的静态实参来源闭合到 3 处提交者，并 VERIFIED 证明其中 caller2 的 `0x4929be8`（P2，且 `P2+0x169a0=0x4940588`）具备到达 `P` 的完整有界数据流边；但 P 在 3 个候选值间非唯一，直接证达 `0x4940588` 有界 0 命中；**已作废/限定（docs/335 §3 CONFLICT）：P+0x169a0 在事件 0x17dd 分支有精确 u32 静态读，但不在 0x17d1 的 0/4/5/7 直接分支体内且运行期未证达**。AF 归属未证，门禁（AF 补丁冻结 / 禁止刷写建议 / 真机 NOT TESTED）不变。**

## 7. 唯一下一步（仅静态、有界）

在 `<=0x400 B` 窗、≤2 级别名口径下，追 caller2 函数 `0x33275b8` 中 `0x3327828`（读 `0x4940588`）与 `0x3327a9c`（提交 `x2=0x4929be8`）的前置条件与后续分支关系，并查 `0x3447d00 ldr w0,[P+4]` 在 0/4/5/7 各分支中是否存在以 `P+0x169a0` 为基址的静态访问；在直接业务锚点被证前继续冻结 AF 命名与补丁操作。

## 8. 本轮产物与纪律

新增本文；脚本与原始输出存于 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r37_af_payload/`。未改 `docs/116`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、旧文档、固件/DAT 原件或 GitHub 仓库；无模拟器、无补丁/打包/SD/真机操作、无图片生成。
