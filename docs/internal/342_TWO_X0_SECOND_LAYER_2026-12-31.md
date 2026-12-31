# 342 · 两处一层 `x0` 运行期来源的 ≤`0x400 B` 有界二层起点核验（STATIC ONLY）

> **口径与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`；只读静态字节 + Capstone 5.0.7 容错逐词反汇编与 ≤`0x400 B` 短窗；不跑模拟器、不补丁/打包/触真机或原件、不改旧文档/116/状态文件、不提交或推送 GitHub、不生成图片、不命名业务语义、不强行闭合。判定：`VERIFIED` / `CONFLICT` / `UNTESTED`。有界 0 命中 ≠ 运行期不存在。

| 项 | 内容 |
|---|---|
| 承接 | `docs/341` §3 唯一下一步：对两处仍为运行期内存/返回值来源的一层 `x0`（`0x41e08` 的 `load([x20+0x28])` 与 `0x52178` 的 `blret(#0x45c70)` 返回值）做 ≤`0x400 B` 有界二层起点核验并逐窗给 SHA256，判定是否可能静态引入 `0x81000` |
| 基线 | `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`（本轮复核一致，`VA==文件偏移`） |
| 工具与产物 | Python 3.13 + Capstone 5.0.7；`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r42_two_x0/`（`s0_probe.py/.out.txt`、`s1_probe2.py/.out.txt`、`s2_verify.py/.json/.out.txt`、`s3_gate.py/.out.txt`）。本文件新建，创建前已核对同名不存在 |
| 窗口记法 | `[lo..hi)`；每窗 ≤`0x400 B`；表内 SHA256 均为对应窗内容；`0x81000` 扫描含 8 B `0000000000081000`、4 B `00081000`、8 B 指针 `0x81000`、`ADRP #0x80000`、指令立即数 `0x81000`、PC 相对字面量目标 `0x81000` |

## §1 两处二层起点定位（≤`0x400 B` 窗）

- **A：`0x41e08`（一层 `x0` = 运行期内存加载）**：`docs/341` 记为 `load([x20+0x28])`；逐词复核完整链为 `0x41d50 mov x20, x0`（一层入口 `E=0x41d40` 的运行期入口参数）→ `0x41d8c ldr x19, [x20, #0x28]` → `0x41d90 str xzr, [x20, #0x28]`（读后清零）→ `0x41df8 ldr x19, [x19, #0xc8]` → `0x41df4 mov x0, x19` → `0x41e08 bl #0x46228`。二层起点为 `x20` 来源（入口参数 `x0`，属跨函数运行期对象）及 `[x20+0x28]`/`[x19+0xc8]` 两处内存字段；窗内 `0x41d54 bl #0x457b0`、`0x41db8/0x41dc8/0x41e10/0x41e30 bl #0x45c70` 为同窗可见的二层被调函数。
- **B：`0x52178`（一层 `x0` = `blret(#0x45c70)` 返回值）**：可达前序 `0x52148 mov w0, w19` → `0x5214c bl #0x45c70` → `0x52160 ret` 之前序已由 `0x52118→0x52184→0x5218c→0x5216c` 绕达；`0x45c70` 内 `[0x45c70..0x45cd8)` 无任何 `x0/w0` 写入，仅以 `0x45cd4 msr daif, x0` 恢复后 `0x45cd8 ret`，故 `x0` 保持 `w19`（零扩展）返回。`w19` 来自 `0x51f84 mov w19, w0`（`0x51f80 bl #0x457b0` 返回）；`0x457b0` 内 `[0x457b0..0x45810)` 唯一 `x0` 写入为 `0x457b0 mrs x0, daif`，`0x45810 ret` 返回，同样不引入静态地址。二层起点为 `0x45c70` 与 `0x457b0` 两个被调函数及 `w19` 定值链；`0x51f8c/0x51f90` 的 `0x6c700` 表基亦纳入有界静态窗复核。

## §2 逐窗 SHA256 与 `0x81000` 有界扫描（15 窗，每窗 ≤`0x400 B`）

| 窗 | `[lo..hi)` | SHA256 | 8B/4B/ptr8/ADRP/imm/ldrlit | 分级 |
|---|---|---|---|---|
| A1 `W_FUNC_A` | `[0x41d40..0x41e40) 0x100` | `d03b134ee107259fabf48feb76b455a07127740f11bd52a9e744cd1d3339a276` | 0/0/0/0/0/0 | VERIFIED（有界0命中） |
| A2 `x20` 二层起点 | `[0x41d40..0x41d80) 0x40` | `3b1d9e585e60dcfc6aafe6f21e8253cff41e0940cadc4eba06c9ee1061abe464` | 0/0/0/0/0/0 | VERIFIED（有界0命中） |
| A3 `[x20+0x28]`→`[x19+0xc8]` 加载链 | `[0x41d80..0x41e10) 0x90` | `e9c24f87c3b8e65ecd34c153a84f2fcafc42a88679ae2db283036282e9bffd3b` | 0/0/0/0/0/0 | VERIFIED（有界0命中） |
| B1 `W_FUNC_B` | `[0x51f40..0x52180) 0x240` | `1024c166d05c5dca8c150c53babd287f463dc44af0f06cfc06d9c25e51a58b4c` | 0/0/0/0/0/0 | VERIFIED（有界0命中） |
| B2 `w19`/`x0` 二层起点 | `[0x51f68..0x51fa8) 0x40` | `7655c83f2356238f809795e420f02cad6ccff164947e013b2cd821944d9dc9eb` | 0/0/0/0/0/0 | VERIFIED（有界0命中） |
| B3 `0x52178` 可达前序 | `[0x52100..0x52180) 0x80` | `a540c0f7feb2b126a6f945a84d059dd065151fd0f7e729576ff31f802c4c6b12` | 0/0/0/0/0/0 | VERIFIED（有界0命中） |
| L1 被调 `0x457b0` 全体 | `[0x45780..0x45820) 0xa0` | `f2774dfb16036c0adde04a4f073804b2996a6a20b29ff9849a305643d81081e3` | 0/0/0/0/0/0 | VERIFIED（有界0命中） |
| L2 被调 `0x45c70` 全体 | `[0x45c40..0x45cf0) 0xb0` | `f14bd91940ab16083cfa3d06dbe3934c34ff9bd12d7cceda140239a80f8e3e0c` | 0/0/0/0/0/0 | VERIFIED（有界0命中） |
| T1 `0x6c700` 表基窗 | `[0x6c600..0x6ca00) 0x400` | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef` | 0/0/0/0/0/0 | VERIFIED（全0，有界0命中） |
| T2 `0x81000` 目标窗 | `[0x81000..0x81400) 0x400` | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef` | 0/0/0/0/0/0 | VERIFIED（全0，有界0命中） |
| T3 字面量指向区 | `[0x5f400..0x5f800) 0x400` | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef` | 0/0/0/0/0/0 | VERIFIED（全0，有界0命中） |
| T4 `0x5e3a0` 四表复核 | `[0x5e3a0..0x5e3e0) 0x40` | `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b` | 0/0/0/0/0/0 | VERIFIED（全0，有界0命中） |
| T5 `0x5f458` 四表复核 | `[0x5f458..0x5f498) 0x40` | `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b` | 0/0/0/0/0/0 | VERIFIED（全0，有界0命中） |
| T6 `0x5f478` 四表复核 | `[0x5f478..0x5f4b8) 0x40` | `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b` | 0/0/0/0/0/0 | VERIFIED（全0，有界0命中） |
| T7 `0x5f498` 四表复核 | `[0x5f498..0x5f4d8) 0x40` | `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b` | 0/0/0/0/0/0 | VERIFIED（全0，有界0命中） |

## §3 关键指令逐条证据（VA / 原始字节 / ≤`0x400 B` 窗 SHA256 / 分级）

| @VA | 原始字节 | 反汇编 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x41d40` | `a9bc7bfd` | `stp x29, x30, [sp, #-0x40]!` | A1 `d03b134ee107259fabf48feb76b455a07127740f11bd52a9e744cd1d3339a276` | VERIFIED（定位+有界0命中） |
| `0x41d50` | `aa0003f4` | `mov x20, x0` | A2 `3b1d9e585e60dcfc6aafe6f21e8253cff41e0940cadc4eba06c9ee1061abe464` | VERIFIED（有界0命中）/ UNTESTED（运行期入口 `x0`） |
| `0x41d54` | `94000e97` | `bl #0x457b0` | A2 `3b1d9e585e60dcfc6aafe6f21e8253cff41e0940cadc4eba06c9ee1061abe464` | VERIFIED（二层被调起点，有界0命中） |
| `0x41d8c` | `f9401693` | `ldr x19, [x20, #0x28]` | A3 `e9c24f87c3b8e65ecd34c153a84f2fcafc42a88679ae2db283036282e9bffd3b` | VERIFIED（有界0命中）/ UNTESTED（运行期内存值） |
| `0x41d90` | `f900169f` | `str xzr, [x20, #0x28]` | A3 `e9c24f87c3b8e65ecd34c153a84f2fcafc42a88679ae2db283036282e9bffd3b` | VERIFIED（读后清零，有界0命中） |
| `0x41df4` | `aa1303e0` | `mov x0, x19` | A3 `e9c24f87c3b8e65ecd34c153a84f2fcafc42a88679ae2db283036282e9bffd3b` | VERIFIED（有界0命中）/ UNTESTED（运行期 `x0`） |
| `0x41df8` | `f9406673` | `ldr x19, [x19, #0xc8]` | A3 `e9c24f87c3b8e65ecd34c153a84f2fcafc42a88679ae2db283036282e9bffd3b` | VERIFIED（有界0命中）/ UNTESTED（运行期内存值） |
| `0x41e08` | `94001108` | `bl #0x46228` | A3 `e9c24f87c3b8e65ecd34c153a84f2fcafc42a88679ae2db283036282e9bffd3b` | VERIFIED（有界0命中） |
| `0x51f68` | `a9bc7bfd` | `stp x29, x30, [sp, #-0x40]!` | B2 `7655c83f2356238f809795e420f02cad6ccff164947e013b2cd821944d9dc9eb` | VERIFIED（定位+有界0命中） |
| `0x51f78` | `2a0003f4` | `mov w20, w0` | B2 `7655c83f2356238f809795e420f02cad6ccff164947e013b2cd821944d9dc9eb` | VERIFIED（有界0命中）/ UNTESTED（运行期入口 `w0`） |
| `0x51f80` | `97ffce0c` | `bl #0x457b0` | B2 `7655c83f2356238f809795e420f02cad6ccff164947e013b2cd821944d9dc9eb` | VERIFIED（二层被调起点，有界0命中） |
| `0x51f84` | `2a0003f3` | `mov w19, w0` | B2 `7655c83f2356238f809795e420f02cad6ccff164947e013b2cd821944d9dc9eb` | VERIFIED（有界0命中）/ UNTESTED（运行期 `w19`） |
| `0x51f8c` | `f00000c0` | `adrp x0, #0x6c000` | B2 `7655c83f2356238f809795e420f02cad6ccff164947e013b2cd821944d9dc9eb` | VERIFIED（静态表基窗 T1 全0，非 `0x81000`） |
| `0x51f90` | `911c0000` | `add x0, x0, #0x700` | B2 `7655c83f2356238f809795e420f02cad6ccff164947e013b2cd821944d9dc9eb` | VERIFIED（`0x6c700` 非 `0x81000`） |
| `0x52148` | `2a1303e0` | `mov w0, w19` | B3 `a540c0f7feb2b126a6f945a84d059dd065151fd0f7e729576ff31f802c4c6b12` | VERIFIED（有界0命中）/ UNTESTED（运行期 `w0`） |
| `0x5214c` | `97ffcec9` | `bl #0x45c70` | B3 `a540c0f7feb2b126a6f945a84d059dd065151fd0f7e729576ff31f802c4c6b12` | VERIFIED（二层被调起点，有界0命中） |
| `0x52160` | `d65f03c0` | `ret` | B3 `a540c0f7feb2b126a6f945a84d059dd065151fd0f7e729576ff31f802c4c6b12` | CONFLICT（维持 `docs/338`/`341`：`0x5212c/0x52134 adrp x0,#0x5e000` 非可达前序） |
| `0x5216c` | `b9400281` | `ldr w1, [x20]` | B3 `a540c0f7feb2b126a6f945a84d059dd065151fd0f7e729576ff31f802c4c6b12` | VERIFIED（有界0命中） |
| `0x52174` | `b9000281` | `str w1, [x20]` | B3 `a540c0f7feb2b126a6f945a84d059dd065151fd0f7e729576ff31f802c4c6b12` | VERIFIED（有界0命中） |
| `0x52178` | `97ffd02c` | `bl #0x46228` | B3 `a540c0f7feb2b126a6f945a84d059dd065151fd0f7e729576ff31f802c4c6b12` | VERIFIED（有界0命中） |
| `0x457b0` | `d53b4220` | `mrs x0, daif` | L1 `f2774dfb16036c0adde04a4f073804b2996a6a20b29ff9849a305643d81081e3` | VERIFIED（唯一 `x0` 写入，非静态地址） |
| `0x457c0` | `580002c1` | `ldr x1, #0x45818` | L1 `f2774dfb16036c0adde04a4f073804b2996a6a20b29ff9849a305643d81081e3` | VERIFIED（字面量 `0x45818=0x5f478`，非 `0x81000`） |
| `0x45810` | `d65f03c0` | `ret` | L1 `f2774dfb16036c0adde04a4f073804b2996a6a20b29ff9849a305643d81081e3` | VERIFIED（`0x457b0` 返回点，有界0命中） |
| `0x45818` | `0005f478` | 8B 字面量 `000000000005f478` | L1 `f2774dfb16036c0adde04a4f073804b2996a6a20b29ff9849a305643d81081e3` | VERIFIED（非 `0x81000`） |
| `0x45c70` | `d50343df` | `msr daifset, #3` | L2 `f14bd91940ab16083cfa3d06dbe3934c34ff9bd12d7cceda140239a80f8e3e0c` | VERIFIED（起点，函数内 0 处 `x0/w0` 写入） |
| `0x45c74` | `58000361` | `ldr x1, #0x45ce0` | L2 `f14bd91940ab16083cfa3d06dbe3934c34ff9bd12d7cceda140239a80f8e3e0c` | VERIFIED（字面量 `0x45ce0=0x5f478`，非 `0x81000`） |
| `0x45ca8` | `58000202` | `ldr x2, #0x45ce8` | L2 `f14bd91940ab16083cfa3d06dbe3934c34ff9bd12d7cceda140239a80f8e3e0c` | VERIFIED（字面量 `0x45ce8=0x5f450`，非 `0x81000`） |
| `0x45cd4` | `d51b4220` | `msr daif, x0` | L2 `f14bd91940ab16083cfa3d06dbe3934c34ff9bd12d7cceda140239a80f8e3e0c` | VERIFIED（返回 `x0` 未改） |
| `0x45cd8` | `d65f03c0` | `ret` | L2 `f14bd91940ab16083cfa3d06dbe3934c34ff9bd12d7cceda140239a80f8e3e0c` | VERIFIED（`0x45c70` 返回点，有界0命中） |

## §4 判定、门禁与唯一下一步

- **A（`0x41e08` `[x20+0x28]`）二层起点是否引入 `0x81000`：否（0 处）**。A1/A2/A3 三窗与上溯被调 L1/L2、静态 T1–T7 全 0 命中；`x20` 为入口运行期指针，字段 `[x20+0x28]` 读后清零、再经 `[x19+0xc8]` 加载，窗内无静态 `0x81000` 写入链。判定 **VERIFIED（二层起点有界 0 命中）**；运行期内存值维持 **UNTESTED**。
- **B（`0x52178` `blret(#0x45c70)`）二层起点是否引入 `0x81000`：否（0 处）**。B1/B2/B3 与 L1/L2、T1–T7 全 0 命中；`0x45c70` 与 `0x457b0` 均无静态 `0x81000` 定值，`x0` 透明返回 DAIF 来源的 `w19`；字面量仅 `0x5f478`/`0x5f450`。`0x52160 ret` 分隔的 `0x5212c/0x52134 adrp x0,#0x5e000` 维持 **CONFLICT（非可达前序，不改旧文档）**。判定 **VERIFIED（二层起点有界 0 命中）**；运行期 `x0` 绑定维持 **UNTESTED**。
- **四表与基线复核**：`0x5e3a0/0x5f458/0x5f478/0x5f498` 各 `0x40 B` 全 0，SHA256 均 `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b`；`[0x81000..0x81040)` 全 0（同 SHA）；`BL→0x46228` 仍 **62 处**；基线 SHA256 一致。
- **222/1 与 G4 门禁无变化**：**222 排他 / 1 有界未证达（`0x1803ba0`）**；`0x1fdd3/0x1fdd4` 运行时写入 **NOT VERIFIED**、持久化/菜单归属 **NOT VERIFIED**、业务命名 **INFERENCE**、**G4 BLOCKED**；`0x1800f80` 运行期 `x0` 绑定 **UNTESTED**；`0x81000` 仍**不可静态闭合**；真机 **NOT TESTED**。
- **唯一下一步**：在同等 `STATIC ONLY` / ≤`0x400 B` 口径下，对 A 处 `0x41d50 mov x20, x0` 的一层入口 `E=0x41d40` 的直接调用点做有界二层入口参数起点核验（逐窗 ≤`0x400 B`、逐窗 SHA256，不扩大为无界 CFG、不强行闭合、不命名业务语义），确认 `x20` 是否可能静态引入 `0x81000`；在此之前维持 **222 排他 / 1 有界未证达** 与 **G4 BLOCKED**。
- **有界范围与负结果边界**：本轮仅覆盖 15 个 ≤`0x400 B` 窗（A1–A3、B1–B3、L1–L2、T1–T7）、`0x457b0`/`0x45c70` 两函数体、`0x41d40`/`0x51f68` 两入口窗内逐词反汇编与 62 处 `BL→0x46228` 线性计数；未做全镜像无界 CFG、跨函数无界数据流、运行期内存/对象写链或真机取证。所有 0 命中与「二层起点未引入 `0x81000`」结论限于有界口径，**不等价于运行期不存在**。
