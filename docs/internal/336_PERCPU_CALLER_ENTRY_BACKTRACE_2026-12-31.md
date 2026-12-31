# 336 · 每 CPU 对象槽四条运行期入口的跨调用一层回溯（STATIC ONLY）

> **口径与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`；只读静态字节 + Capstone 5.0.7 定长反汇编与 ≤`0x400 B` 短窗；不跑模拟器、不补丁/打包/触真机或原件、不改旧文档/116/状态文件、不提交或推送 GitHub、不生成图片、不命名业务语义、不强行闭合。判定：`VERIFIED` / `CONFLICT` / `UNTESTED`。有界 0 命中 ≠ 运行期不存在。

| 项 | 内容 |
|---|---|
| 承接 | `docs/333` §6 唯一下一步：`0x44eac`（`0x44e9c bl 0x45c70` 后 `x1` 来源）、`0x473d0` 的 `x3`、`0x46588/0x465c0` 的 `x19` 跨调用一层入口回溯，确认是否可能引入 `0x81000` |
| 基线 | `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`（复核一致，`VA==文件偏移`） |
| 工具与产物 | Python 3.13 + Capstone 5.0.7；`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r38_percpu_callers/`（`s0_windows.py/.out.txt`、`s1_entries.py/.out.txt`、`s2_callers.py/.out.txt`、`s3_caller_x0.py/.out.txt`、`s4_verify.py/.out.txt`）。本文件新建，创建前已核对同名不存在 |

窗口记法 `[lo..hi)`；`INSN @VA` 后为该指令 4 B 原始字节；SHA256 为对应 ≤`0x400 B` 窗内容。下表 `S1..S11` 为全文引用的窗 SHA 速查，正文逐条同时给出窗号与 SHA。

| 窗号 | 范围 | 大小 | SHA256 |
|---|---|---|---|
| S1 | `[0x44d40..0x450c0)` | `0x380` | `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` |
| S2 | `[0x45c40..0x45e40)` | `0x200` | `114976a9d3fb5089b900d8e8a684dea3f86faf57a654df53516076ad7afc6b3c` |
| S3 | `[0x47180..0x47500)` | `0x380` | `8e2f73eafaba25cb5cb29e78295f77cd894c0b48458b7ea2666dd89d8408f005` |
| S4 | `[0x46200..0x46400)` | `0x200` | `489f3d10868913c8c4186b247e828095fd850b40efe4a9f0a8c75a9a43869b7d` |
| S5 | `[0x46440..0x467c0)` | `0x380` | `5f22d8eb9859332c138e36a93046baecde8158d066c6c5f7eea82b422f1e30b7` |
| S6 | `[0x44ef0..0x45050)` | `0x160` | `bb1146a5d5f3714065e22eec0d70c4d86eeb1d5e9a49968f8627e01469b22dd3` |
| S7 | `[0x45cc0..0x45d00)` | `0x40` | `3ab6ec27179261cfc178a27fed7e15aed045d08d7c4ca1f3d409974caaeb6b46` |
| S8 | `[0x47a80..0x47b80)` | `0x100` | `7ecfa7751cadf7064e3100f3e48bd0021684af593f08ca7eb5d9ed41709566c2` |
| S9 | `[0x46400..0x46580)` | `0x180` | `37aff19e142d9211df1cac2eb69e69cf5f113351c7b47fb685c26dcb9dfe2997` |
| S10 | `[0x47280..0x47600)` | `0x380` | `02b92c37612c3390fd5654875a1f28632371f50f49688c05ae813562e7458e74`（复核 `docs/333` 同窗） |
| S11 | `[0x46480..0x46800)` | `0x380` | `b834febdcf943b4439981f2f26616e013db0274385f6d1ad2848b38688391164` |

## §1 `0x44eac` 的 `x1`：路径修正与一层回溯

**R10-1 路径前提修正（CONFLICT，针对 `docs/333` §1 / §6）**：`docs/333` 将 `0x44eac` 前 `x1` 不可闭合归因于 `0x44e9c bl #0x45c70` 破坏调用方保存寄存器。实际有界反汇编显示 `0x44e9c bl #0x45c70` 的后继为 `0x44ea0 b #0x45004` → `0x45004 ldp x19,x20,[sp,#0x10]` → `0x45010 ret`，**该调用路径不到达 `0x44eac`**；`0x44eac` 的唯一入边来自 `0x44e2c b.eq #0x44ea4`。此外，被调函数 `0x45c70` 中 `0x45c74 ldr x1, #0x45ce0` 的 64 位字面量在 `0x45ce0` 为 `78f4050000000000` = `0x5f478`（`0x45ce8` 为 `50f4050000000000` = `0x5f450`），亦非 `0x81000`；`0x45c70` 以 `0x45cd4 msr daif, x0` + `0x45cd8 ret` 返回，不向调用方回写 `x1`。

**R10-2 `x1` 一层入口回溯（VERIFIED：运行期对象链；UNTESTED：运行期身份）**：到 `0x44eac` 的 `x1 = [x19, #0x30]`，由 `0x44e24` 载出；`x19 = [0x5f458 + w0*8]`，由 `0x44dec/0x44df0` 数值 `ADRP(0x5f000)+0x458`、`0x44df4 ldr x19,[x1,x0,lsl#3]` 得来，其中 `w0` 来自 `0x44de0 bl #0x45618` 的运行期返回值；写槽下标 `w20` 来自 `0x44e08 ldr w20,[x19,#0x48]`。对照 `0x44e14 ldr x0,[x1,w20,uxtw #3]`（`x1=0x5e3a0`）与 `0x44e28 cmp x19,x0` / `0x44e2c b.eq #0x44ea4`，该分支仅在 `x19 == [0x5e3a0+w20*8]` 时成立。静态可见的 `[obj+0x30]` 写入点为 `0x46408 str x19,[x19,#0x30]`（S9）与 `0x462c8 str x0,[x19,#0x30]`（S4），均为运行期对象指针；本轮未对 `[obj+0x30]` 做全镜像穷尽写者枚举。

| @VA | 原始字节 | 反汇编 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x44de0` | `0e020094` | `bl #0x45618` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED（运行期索引来源） |
| `0x44df4` | `337860f8` | `ldr x19, [x1, x0, lsl #3]` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED（`x1=0x5f458`） |
| `0x44e14` | `205874f8` | `ldr x0, [x1, w20, uxtw #3]` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED（`x1=0x5e3a0`） |
| `0x44e24` | `611a40f9` | `ldr x1, [x19, #0x30]` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED（运行期对象字段） |
| `0x44e28` | `7f0200eb` | `cmp x19, x0` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED |
| `0x44e2c` | `c0030054` | `b.eq #0x44ea4` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED（到 `0x44eac` 的实际入边） |
| `0x44e9c` | `75030094` | `bl #0x45c70` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | CONFLICT（非 `0x44eac` 前驱） |
| `0x44ea0` | `59000014` | `b #0x45004` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED |
| `0x44ea4` | `c00000d0` | `adrp x0, #0x5e000` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED |
| `0x44ea8` | `00800e91` | `add x0, x0, #0x3a0` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED |
| `0x44eac` | `015834f8` | `str x1, [x0, w20, uxtw #3]` | S1 `26f68a02e2af0168b2b67ad22d7c210beeaa2d6b9d404c6d4c88eb94fcbee959` | VERIFIED（目标 `[0x5e3a0]`）/ UNTESTED（`x1` 运行期值） |
| `0x45004` | `f35341a9` | `ldp x19, x20, [sp, #0x10]` | S6 `bb1146a5d5f3714065e22eec0d70c4d86eeb1d5e9a49968f8627e01469b22dd3` | VERIFIED（出口） |
| `0x45010` | `c0035fd6` | `ret` | S6 `bb1146a5d5f3714065e22eec0d70c4d86eeb1d5e9a49968f8627e01469b22dd3` | VERIFIED |
| `0x45c70` | `df4303d5` | `msr daifset, #3` | S2 `114976a9d3fb5089b900d8e8a684dea3f86faf57a654df53516076ad7afc6b3c` | VERIFIED |
| `0x45c74` | `61030058` | `ldr x1, #0x45ce0` | S2 `114976a9d3fb5089b900d8e8a684dea3f86faf57a654df53516076ad7afc6b3c` | VERIFIED（字面量 `0x5f478`） |
| `0x45ce0` | `78f4050000000000` | 64 位字面量 `0x5f478` | S7 `3ab6ec27179261cfc178a27fed7e15aed045d08d7c4ca1f3d409974caaeb6b46` | VERIFIED（非 `0x81000`） |
| `0x45ce8` | `50f4050000000000` | 64 位字面量 `0x5f450` | S7 `3ab6ec27179261cfc178a27fed7e15aed045d08d7c4ca1f3d409974caaeb6b46` | VERIFIED（非 `0x81000`） |
| `0x45cd4` | `20421bd5` | `msr daif, x0` | S7 `3ab6ec27179261cfc178a27fed7e15aed045d08d7c4ca1f3d409974caaeb6b46` | VERIFIED |
| `0x45cd8` | `c0035fd6` | `ret` | S7 `3ab6ec27179261cfc178a27fed7e15aed045d08d7c4ca1f3d409974caaeb6b46` | VERIFIED |

## §2 `0x473d0` 的 `x3`：一层入口回溯

**R10-3（VERIFIED：运行期对象链；UNTESTED：运行期身份）**：`0x473d0` 所在函数为 `0x47360` 起（`0x47360 adrp x0,#0x5f000`），在 `[0x40000..0x5c000)` 内仅见一处直接调用 `0x47ddc bl #0x47360`。到 `0x473c8`（`x4 = 0x5e3a0`）的唯一入边为 `0x47458 b.eq #0x473c8`；该路径上 `0x47438 adrp x3,#0x5e000` + `0x4743c add x3,x3,#0x3a0` 仅作 `0x47440 ldr x4,[x3,w2,uxtw#3]` 的基址，随后被 `0x47450 ldr x3,[x1,#0x30]` 覆盖。因此 `0x473d0 str x3,[x4,w2,uxtw #3]` 写入的 `x3 = [[0x5f458+x20*8] + 0x30]`，其中 `x1 = [x21,x20,lsl #3]`、`x21 = 0x5f458`（`0x473b4/0x473b8`），`w22` 来自 `0x4739c bl #0x45618`。该形态与 §1 的 `0x44eac` 所写 `x1` 同源结构（均为 `[0x5f458` 表项 `+0x30]`），未出现静态 `0x81000` 常量写链。

| @VA | 原始字节 | 反汇编 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x47360` | `c0000090` | `adrp x0, #0x5f000` | S3 `8e2f73eafaba25cb5cb29e78295f77cd894c0b48458b7ea2666dd89d8408f005` | VERIFIED（函数入口） |
| `0x4739c` | `9ff8ff97` | `bl #0x45618` | S3 `8e2f73eafaba25cb5cb29e78295f77cd894c0b48458b7ea2666dd89d8408f005` | VERIFIED（运行期 `w22`） |
| `0x473c8` | `a40000f0` | `adrp x4, #0x5e000` | S10 `02b92c37612c3390fd5654875a1f28632371f50f49688c05ae813562e7458e74` | VERIFIED |
| `0x473cc` | `84800e91` | `add x4, x4, #0x3a0` | S10 `02b92c37612c3390fd5654875a1f28632371f50f49688c05ae813562e7458e74` | VERIFIED |
| `0x473d0` | `835822f8` | `str x3, [x4, w2, uxtw #3]` | S10 `02b92c37612c3390fd5654875a1f28632371f50f49688c05ae813562e7458e74` | VERIFIED（目标 `[0x5e3a0]`）/ UNTESTED（`x3` 运行期值） |
| `0x47404` | `a17a74f8` | `ldr x1, [x21, x20, lsl #3]` | S3 `8e2f73eafaba25cb5cb29e78295f77cd894c0b48458b7ea2666dd89d8408f005` | VERIFIED（`x21=0x5f458`） |
| `0x47438` | `a30000f0` | `adrp x3, #0x5e000` | S3 `8e2f73eafaba25cb5cb29e78295f77cd894c0b48458b7ea2666dd89d8408f005` | VERIFIED（基址用） |
| `0x4743c` | `63800e91` | `add x3, x3, #0x3a0` | S3 `8e2f73eafaba25cb5cb29e78295f77cd894c0b48458b7ea2666dd89d8408f005` | VERIFIED |
| `0x47450` | `231840f9` | `ldr x3, [x1, #0x30]` | S3 `8e2f73eafaba25cb5cb29e78295f77cd894c0b48458b7ea2666dd89d8408f005` | VERIFIED（被写对象来源） |
| `0x47458` | `80fbff54` | `b.eq #0x473c8` | S3 `8e2f73eafaba25cb5cb29e78295f77cd894c0b48458b7ea2666dd89d8408f005` | VERIFIED（到 `0x473c8` 唯一入边） |
| `0x47478` | `e27a74f8` | `ldr x2, [x23, x20, lsl #3]` | S3 `8e2f73eafaba25cb5cb29e78295f77cd894c0b48458b7ea2666dd89d8408f005` | VERIFIED（`x23=0x5f498`） |

## §3 `0x46588/0x465c0` 的 `x19`：跨调用一层入口回溯

**R10-4 入口绑定（VERIFIED）**：`0x46588` 与 `0x465c0` 所在函数入口为 `0x46228 stp x29,x30,[sp,#-0x80]!`，`0x46238 mov x19, x0`；故 `x19` 恒由调用方 `x0` 传入，函数内部无对 `x19` 的常量重写（`0x46408 str x19,[x19,#0x30]` 与 `0x46404 str x19,[x0,w1,uxtw #3]` 均以 `x19` 为值）。索引 `w2` 来自 `0x4655c ldr x2,[x1,w0,uxtw #3]`（`x1=0x5e3a0`，`docs/333` 已录）。

**R10-5 一层调用方 `x0` 有界回溯（VERIFIED：无 `0x81000` 常量引入；UNTESTED：调用方运行期对象身份）**：在 `[0x40000..0x5c000)` 线性枚举 BL 模式，得 `BL→0x46228` 共 **62 处**。对每处 BL 前 ≤`0x100 B` 做 `x0` 定值追踪（含 `ADRP+ADD`、`MOVZ/MOVK`、字面量 `LDR`）并在每处 BL 周围 ≤`0x400 B` 窗检查 64 位 `0x81000` 字面量：结果 **0 命中**；唯一可静态定值者为 `0x47acc bl #0x46228`，其 `0x47ac4 adrp x0,#0x5f000` + `0x47ac8 add x0,x0,#0x618` ⇒ `x0=0x5f618`（非 `0x81000`）。62 处 `x0` 状态分布：29 处 ≤`0x100 B` 内未定值、30 处来自 `mov x0, x19/x20/x21/x22/x24/x25` 等运行期寄存器、1 处常量 `0x5f618`、1 处仅见 `adrp #0x5e000`（`0x100 B` 内未闭合的局部定值）、1 处无前序定义；任何一处均未出现静态 `0x81000` 常量。另有间接调用 `blr` 无法按目标定值还原，属 UNTESTED。

| @VA | 原始字节 | 反汇编 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x46228` | `fd7bb8a9` | `stp x29, x30, [sp, #-0x80]!` | S4 `489f3d10868913c8c4186b247e828095fd850b40efe4a9f0a8c75a9a43869b7d` | VERIFIED（函数入口） |
| `0x46238` | `f30300aa` | `mov x19, x0` | S4 `489f3d10868913c8c4186b247e828095fd850b40efe4a9f0a8c75a9a43869b7d` | VERIFIED（`x19`=调用方 `x0`） |
| `0x46404` | `135821f8` | `str x19, [x0, w1, uxtw #3]` | S9 `37aff19e142d9211df1cac2eb69e69cf5f113351c7b47fb685c26dcb9dfe2997` | VERIFIED（`[0x5e3a0]` 写者） |
| `0x46408` | `731a00f9` | `str x19, [x19, #0x30]` | S9 `37aff19e142d9211df1cac2eb69e69cf5f113351c7b47fb685c26dcb9dfe2997` | VERIFIED（`+0x30` 运行期写入点） |
| `0x4655c` | `225860f8` | `ldr x2, [x1, w0, uxtw #3]` | S5 `5f22d8eb9859332c138e36a93046baecde8158d066c6c5f7eea82b422f1e30b7` | VERIFIED |
| `0x46588` | `135822f8` | `str x19, [x0, w2, uxtw #3]` | S5 `5f22d8eb9859332c138e36a93046baecde8158d066c6c5f7eea82b422f1e30b7` | VERIFIED（目标 `[0x5f498]`）/ UNTESTED（`x19` 运行期值） |
| `0x465c0` | `135822f8` | `str x19, [x0, w2, uxtw #3]` | S11 `b834febdcf943b4439981f2f26616e013db0274385f6d1ad2848b38688391164` | VERIFIED（目标 `[0x5f498]`）/ UNTESTED（`x19` 运行期值） |
| `0x47ac4` | `c0000090` | `adrp x0, #0x5f000` | S8 `7ecfa7751cadf7064e3100f3e48bd0021684af593f08ca7eb5d9ed41709566c2` | VERIFIED |
| `0x47ac8` | `00601891` | `add x0, x0, #0x618` | S8 `7ecfa7751cadf7064e3100f3e48bd0021684af593f08ca7eb5d9ed41709566c2` | VERIFIED（`x0=0x5f618`） |
| `0x47acc` | `d7f9ff97` | `bl #0x46228` | S8 `7ecfa7751cadf7064e3100f3e48bd0021684af593f08ca7eb5d9ed41709566c2` | VERIFIED（62 处调用点之一） |

## §4 四条入口汇总、门禁与唯一下一步

| 入口对象 | 静态一层回溯结论 | 是否可能引入 `0x81000` |
|---|---|---|
| `0x44eac` 写 `[0x5e3a0]` 的 `x1` | `[[0x5f458+w0*8]+0x30]`，运行期对象字段；`0x44e9c bl 0x45c70` 不在该路径上且该调用 `x1=0x5f478` | **VERIFIED 未见静态 `0x81000` 引入** / UNTESTED（运行期值，不可排除） |
| `0x473d0` 写 `[0x5e3a0]` 的 `x3` | `[[0x5f458+x20*8]+0x30]`，运行期对象字段 | **VERIFIED 未见静态 `0x81000` 引入** / UNTESTED（运行期值，不可排除） |
| `0x46588/0x465c0` 写 `[0x5f498]` 的 `x19` | 函数 `0x46228` 入口 `x19=x0`；62 处 BL 调用点 0 处静态 `0x81000`，唯一常量 `0x5f618` | **VERIFIED 未见静态 `0x81000` 引入** / UNTESTED（60 处未闭合调用方 + `blr`，不可排除） |
| 相关静态表字节 | `0x5e3a0`/`0x5f458`/`0x5f478`/`0x5f498` 各 0x40 B 静态内容全 0，无 64 位 `0x81000` | VERIFIED（静态字节 0 命中） |

- **`0x81000` 总判定不变**：四条入口在同等 `STATIC ONLY` / ≤`0x400 B` 口径下均**未观察到静态引入 `0x81000` 的写链**；结合 `docs/333` 已 VERIFIED 的 `0x4ce88` `x20=0x740490+(w0-1)*0x230` 对任意整数 `w0` 均不可能等于 `0x81000`，`0x81000` 仍**不可静态闭合**。不命名业务语义、不强行闭合；运行期入口对象是否曾取 `0x81000` 维持 **UNTESTED / NOT VERIFIED**。
- **门禁无变化**：**222 排他 / 1 有界未证达（`0x1803ba0`）**；`0x1fdd3/0x1fdd4` 运行时写入 **NOT VERIFIED**、持久化/菜单归属 **NOT VERIFIED**、业务命名 **INFERENCE**、**G4 BLOCKED**；`0x1800f80` 运行期 `x0` 绑定 **UNTESTED**；真机 **NOT TESTED**。
- **唯一下一步**：在同等 `STATIC ONLY` / ≤`0x400 B` 口径下，对 62 处 `BL→0x46228` 中 `x0` 未静态闭合的调用点（29 处 ≤`0x100 B` 未定值 + 30 处运行期寄存器传递 + 1 处仅见 `adrp #0x5e000`）做一层定点入口回溯，确认其是否可能引入 `0x81000`；在此之前维持 **222 排他 / 1 有界未证达** 与 **G4 BLOCKED**。
- **有界范围与负结果边界**：本轮仅覆盖四条入口的 ≤`0x400 B` 定点窗、被调函数 `0x45c70` 一条一层调用、`[0x40000..0x5c000)` 内 `BL→0x46228`/`0x47360` 目标枚举、62 处 BL 前 ≤`0x100 B` 的 `x0` 定值追踪与 BL 周围 ≤`0x400 B` 的 64 位 `0x81000` 字面量检查、四个静态表各 0x40 B 字节检查；未做全镜像无界 CFG、跨函数无界寄存器数据流、运行期内存或真机取证。所有 0 命中与「不可引入」结论限于有界口径，**不等价于运行期不存在**。
