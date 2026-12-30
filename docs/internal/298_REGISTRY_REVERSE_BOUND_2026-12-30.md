# 298 · X-H2S v7.30 `0x2f24940` 与 `0x1800f80` 有界反向取证（第26轮）

> **口径与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`；低 CPU、禁全镜像无界 CFG、只读静态字节 + Capstone 5.0.7，所有证据切片 ≤0x400 B。**有界 0 命中 ≠ 不存在**。不跑模拟器、不补丁/打包/写 SD/触真机或原件、不提交或推送 GitHub、不追加 116、不改 PROJECT_STATE.md/旧文档、**不给补丁地址或真机动作**。判定标签 VERIFIED / CONFLICT / UNTESTED。

| 项 | 内容 |
|---|---|
| 承接 | `docs/296_2F24D18_ARG_WRITERS_2026-12-30.md` §唯一下一步；参考 `docs/295_INDIRECT_REGISTRY_1803B64_2026-12-30.md`、`docs/297_OS_INDIRECT_CALLS_BOUND_2026-12-30.md` |
| 基线 | OS base `0x1421000`（SHA `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`）；APP base `0x2cca000`（SHA `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`）；LAZY `0x4ff7000`、PARAM `0x580000` |
| 工具与产物 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7；脚本/输出 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r26_registry_rev/` |

## §1 `0x2f24940` 所在函数入口与四流精确引用（VERIFIED）

### §1.1 函数入口界定与关键窗口

- `0x2f24940` **不是函数入口**：APP `0x2f24928` 为 prologue `fd7bbca9 stp x29,x30,[sp,#-0x40]!`、`fd030091 mov x29,sp`；`0x2f24940` 是函数内第 4 条指令 `80ceffb0 adrp x0,#0x28f5000`。窗口 APP `[0x2f24928,0x2f249f4)`（0xcc B）SHA256 `15666dd77ceb39852b02b18b38ea511f00325d3a77f0a8b90aab3f167a1e01ef`；`[0x2f24940,0x2f24960)`（0x20 B）SHA256 `906f59a675cf585329e6314cf9558992335c23c1a01d0e998edb8032ff562984`。
- 四流（`OS`/`APP`/`LAZY`/`PARAM`）对目标集 `{0x2f24928, 0x2f24940, 0x1800f80, 0x1800ff4}` 的精确 `BL/B`、`ADR`、`ADRP+ADD`（≤6 指令）、8 B qword、4 B word32 字面量扫描合计 **2 命中**，均 VERIFIED；`ADR`/qword/word32 均 **0 命中**。

| 流 | VA（引用指令） | 原始字节 | 类型 → 目标 | 切片 `[va-0x100,va+0x300)`（0x400 B）SHA256 | 判定 |
|---|---|---|---|---|---|
| OS | `0x1801414` / `0x1801418` | `e1fffff0` + `21003e91 @0x1801418` | ADRP+ADD → `0x1800f80` | `e80b0cdcdcf44604e0178e1f9c0dd0bcbdd6fe5ce83b4c1ed913cbcb9c08a0c5` | VERIFIED |
| APP | `0x2f2cdf0` | `cedeff97` | BL → `0x2f24928` | `cb2794cc73430576e0dc447395a230222b3fda1b36b4ad15d5d7cf7a14e367b9` | VERIFIED |

### §1.2 `0x2f24928` 的直接派发链与 `B`/`C` 输入源（VERIFIED；具体值 UNTESTED）

| VA | 原始字节 | 指令 | 语义 |
|---|---|---|---|
| `0x2f2c274` / `0x2f2c278` | `40ceffb0` / `14f444f9` | `adrp x0,#0x28f5000; ldr x20,[x0,#0x9e8]` | 派发函数 `0x2f2c260` 取运行时字符串指针 `x20` |
| `0x2f2c28c` / `0x2f2c320` | `c09a7579` / `e9070054` | `ldrh w0,[x22,#0x1acc]; b.ls #0x2f2c41c` | 以模式字 `[0x29e31acc]` 进入 `0x2f2c41c` 内联二分派发体 |
| `0x2f2cdf0` | `cedeff97` | `bl #0x2f24928` | 唯一指向 `0x2f24928` 的直接 BL（本轮新闭合；docs/296 因只查 `0x2f24940` 而报 0） |
| `0x2f24940` / `0x2f24944` | `80ceffb0` / `01f444f9` | `adrp x0,#0x28f5000; ldr x1,[x0,#0x9e8]` | 再次取同一运行时字符串指针 |
| `0x2f24954` / `0x2f249a8` | `7a91ff97` / `7ba5ff97` | `bl #0x2f08f3c; bl #0x2f0df94` | 复制 ≤0x11 B 到 `sp+0x28`，按逗号分隔解析十六进制到 `[sp+0x20]=B`、`[sp+0x24]=C` |
| `0x2f249b8` / `0x2f249cc` | `3f7c0071` / `5f805f71` | `cmp w1,#0x1f; b.hi` / `cmp w2,#0x7e0,lsl #12; b.hi` | 守卫 `1<=C<=0x20`、`(B+C) mod 2^32<=0x7e0000` |
| `0x2f249e0` / `0x2f249e4` | `418404b9` / `408804b9` | `str w1,[x2,#0x484]; str w0,[x2,#0x488]` | `B=[0x29e3584]`、`C=[0x29e3588]` 唯一静态写者（与 docs/296 一致） |

- 窗口 SHA256：APP `0x2f2c260..0x2f2c41c`（0x1bc B）`70f519ac45dd4060d01d8c78b187ceb9438a0efc18127a8be633b7f2aa9820eb`；`0x2f2c41c..0x2f2c550`（0x134 B）`2567bf9025bb013b3977bfc011880211e32d3151a3c4cfe28845d893ad38b307`；`0x2f2cdf0..0x2f2cdfc`（0x10 B）`7afb4698036bd92f0c137907ae2e2daaa1006cf22b84837f15999dd855fccc30`；`0x2f249d4..0x2f249f4`（0x20 B）`059793413a839ced90a5fff14112c8ac46bf133ead3b8c9d55802d2d58c50c0b`；`0x2f08f3c..0x2f08f80`（0x44 B）`127512f63f276593317020a8a56f7cbb877603e33b3a8ee3212f29ef9bf6eb3f`。
- `0x2f2c260` 有 **28** 个直接 BL 调用者（APP 全部：`0x2de14d0..0x2de5790` 25 处 + `0x2e82334`、`0x2f5765c`、`0x2f57700`；OS/LAZY/PARAM 0），属模式相关直接派发；四流对 `0x2f24928`/`0x2f24940` 的**间接函数指针注册 0 命中**（VERIFIED，有界）。
- `B`/`C` 输入源闭合：全局 `[0x28f59e8]` 在四流精确页 `0x28f5000`+`#0x9e8` 共 **33 处 64 位 LDR**（OS 1、APP 32），**0 处 STR**、**0 处 qword 字面量**；零静态常量/静态表初始化证据。**判定**：`B`/`C` 只有运行时字符串解析所得的值域约束 `1<=C<=0x20`、`B+C<=0x7e0000`，**无可证静态值，亦无可排他区间**（目标 `0x1fdd3/0x1fdd4` 同时落在允许区间与排他取值内，数学示例属 INFERENCE）。具体运行时值 **UNTESTED**；有界 0 写者 ≠ 不存在。

## §2 `0x1800f80` 的 `x0` 一跳反向追踪与 `R2=[0x296a7e0]`（VERIFIED / UNTESTED 分层）

### §2.1 写者本体（VERIFIED）

- `0x1800f80` 为函数入口（`fd7bbba9 stp x29,x30,[sp,#-0x50]!`），`0x1800f98 f40300aa mov x20,x0`；`0x1800fd0 408b00d0 adrp x0,#0x296a000` + `0x1800fd4 00401f91 add x0,x0,#0x7d0`（`x0=0x296a7d0`）；`0x1800ff0 810240f9 ldr x1,[x20]`；`0x1800ff4 010800f9 str x1,[x0,#0x10]` ⇒ `[0x296a7e0]=[x20]`。窗口 OS `[0x1800f80,0x1800100)`（0x100 B）SHA256 `ddc35be9bdc6d8b8e31032743c0f75416935137fbd9658d18a19047bf7b014a9`；`[0x1800fd0,0x1800100)`（0x40 B）`ca15e46ea0a7e400bf2d7856ed0b774cb9664ef903bf3bb85fd194353a5d3d85`。
- 四流精确 STR 写者核验：`[0x296a7e0]` 仅 **1 处**静态 STR（`0x1800ff4`，SHA 切片 `3ca8f658278f3d6f8bf6d830675a0fe4562649d3a63cdbe3da201204be4dd76c`）；`[0x25516d0]` 仅 **1 处**（`0x1801428`）。`[0x296a7e0]` 读点仍为 `0x1800f34/38` → `0x1800f48 blr x0`，以及 `0x1801348`/`0x180136c` 调用 `0x1800f34`。

### §2.2 `x0` 一跳反向链与间接注册边界（VERIFIED 链路；`x0` 定值 UNTESTED）

| VA | 原始字节 | 指令 | 语义 |
|---|---|---|---|
| `0x1801414` / `0x1801418` / `0x180141c` | `e1fffff0` / `21003e91` / `e12300f9` | `adrp x1,#0x1800000; add x1,x1,#0xf80; str x1,[sp,#0x40]` | **唯一**物化 `0x1800f80` 并写入注册结构体 `[sp+0x40]` |
| `0x1801420` / `0x1801428` / `0x180142c` | `816a0090` / `336803f9` / `e02700f9` | `adrp x1,#0x2551000; str x19,[x1,#0x6d0]; str x0,[sp,#0x48]` | 保存调用方 `x0` 到 `[0x25516d0]`，并把 `0x25516d0` 放入结构体 `[sp+0x48]` |
| `0x1801434` | `d9b1ff97` | `bl #0x17edb98` | 以 `x0=sp+0x28`（`id=0x5e`、`+0x18=0x1800f80`、`+0x20=0x25516d0`）提交注册 |
| `0x1800ee4` / `0x1802290` | `35010094` / `15fbff97` | `bl #0x18013c0` ← OS init `0x1802208` | `0x18013c0` 唯一直接 BL 调用者；`0x180228c 000080d2 mov x0,#0` ⇒ 初始化路径写 `[0x25516d0]=0` |
| `0x17edc54`..`0x17edc68` | `621240f9` / `e22700f9` / `620e40f9` / `e22b00f9` | 拷贝 `[x19+0x20]`→`[sp+0x48]`、`[x19+0x18]`→`[sp+0x50]`、`[x19+0x10]`→`[sp+0x58]` | `0x1800f80` 与 `0x25516d0` 一并进入待派发结构体 `sp+0x40` |
| `0x17edc98` / `0x17edca0` | `e1030191` / `867ca197` | `add x1,sp,#0x40; bl #0x4ceb8` | `w0=0x5e`，把含 `0x1800f80` 的结构体交给**四流之外**的导入目标 `0x4ceb8` |

- 精确字节补录：`0x17edc54 621240f9 ldr x2,[x19,#0x20]`；`0x17edc58 e22700f9 str x2,[sp,#0x48]`；`0x17edc5c 620e40f9 ldr x2,[x19,#0x18]`；`0x17edc60 e22b00f9 str x2,[sp,#0x50]`。窗口 SHA256：OS `0x18013c0..0x1801450`（0x90 B）`85f1b28af6f5685d25bcbc4c1c2a2aef69610e4d840de32048bb25ec3b38e69e`；`0x1801414..0x1801454`（0x40 B）`6ab9cc4a7c724fd152bbc6fac5e5bdee1af95f44d5255393173d5bf760a0e91b`；`0x1800ee4..0x1800ef8`（0x14 B）`5ca0a9818c015637a22623aabbaea68dca1914747eca6c48979badba37096a4e`；`0x180228c..0x180229c`（0x10 B）`45858369187869fcf08056a1c0b8484cf309357c7347449c680010b8fa7dd147`；`0x1802208..0x1802298`（0x90 B）`c1db8cd66b207c7daba8b263927cd8287dc19e21862b3acc57e1f885bb0e2387`；`0x17edb98..0x17edcd0`（0x338 B）`c79ebec8c2150953674cfc7b93c09f06958f2d6b665a0685a36688f33a419acb`；`0x17edc50..0x17edca0`（0x50 B）`5db37d93f64a832b4644e9cc0aa795e7d474c07fc9c9adf8b013b810caf120b7`；`0x17edc98..0x17edcb8`（0x20 B）`acd14e8a10facf788928cb6713cc625eb7cfee1b3aa6fa417774a1b994103b89`。
- **关键边界**：四流内 `0x1800f80` **直接 BL/B 调用者 0**、qword 字面量 0、仅 1 处 ADRP+ADD 物化；`0x4ceb8` 低于 OS base `0x1421000` 且不在 OS/APP/LAZY/PARAM 四流中，故其如何回call `0x1800f80` 及传入的 `x0` **不可在四流内闭合（UNTESTED）**。伴随指针 `0x25516d0` 在四流中仅由 `0x1801428` 写入（初始化路径为 0），若 `x0` 恰为 `0x25516d0` 则 `[0x296a7e0]` 为 0，但该调用边属 **INFERENCE/UNTESTED**，非 VERIFIED。

### §2.3 `[0x296a7e0]` 是否由静态表/常量初始化、与 `0x1803b64` 是否有关（VERIFIED，有界）

- **否**：唯一写者 `0x1800ff4` 复制的是 `[x20]`（调用方结构体首 qword），四流无对 `[0x296a7e0]` 的静态常量/静态表初始化 STR，亦无 qword 字面量 `0x1803b64` 与 `ADRP #0x1803b000`（两项四流均 **0 命中**）。对「经 `R1`/`R2` 静态构造 `0x1803b64`」假设为 **CONFLICT**；`0x1800f34` 读 `[0x296a7e0]` 后的 `0x1800f48 blr x0` 是运行时间接调用，其目标静态不可定（UNTESTED）。
- 结论分层：`0x1800f80` 的 `x0` 来源与 `[0x296a7e0]` 的运行时值 **UNTESTED**；「非静态表/常量初始化」与「有界窗内无 `0x1803b64` 静态构造证据」**VERIFIED**。

## §3 明确回答与判定汇总

| 命题 | 判定 |
|---|---|
| `0x2f24928`（`0x2f24940` 所在函数入口）四流精确引用 | **VERIFIED**：仅 APP `0x2f2cdf0` BL `cedeff97`；`0x2f24940` 本身 0 命中 |
| `0x1800f80` 四流精确引用 | **VERIFIED**：仅 OS `0x1801414`/`0x1801418` ADRP+ADD `e1fffff0`/`21003e91`；直接 BL 0 |
| `B`/`C` 可证静态值或排他区间（目标 `0x1fdd3/0x1fdd4`） | **否**：仅运行时字符串 `[0x28f59e8]` 解析 + `1<=C<=0x20`、`B+C<=0x7e0000` 守卫；具体值 **UNTESTED**，静态不可排他亦不可证达 |
| `[0x296a7e0]` 由静态表/常量初始化 | **否（VERIFIED，有界）**：唯一写者 `0x1800ff4` 复制 `[x20]`；`x0` / 值 **UNTESTED** |
| 与 `0x1803b64` 间接构造有关 | **否（CONFLICT 对该假设；有界 VERIFIED）**：四流 qword `0x1803b64` 0、ADRP `#0x1803b000` 0 |
| `0x2f24d18` / `0x1803ba0` 是否仍为有界未证达 | **是（UNTESTED）**；维持 **222 排他 / 1 有界未证达**，`0x1803ba0` 唯一有界未证达入口 |
| `0x1fdd3/0x1fdd4` 运行时写入 | **NOT VERIFIED** |
| 持久化 / 菜单归属 | **NOT VERIFIED** |
| 「照片 LUT 两槽选择」业务命名 | **INFERENCE** |
| G4 状态 | **BLOCKED**；不输出补丁地址或真机动作 |

**唯一下一步**：在同等 `STATIC ONLY` / 低 CPU / ≤0x400 B 有界口径下，仅对 `[0x28f59e8]` 的计算基址/非精确页静态写者与 `0x17edca0` 处 `0x4ceb8` 导入目标关联的四流内回调分派表（如 `0x25c9678` 槽 `0x5e`）做有界交叉取证，以尝试闭合 `B`/`C` 与 `R2` 的运行时来源；在此之前维持 222 排他 / 1 有界未证达、`0x1fdd3/4` 运行时写入 `NOT VERIFIED`、持久化/菜单归属 `NOT VERIFIED`、业务命名 `INFERENCE` 与 G4 `BLOCKED`，不进入 G2/G3/G4、不触真机。

## §4 复现脚本与输出（均在 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r26_registry_rev/`）

`lib26.py`（有界基线/切片哈希/反汇编助手）；`s1_refs.py` → `s1_refs.json/.out.txt`（四流精确 BL/B/ADR/ADRP+ADD/qword/word32 引用）；`s2_dispatch.py` → `s2_dispatch.json/.out.txt`（派发/注册一跳反向）；`s3_bc_source.py` → `s3_bc_source.json/.out.txt`（`0x2f2c260` 调用者与 `[0x28f59e8]` 读写者）；`s4_writers.py` → `s4_writers.json/.out.txt`（`[0x296a7e0]`/`[0x25516d0]` 精确 STR 写者）；`s5_crosscheck.py` → `s5_crosscheck.json/.out.txt`（`0x1803b64` 字面量/ADRP 与全部证据窗口 SHA256 复核）；`make_doc.py`（本文生成器）。

产物 UTF-8 无 BOM / LF；全程未跑模拟器、未补丁/打包/写 SD/触真机或原件、未提交或推送 GitHub、未追加 116、未改状态文件/旧文档。
