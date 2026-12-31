# 343 · `E=0x41d40` 直接调用点二层入口参数起点核验（STATIC ONLY）

> **口径与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`；只读静态字节 + Capstone 5.0.7 容错逐词反汇编与 ≤`0x400 B` 短窗；不跑模拟器、不补丁/打包/触真机或原件、不改旧文档/116/状态文件、不提交或推送 GitHub、不生成图片、不命名业务语义、不强行闭合、不扩大为全镜像无界 CFG。判定：`VERIFIED` / `CONFLICT` / `UNTESTED`。有界 0 命中 ≠ 运行期不存在。

| 项 | 内容 |
|---|---|
| 承接 | `docs/342` §4 唯一下一步：对 A 处 `0x41d50 aa0003f4 mov x20,x0` 的一层入口 `E=0x41d40` 的直接调用点做有界二层入口参数起点核验（逐窗 ≤`0x400 B`、逐窗 SHA256），确认 `x20` 是否可能静态引入 `0x81000` |
| 基线 | `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`（本轮复核一致，`VA==文件偏移`） |
| 工具与产物 | Python 3.13 + Capstone 5.0.7；`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r43_41d40/`（`s0_find_callers.py/.out.txt`、`s1_probe_caller.py/.out.txt`、`s2_verify.py/.json/.out.txt`、`s3_callees.py/.out.txt`）。本文件新建，创建前已核对同名不存在 |
| 窗口记法 | `[lo..hi)`；每窗 ≤`0x400 B`；表内 SHA256 均为对应窗内容；`0x81000` 扫描含 8 B `0000000000081000`、4 B `00081000`（LE/BE）、`ADRP #0x80000`、指令立即数 `0x81000`、PC 相对字面量目标 `0x81000`；另计 `x19` 写入以核验入参透传不被被调函数改写 |

## §1 `E=0x41d40` 直接调用点定位

- 全镜像 4 字节对齐线性词扫描（仅统计 `BL`/`B` imm26 编码，不做无界 CFG）：`BL→0x41d40` **1 处，唯一 `0x48e78`（`97ffe3b2`）**；`B→0x41d40` **0 处**；`BLR/BR` 间接边不在「直接调用点」口径内。
- `0x48e78` 所在调用方函数入口为 `E2=0x48e10`（`0x48e0c b #0x48dc8` 结束前函数；`0x48e10 cbz x0, #0x48e80` 空指针早退；`0x48e14 stp x29, x30, [sp, #-0x20]!`；`0x48e1c str x19, [sp, #0x10]`；`0x48e20 mov x19, x0`；`0x48e44 ret` 为早退返回点）。
- 入参链（窗口 C0）：`0x48e20 mov x19, x0`（`E2` 入口参数 `x0`）→ `0x48e24 ldr w2, [x0]` / `0x48e34 cmp w2, w1`（`w1 = 0x4d555445` 常量比较，仅判定不写 `x19`）→ `0x48e48 bl #0x45650` → `0x48e58 bl #0x45698` → `0x48e74 mov x0, x19` → `0x48e78 bl #0x41d40`；随后 `0x48e7c b #0x48e3c` 恢复 `x19` 并返回。
- 同窗其他静态常量：`0x48e28 mov w0, #0x1c`、`0x48e50 mov w0, #0x13`、`0x48e64 adrp x1, #0x5f000` + `0x48e68 add x1, x1, #0x618`（比较用，非入参 `x0`）、`0x48e80 mov w0, #0x1c`；均非 `0x81000`。
- 被调函数有界复核：D1 `0x45650`（`[0x45650..0x45670)`，止于 `0x4566c ret`，字面量 `0x45670 = 0x5eba8`）与 D2 `0x45698`（`[0x45698..0x456c0)`，止于 `0x456b4 ret`，字面量 `0x456b8 = 0x5f458`）两函数体内 `x19` 写入 **0 处**、`0x81000` 命中 **0 处**；`x19` 仅在 `0x48e20` 由入口 `x0` 定值、在 `0x48e3c` 恢复。D3/D4 为相邻独立函数窗，仅作边界隔离记录（D4 中 `0x456dc adrp x19, #0x5f000` 属 `0x456c0` 起始的另一函数，不在 `0x45698` 函数体内）。

## §2 逐窗 SHA256 与 `0x81000` 有界扫描（18 窗，每窗 ≤`0x400 B`）

| 窗 | `[lo..hi)` | SHA256 | 8B/4B/ADRP/imm/ldrlit | `x19` 写 | 分级 |
|---|---|---|---|---|---|
| C0 `E2` 函数体 | `[0x48e10..0x48e88) 0x78` | `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | 0/0/0/0/0 | 2 | VERIFIED（有界0命中） |
| C1 调用点 `0x100` | `[0x48e00..0x48f00) 0x100` | `1d6b756509303cc41fe23ee35036d53724e749b39e65580ad4d70b738bdd16cc` | 0/0/0/0/0 | 4 | VERIFIED（有界0命中） |
| C2 调用点 `0x200` | `[0x48d00..0x48f00) 0x200` | `f96f283df9f74a4ddc2c2bb94130814f0b16733818ec29c477fd9aab5b3b8abb` | 0/0/0/0/0 | 6 | VERIFIED（有界0命中） |
| C3 调用点 `0x280` | `[0x48c80..0x48f00) 0x280` | `6e1bac5866f807d105fdc7890474c240bd544103387b1f464a110c019551ce90` | 0/0/0/0/0 | 6 | VERIFIED（有界0命中） |
| C4 调用点 `0x400` | `[0x48b10..0x48f10) 0x400` | `daf8def5131922adb6797942a4a3a1fc8dc0b666cd851f5631ce7987ad120bbb` | 0/0/0/0/0 | 8 | VERIFIED（有界0命中） |
| D1 被调 `0x45650` | `[0x45650..0x45670) 0x20` | `7e2e453b34dd2cc15d39e7648c16c8d8d43692ad3e35db73d8441bb4b0086468` | 0/0/0/0/0 | 0 | VERIFIED（有界0命中） |
| D2 被调 `0x45698` | `[0x45698..0x456c0) 0x28` | `a2041fa0afa2b4f46f9e958ecd1b361683acb3a64ca12e5f1e9c2bf774360cf9` | 0/0/0/0/0 | 0 | VERIFIED（有界0命中） |
| D3 邻函数 `0x45678` | `[0x45678..0x45694) 0x1c` | `783af9a6490d1fbe07c8031fad1a0129772c48877cfe6bdbe4729984c8a3aed0` | 0/0/0/0/0 | 0 | VERIFIED（边界隔离） |
| D4 邻函数 `0x456c0` | `[0x456c0..0x45700) 0x40` | `5fd1b6f7fe8263046765e3b290217a2988dbf46bb9a7caafa4aff4301e801669` | 0/0/0/0/0 | 2 | VERIFIED（不属 `0x45698` 函数体） |
| A1 `W_FUNC_A` | `[0x41d40..0x41e40) 0x100` | `d03b134ee107259fabf48feb76b455a07127740f11bd52a9e744cd1d3339a276` | 0/0/0/0/0 | 3 | VERIFIED（与 `docs/342` 一致） |
| A2 `x20` 定值起点 | `[0x41d40..0x41d80) 0x40` | `3b1d9e585e60dcfc6aafe6f21e8253cff41e0940cadc4eba06c9ee1061abe464` | 0/0/0/0/0 | 0 | VERIFIED（与 `docs/342` 一致） |
| T1 `0x81000` 目标窗 | `[0x81000..0x81400) 0x400` | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef` | 0/0/0/0/0 | 0 | VERIFIED（全0，有界0命中） |
| T2 `0x5e3a0` 四表 | `[0x5e3a0..0x5e3e0) 0x40` | `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b` | 0/0/0/0/0 | 0 | VERIFIED（全0） |
| T3 `0x5f458` 四表 | `[0x5f458..0x5f498) 0x40` | `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b` | 0/0/0/0/0 | 0 | VERIFIED（全0） |
| T4 `0x5f478` 四表 | `[0x5f478..0x5f4b8) 0x40` | `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b` | 0/0/0/0/0 | 0 | VERIFIED（全0） |
| T5 `0x5f498` 四表 | `[0x5f498..0x5f4d8) 0x40` | `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b` | 0/0/0/0/0 | 0 | VERIFIED（全0） |
| G1 `0x1803b64` 锚 | `[0x1803b64..0x1803be4) 0x80` | `3c61ee6f993c52996116ae7ccce4cd2a9b7b76b111d59e3b4c01245308b1ecd9` | 0/0/0/0/0 | 4 | VERIFIED（门禁复核窗） |
| G2 `0x1800f80` 锚 | `[0x1800f80..0x1801000) 0x80` | `64f137056d4b54b7f0f1c942ee7f10aaae2573dc9dc2a38e6ff3be1987ac85b5` | 0/0/0/0/0 | 3 | VERIFIED（门禁复核窗） |

## §3 关键指令逐条证据（VA / 原始字节 / ≤`0x400 B` 窗 SHA256 / 分级）

| @VA | 原始字节 | 反汇编 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x48e10` | `b4000380` | `cbz x0, #0x48e80` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（`E2` 入口定位+有界0命中）/ UNTESTED（入口 `x0` 运行期值） |
| `0x48e14` | `a9be7bfd` | `stp x29, x30, [sp, #-0x20]!` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（序言） |
| `0x48e20` | `aa0003f3` | `mov x19, x0` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（唯一入参定值链起点）/ UNTESTED（`x0` 运行期值） |
| `0x48e24` | `b9400002` | `ldr w2, [x0]` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（读值比较，不写 `x19`） |
| `0x48e28` | `52800380` | `mov w0, #0x1c` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（非 `0x81000`，且被 `0x48e74` 覆盖） |
| `0x48e2c` | `528a88a1` | `mov w1, #0x5445` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（常量 `0x5445`） |
| `0x48e30` | `72a9aaa1` | `movk w1, #0x4d55, lsl #16` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（合成比较常量 `0x4d555445`，非 `0x81000`） |
| `0x48e34` | `6b01005f` | `cmp w2, w1` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（比较，不写 `x19`） |
| `0x48e38` | `54000080` | `b.eq #0x48e48` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（分支） |
| `0x48e48` | `97fff202` | `bl #0x45650` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（D1 窗内 `x19` 写 0、有界0命中） |
| `0x48e4c` | `2a0003e1` | `mov w1, w0` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（有界0命中） |
| `0x48e50` | `52800260` | `mov w0, #0x13` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（返回值常量，非 `0x81000`） |
| `0x48e54` | `35ffff41` | `cbnz w1, #0x48e3c` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（早退恢复 `x19`） |
| `0x48e58` | `97fff210` | `bl #0x45698` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（D2 窗内 `x19` 写 0、有界0命中） |
| `0x48e5c` | `aa0003e2` | `mov x2, x0` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（仅 `x2`，`x19` 不变） |
| `0x48e64` | `f00000a1` | `adrp x1, #0x5f000` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（`#0x5f000` 非 `0x80000`） |
| `0x48e68` | `91186021` | `add x1, x1, #0x618` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（`0x5f618` 比较用，非 `0x81000`） |
| `0x48e6c` | `eb02003f` | `cmp x1, x2` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（比较） |
| `0x48e70` | `54fffe60` | `b.eq #0x48e3c` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（分支） |
| `0x48e74` | `aa1303e0` | `mov x0, x19` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（有界0命中）/ UNTESTED（`x19` 运行期值） |
| `0x48e78` | `97ffe3b2` | `bl #0x41d40` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（唯一直接调用点，有界0命中） |
| `0x48e7c` | `17fffff0` | `b #0x48e3c` | C0 `7ede059077eef4ad718e7a7f8f6f8561b980e6cc7ed590b8d533aa02ffd2595e` | VERIFIED（恢复 `x19` 并返回） |
| `0x48e80` | `52800380` | `mov w0, #0x1c` | C1 `1d6b756509303cc41fe23ee35036d53724e749b39e65580ad4d70b738bdd16cc` | VERIFIED（`cbz` 早退分支，非 `0x81000`） |
| `0x48e84` | `d65f03c0` | `ret` | C1 `1d6b756509303cc41fe23ee35036d53724e749b39e65580ad4d70b738bdd16cc` | VERIFIED（`E2` 早退返回点） |
| `0x41d40` | `a9bc7bfd` | `stp x29, x30, [sp, #-0x40]!` | A1 `d03b134ee107259fabf48feb76b455a07127740f11bd52a9e744cd1d3339a276` | VERIFIED（一层入口定位） |
| `0x41d50` | `aa0003f4` | `mov x20, x0` | A2 `3b1d9e585e60dcfc6aafe6f21e8253cff41e0940cadc4eba06c9ee1061abe464` | VERIFIED（二层起点=入口 `x0`）/ UNTESTED（运行期 `x0`） |
| `0x41d8c` | `f9401693` | `ldr x19, [x20, #0x28]` | A1 `d03b134ee107259fabf48feb76b455a07127740f11bd52a9e744cd1d3339a276` | VERIFIED（有界0命中）/ UNTESTED（运行期内存值） |
| `0x41d90` | `f900169f` | `str xzr, [x20, #0x28]` | A1 `d03b134ee107259fabf48feb76b455a07127740f11bd52a9e744cd1d3339a276` | VERIFIED（读后清零） |
| `0x41df4` | `aa1303e0` | `mov x0, x19` | A1 `d03b134ee107259fabf48feb76b455a07127740f11bd52a9e744cd1d3339a276` | VERIFIED / UNTESTED（运行期 `x0`） |
| `0x41df8` | `f9406673` | `ldr x19, [x19, #0xc8]` | A1 `d03b134ee107259fabf48feb76b455a07127740f11bd52a9e744cd1d3339a276` | VERIFIED / UNTESTED（运行期内存值） |
| `0x41e08` | `94001108` | `bl #0x46228` | A1 `d03b134ee107259fabf48feb76b455a07127740f11bd52a9e744cd1d3339a276` | VERIFIED（有界0命中） |
| `0x4566c` | `d65f03c0` | `ret` | D1 `7e2e453b34dd2cc15d39e7648c16c8d8d43692ad3e35db73d8441bb4b0086468` | VERIFIED（`0x45650` 返回点，`x19` 未写） |
| `0x456b4` | `d65f03c0` | `ret` | D2 `a2041fa0afa2b4f46f9e958ecd1b361683acb3a64ca12e5f1e9c2bf774360cf9` | VERIFIED（`0x45698` 返回点，`x19` 未写） |

## §4 判定、门禁与唯一下一步

- **`x20` 是否可能静态引入 `0x81000`：直接调用点一层核验为「否（有界 0 命中）」VERIFIED，但整体不闭合（UNTESTED）**。`BL→0x41d40` 仅 `0x48e78` 一处、`B→0x41d40` 0 处；该处 `x0 = x19 = 入口 E2=0x48e10 的 x0`（`0x48e20` 定值、`0x48e74` 透传），C0–C4 五窗与 D1/D2 被调体窗对 `0x81000` 全部 0 命中，且 D1/D2 体内 0 处 `x19` 写入；`0x41d50 mov x20,x0` 因此在有界静态口径下不引入 `0x81000` 常量。但 `0x48e10` 的入口 `x0` 本身是上层运行期传入对象，本轮未做其上游有界取证，故运行期 `x20` 是否可能等于/指向 `0x81000` 维持 **UNTESTED**，不强行闭合、不命名业务语义。
- **CONFLICT**：0（与 `docs/341`/`342` 一致：A1/A2/T1–T5 SHA256 逐项相同；`0x41d8c`/`0x41d90`/`0x41df8`/`0x41e08` 链保持）。
- **222/1 与 G4 门禁无变化**：**222 排他 / 1 有界未证达（`0x1803ba0`）**；`0x1fdd3/0x1fdd4` 运行时写入 **NOT VERIFIED**、持久化/菜单归属 **NOT VERIFIED**、业务命名 **INFERENCE**、**G4 BLOCKED**；`0x1800f80` 运行期 `x0` 绑定 **UNTESTED**；`0x81000` 仍**不可静态闭合**；真机 **NOT TESTED**。基线 SHA256、`BL→0x46228` **62 处**、T1 `[0x81000..0x81400)` 全 0、T2–T5 四表各 `0x40 B` 全 0 均与 `docs/342` 一致。
- **唯一下一步**：在同等 `STATIC ONLY` / ≤`0x400 B` 口径下，仅对 `E2=0x48e10` 的直接调用点做一层有界入口参数起点核验（逐窗 ≤`0x400 B`、逐窗 SHA256，只做一层、不无限上溯、不扩大为无界 CFG、不强行闭合、不命名业务语义），确认 `E2` 入口 `x0` 是否可能静态引入 `0x81000`；在此之前维持 **222 排他 / 1 有界未证达** 与 **G4 BLOCKED**。
- **有界范围与负结果边界**：本轮仅覆盖 18 个 ≤`0x400 B` 窗（C0–C4、D1–D4、A1–A2、T1–T5、G1–G2）、全镜像 4 字节对齐 `BL/B` imm26 直接边线性计数、`E2=0x48e10` 函数体逐词反汇编与 D1/D2 两被调函数体逐词反汇编；未做全镜像无界 CFG、跨函数无界数据流、`0x48e10` 上游调用者、运行期内存/对象写链或真机取证。所有 0 命中与「直接调用点一层未静态引入 `0x81000`」结论限于有界口径，**不等价于运行期不存在**。
