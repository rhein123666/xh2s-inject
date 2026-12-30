# 321 · 常量 2/4 扩展源、索引 store 有界枚举与 OS/LAZY `ctx+0x3468` 邻接初始化流（v7.30，STATIC ONLY，2026-12-30）

> **纪律与分级**：仅 host 只读静态字节 + Capstone 5.0.7 反汇编；**STATIC ONLY / X-H2S v7.30**，**真机 NOT TESTED**。不跑模拟器、不补丁/打包/写 SD、不触真机或固件 DAT 原件、不改旧文档/`116`/状态文件、不提交或推送 GitHub。证据分级：`VERIFIED`（静态字节/反汇编）、`CONFLICT`（与既有负结果冲突的命中，本轮为 0）、`UNTESTED`（有界未覆盖/业务语义）。目标仍是判定 `0x4940588`（Fix1 `cmp w1,#2` 与 caller2 `cmp w0,#4` 共用全局 u32）的直接写者，但**严禁强行命名为 AF/追焦状态机**。**有界 0 命中 ≠ 不存在**；不建全局 CFG。
> **承接**：`docs/318_AF_CONST2_4_WRITER_BACKTRACE_2026-12-30.md` §6 唯一下一步。

## 1. 基线、工具链与产物（VERIFIED）

- 基线：`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`；VA == 文件偏移，只读。三切片 SHA 与 `docs/302` 一致：APP `0x2cca000..0x3af2000`（`86c8c9f0…d764f`）、OS `0x1421000..0x1f96710`（`a32a90b7…06c16`）、LAZY `0x4ff7000..0x5e1a000`（`835c8811…9575`）。
- Python `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。
- 新增脚本/输出目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r34_af_const_ext/`：`r34_extended_writers.py`（三区并行扫描）、`r34_classify.py`（有界分类）、`r34_{APP,OS,LAZY}.json`、`r34_classify.out.txt`、`r34_summary.json`、`r34_run.log`。

## 2. 有界口径（VERIFIED）

| 项 | 口径与实测 |
|---|---|
| 范围 | APP + OS + LAZY：`0x2cca000..0x3af2000`、`0x1421000..0x1f96710`、`0x4ff7000..0x5e1a000`；共 40,706 个 `<=0x400 B` 线性解码块、8,510,373 条指令；不含 PARAM 与四流外区域 |
| 扩展常量 2/4 源 | 每 `<=0x400 B` 块内以小整数集合抽象（元素 ≤`0x10000`、集大小 ≤4）传播：`mov/movz/movn` 立即数、算术 `add/sub/neg/mul/madd/msub/udiv/sdiv`、位运算与移位 `and/orr/eor/bic/orn/eon/lsl/lsr/asr/ror/ubfx/sbfx`、扩展 `uxt*/sxt*`、寄存器合并 `csel/csinc/csinv/csneg/cset/csetm`；**查表**为 PC 相对字面量或 `adrp+add` 绝对地址处 `ldr/ldrb/ldrh/ldrsb/ldrsh/ldrsw` 静态读取值 ∈{2,4}；分支处仅 `ret/svc/br/eret/hvc/brk` 清表，`bl/blr` 仅清 AAPCS64 caller-saved x0–x18 |
| 索引 store | 纳入 `[Xn,Xm,{shift}]` 有界枚举：已知索引值集合时计算 `base+disp+idx<<shift`；未知索引时同时检查 `base+disp==0x4940588`（索引为 0 条件）与 `±0x1000` 邻近；共 12,774 条索引 store |
| 目标判据 | `MATCH_ABS`：绝对地址 == `0x4940588`；`MATCH_P_169A0`：`P=u64[ctx+0x3468]`（`ctx=0x4b13620`）且偏移 == `0x169a0`；索引变体同理 |
| 显式排除 | 不建全局 CFG；不含 PARAM/DMA/硬件写、跨消息 Q/R/P 别名、运行期 `blr` 回调目标、未对齐/部分宽度隐式别名、写回寻址副作用 |

**正对照校准（VERIFIED）**：同一前向解析器对 `docs/318` 已知链 `0x3327754 adrp x19,#0x4929000` → `0x3327758 add x19,x19,#0x7c0` → `0x3327824 add x0,x19,#0x14,lsl #12`（窗 `0x3327750..0x332783c`，0xec B，SHA256 `ea10796d712283bdf4509c0d2aac68ea4e6fab6a67eb25859aa1fa51f4f9eaae`）在 `0x3327824` 解析 `x0 = 0x4940588`，与 `docs/318` 一致；检测器对目标绝对地址有效。

## 3. 扫描结果与有界 0 命中（VERIFIED）

| 区 | 解码块 | 指令 | store | 索引 store | 常量 2/4 定义 | 候选 | `#0x3468` 位移 |
|---|---|---|---|---|---|---|---|
| APP | 14,496 | 3,179,179 | 240,070 | 6,449 | 22,256 | 4,964 | 36 |
| OS | 11,734 | 2,311,485 | 140,914 | 3,531 | 9,973 | 1,615 | 2 |
| LAZY | 14,476 | 3,019,709 | 216,358 | 2,794 | 11,295 | 1,514 | 0 |
| 合计 | 40,706 | 8,510,373 | 597,342 | 12,774 | 43,524 | **8,093** | 38 |

- 派生来源分布：IMM 7,330、ARITH 655、MERGE 70、TABLE 37、COPY 1（合计 8,093）；即扩展源确实进入候选集，而非仅重复 `docs/318` 的立即数口径。
- 分类分布：`UNRESOLVED=3,496`、`ABS_OTHER=4,579`、`INDEXED_ABS_OTHER=7`、`STACK=11`；**`MATCH_ABS=0`、`MATCH_P_169A0=0`、索引变体命中=0、`CONFLICT=0`**；`P` 解析候选 0 条；`±0x1000` 邻近命中 0 条。
- 最接近 `0x4940588` 的已解析绝对写：`0x3304668 011005b9 str w1,[x0,#0x510]` ⇒ `0x4928510`（差 `0x18078`），其次 `0x3304e0c 602600b9 str w0,[x19,#0x24]` ⇒ `0x492850c`（差 `0x1807c`）；其余均相距 ≥`0x11b1b0`。前者的 `<=0x400 B` 窗 `0x330426c..0x330466c` SHA256 `b48b4423c0b0efe87f32081ecf4f0d7210889fa940ca4fe8736047f20bcb137a`（VERIFIED）。

**结论：在本轮定义的有界口径内，未找到经同基本块算术/查表/寄存器合并得到 2/4、并经普通或索引 store 写入 `0x4940588` 或 `P+0x169a0` 的 APP/OS/LAZY 指令；有界 0 命中 ≠ 不存在。**

## 4. 索引 store 与 OS/LAZY `ctx+0x3468` 邻接流抽样（VERIFIED）

| VA / 原始字节 | 指令 | 有界判定 | `<=0x400 B` 窗 SHA256 | 等级 |
|---|---|---|---|---|
| `0x34477e4 a07a36b8` | `str w0,[x21,x22,lsl #2]` | `x21=0x4af0000`，`x22=2141` ⇒ `0x4af2164`，非目标；`w0=2` 经 ARITH | `0x34473e8..0x34477e8` `0d9c30819a39e2d70449b95d4e18aef084653279790a03921a1c814bf249f27c` | VERIFIED（有界非目标） |
| `0x3285914 016822b8` | `str w1,[x0,x2]` | `x0=0x4cb0008`，`x2∈{0,240}` ⇒ `0x4cb0008/0x4cb00f8`，非目标 | `0x3285518..0x3285918` `2bb187b914d1bbd54c5dee0484e9ec69280a1677769ded39e992b3f3a027b47d` | VERIFIED（有界非目标） |
| `0x1423cf0 226820b8` | `str w2,[x1,x0]` | `x1=0x29cad98`，`x0` 无界 ⇒ 未解析，非可证目标 | `0x14238f4..0x1423cf4` `b5dbc152bedcd1e9178530dfc84551dcd33f20cfd47b1a5d974604b90247de14` | VERIFIED（有界未解析） |
| `0x596be74 016833b8` | `str w1,[x0,x19]` | `x0=0x4fd0448`，`x19` 无界 ⇒ 未解析，非可证目标 | `0x596ba78..0x596be78` `6f95106a2105c8a49f95b80afc41126d36085dc21020942e64126e2afd6001a5` | VERIFIED（有界未解析） |
| `0x161a6dc 336834b9` | `str w19,[x1,#0x3468]` | OS 仅 2 处 `#0x3468` 位移之一；`±0x400 B` 内常量 2/4 候选 **0 条** | `0x161a2e0..0x161a6e0` `9c73750f5efc3f3338aa65bfbdcd47412c404f631ff0df6a3236740bc27af8d4` | VERIFIED（有界 0 命中） |
| `0x161a6f8 006874b9` | `ldr w0,[x0,#0x3468]` | OS 另一处；`±0x400 B` 内常量 2/4 候选 **0 条** | `0x161a2fc..0x161a6fc` `bbad5a6f9883e80e3dc28fce61ebc21fa1e663f6bd32f698290fe8fa221d8b35` | VERIFIED（有界 0 命中） |

OS/LAZY 中 `adrp` 物化 `0x4940000` / `0x4b13000` 页锚点均 **0 处**；OS 两处 `#0x3468` 邻接流未发现向 `P+0x169a0` 或 `0x4940588` 的常量 2/4 初始化写；LAZY 无 `#0x3468` 位移。完整 8,093 条候选与 38 处 `#0x3468` 清单（APP 36 处见 `r34_APP.json`）存于 `r34_classify.out.txt` 与三区 JSON。

## 5. AF/追焦归属判定与负结果边界

| 命题 | 等级 | 依据 |
|---|---|---|
| 上述有界集合内无 `0x4940588` 或 `P+0x169a0` 的常量 2/4 扩展直接写者 | **VERIFIED（有界 0 命中）** | §2–§4，正对照已校准，`CONFLICT=0` |
| `0x4940588` 的 2/4 值属于 AF/追焦状态机 | **UNTESTED / 未证实** | 无作者侧直接字节证据；`docs/254` 记 `mov w0,#2` 为通用成功码；`docs/316` §4/§5 未闭合；本轮不命名状态机 |

**结论：直接写者未闭合，AF 归属未闭合，门禁（AF 补丁冻结 / 禁止刷写建议 / 真机 NOT TESTED）不变。** 有界 0 命中 ≠ 不存在：未覆盖 PARAM/四流外、DMA/硬件写、跨函数指针 spill 与运行期 `blr` 回调目标、未对齐/部分宽度别名、写回寻址与多基本块长程值流；`P=P2` 运行时取值仍为 `INFERENCE`。

## 6. 唯一下一步（仅静态、有界）

在保持 `<=0x400 B` 窗、不建全局 CFG、且不命名 AF 状态机的前提下，转查**作者侧值来源**：从 OS 的两处 `#0x3468` 邻接流与 APP 的 36 处 `#0x3468` 位移出发，对向 `P` 写入的指针做有界 2 级别名闭合（`P=P2` 是否可由静态初始化证达 `0x4940588`），并枚举对 `0x4940588` 所在页 `0x4940000..0x4941000` 的所有宽度 `1/2/4/8` 静态写（含 `[Xn,Xm,{shift}]`）；在直接写者及其业务锚点被证明前，AF 名称与补丁操作继续冻结。

## 7. 本轮产物与纪律

新增本文；脚本与原始输出存于 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r34_af_const_ext/`。未改 `docs/116`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、旧文档、固件/DAT 原件或 GitHub 仓库；无模拟器、无补丁/打包/SD/真机操作。
