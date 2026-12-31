# 330 · `0x3447cec` 的 `x19(ctx)` 来源、`u64[0x4b13630]` 写者与常量 2/4 扩展枚举（v7.30，STATIC ONLY，2026-12-31）

> **纪律与分级**：仅 host 只读静态字节 + Capstone 5.0.7 反汇编；**STATIC ONLY / X-H2S v7.30**，**真机 NOT TESTED**。不跑模拟器、不补丁/打包/写 SD、不触真机或固件 DAT 原件、不改旧文档/`116`/状态文件、不提交或推送 GitHub、不生成图片。证据分级：`VERIFIED`（静态字节/反汇编）、`CONFLICT`（与既有负结果冲突的命中）、`UNTESTED`（有界未覆盖/业务归属）。**有界 0 命中 ≠ 全局不存在**；严禁把 `0x4940588` 命名为 AF/追焦状态机，不建全局 CFG。
> **承接**：`docs/325_AF_ALIAS_PAGE_WRITES_2026-12-30.md` §6 与 `docs/318_AF_CONST2_4_WRITER_BACKTRACE_2026-12-30.md` §6。

## 1. 基线、工具链与产物（VERIFIED）

- 基线：`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`；VA == 文件偏移，只读。
- Python `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。
- 新增脚本/输出目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r36_af_ctx/`：`r36_focus.py` / `.out.txt`、`r36_os_ctx.py` / `.out.txt`、`r36_scan.py` / `r36_patch.py` / `r36_run.log`、`r36_{APP,OS,LAZY,HEAD}.json`。

## 2. 有界口径（VERIFIED）

- 全部解码窗 `<=0x400 B`；≤2 级基址回溯；`ret/svc/br/eret/hvc/brk` 清表，`bl/blr` 仅清 AAPCS64 caller-saved x0–x18；不建全局 CFG；显式排除跨函数长程指针流、运行期 `blr` 回调目标、DMA/硬件写、未对齐/部分宽度隐式别名、写回寻址副作用。
- 本轮在 `docs/325` 的 ≤2 级别名传播上补入：`ldp` 双字静态读取传播、符号标签 `("ABS", addr, lvl)` / `("P", off, lvl)` 随 `adrp/adr/add/sub/mov` 传播（`P = u64[ctx+0x3468]`）、以及小常量 `{0,2,4}` 的静态字面量/查表读取传播。

## 3. `x19(ctx)` 来源判定（VERIFIED）

- 窗 `0x3447c00..0x344800`（0x400 B）SHA256 `70efb9ac253ab9a01e4e02fd262a9c27979251b4cb95211dee32937abc651b93`（与 `docs/325` §3 一致）。
- `0x3447cec 620e41a9 ldp x2, x3, [x19, #0x10]` 的 `x19` 在 ≤0x400 B 前窗 `0x3447af0..0x3447cec`（0x1fc B，SHA256 `a72c2455e6b2388d1c125e47c5e99eda422a5d1a4f405a3b65defa8b77ec2fa4`）内的最近定义链为：
  - `0x3447c78 73b60090 adrp x19, #0x4b13000`
  - `0x3447c7c 73821891 add x19, x19, #0x620`
  - ⇒ **`x19 = 0x4b13620`（ctx，0 级别名、纯静态字面量形成，VERIFIED）**。同窗另有 `0x3447c60`/`0x3447c64` 的同一形成链与 `0x3447c68 str x19,[sp,#0xa8]`、`0x3447cac ldr x0,[x19]` 等消费。
- P 槽写者 `0x3447cf0 028f06a9 stp x2, x3, [x24, #0x68]`：`x24 = 0x4b16a20`（`0x3447c80 add x24,x19,#3,lsl #12` + `0x3447c84 add x24,x24,#0x400`），EA `0x4b16a88 = ctx+0x3468`；源 `0x3447cec` ⇒ `P = u64[ctx+0x10] = u64[0x4b13630]`（VERIFIED 字节/反汇编；运行时取值 UNTESTED）。紧随其后的 `0x3447cfc 600a40f9 ldr x0, [x19, #0x10]` → `0x3447d00 000440b9 ldr w0, [x0, #4]` → `0x3447d04 cmp w0,#0` / `0x3447d08 ccmp w0,#7,#4,ne` 消费同一 qword（VERIFIED，不据此命名业务）。

## 4. `u64[0x4b13630]` 静态写者与 `0x4b13630` 关系判定

- 静态字节全零：`u64[0x4b13620]=u64[0x4b13628]=u64[0x4b13630]=u64[0x4b13638]=u64[0x4b16a88]=u64[0x49297c0]=u64[0x4929be8]=u64[0x4940588]=0`；全镜像 8 B 对齐字面量扫描中 `0x4b13620`、`0x4b13630`、`0x49297c0`、`0x4929be8`、`0x4940588`、`0x4b16a88` 均 **0 命中**（VERIFIED，有界对齐完整 8 B 字面量，不等于全局不存在）。
- **已证间接写链（VERIFIED 静态字节/反汇编；memcpy 语义 INFERRED）**：`ctx[0..0x28]` 由 OS 接收/复制路径写入，`[ctx+0x10]` 即 `0x4b13630` 落在复制区间内：
  - APP `0x3447c68 f35700f9 str x19, [sp, #0xa8]` 预置 `sp+0xa8 = ctx`；`0x3447ff0 e1830291 add x1, sp, #0xa0` + `0x3447ff4 e003162a mov w0, w22` + `0x3447ff8 bc9b8e97 bl #0x17eeee8`（窗 `0x3447fc0..0x3448010`，0x50 B，SHA256 `75bedff8266f7b3c3acc9e985efe405b3a8829584d6dd6b2f575eb341fd58cf3`）。
  - OS 接收 `0x17eeee8`：`0x17eef38 220440b9 ldr w2, [x1, #4]`、`0x17eef40 42020035 cbnz w2, #0x17eef88`、`0x17eef88 21200091 add x1, x1, #8`、`0x17eef8c 800640f9 ldr x0, [x20, #8]`、`0x17eef90 4e0c0094 bl #0x17f20c8`（窗 `0x17eedc0..0x17eefc0`，0x200 B，SHA256 `c417febdc72cb970f614f068a167ea9dab41fca8ffcdfe60597dc01488970ca4`）。即 `x0=ctx`、`x1=消息内联 payload`、`w2=0x30`（长度值由 `docs/246` §3 静态追踪，本轮复核指令字节）。
  - OS 复制 helper `0x17f20c8`：`0x17f20f4 24686338 ldrb w4, [x1, x3]` / `0x17f20f8 04682338 strb w4, [x0, x3]` 及 4/8 B 块循环（窗 `0x17f2080..0x17f2190`，0x110 B，SHA256 `14bc256ae1acaeccdf683b43d09b7831e60aa1f26c405b3de80db31d9e53c1b8`），按字节把消息 payload 前 0x30 B 搬入 `ctx[0..0x28]`；`u64[ctx+0x10]` 对应 payload 的第 3 个 qword。此链为**跨函数 OS 通用复制写者**，非 APP 内常数/字面量初始化。
- 数值关系（VERIFIED 算术）：`0x4b13630 - 0x49297c0 = 0x1e9e70`；`0x4940588 - 0x4b13630 = -0x1d30a8`；`0x4929be8 - 0x4940588 = 0x169a0`。即 `0x4b13630` 与 `0x4940588`/`0x49297c0` **既非同一地址、亦非 `+0x169a0` 关系**；`0x4929be8 = 0x49297c0 + 0x428` 由 caller2 `0x3327a84 02b000d0 adrp x2,#0x4929000` + `0x3327a88 42a02f91 add x2,x2,#0xbe8` 作为 `0x3327a9c 14cd0494 bl #0x345aeec` 的实参形成（窗 `0x3327a40..0x3327ac0`，0x80 B，SHA256 `d1ce4d9e552edde5dd7c5d04e047f19d71174ee0fa6123d326733060b64cbffa`），与 `ctx+0x10` 无任何静态 ≤2 级别名边。**`P=P2` 仍为 INFERENCE，未闭合**；`ctx+0x10` 的运行时来源（哪个事件提交者的 payload 第 3 qword）UNTESTED。

## 5. docs/318 §6 扩展常量 2/4 枚举与 OS/LAZY 相邻流（VERIFIED 有界 0 命中）

- 全镜像 4 区（APP `0x2cca000..0x3af2000`、OS `0x1421000..0x1f96710`、LAZY `0x4ff7000..0x5e1a000`、HEAD `0x0..0x1421000`），61,318 个 `<=0x400 B` 窗、12,371,182 条指令、608,819 条 store（含 13,241 条索引 store）；正对照仍有效（`0x3327754/0x3327758/0x3327824/0x3327828` 解析 `0x4940588`，窗 `0x3327740..0x33278c0` SHA `7eb26f921125ec0ef78040e41361b743ef71a4b0fe07d0770ec70a4def97a545`）。

| 区 | store | 索引 store | 扩展常量 2/4 候选（同块算术/查表/寄存器合并后） | `MATCH_ABS` / `MATCH_P_169A0` / 页写命中 | `[ctx+0x00..0x20)` 候选 | `adj3468` |
|---|---:|---:|---:|---:|---:|---:|
| APP | 240,070 | 6,449 | 4,907 | **0 / 0 / 0** | 11（均索引未解析或基址 `0x4b13620` 加未知索引，EA 未落到 `0x4b13630`） | 0 |
| OS | 140,914 | 3,531 | 1,607 | **0 / 0 / 0** | 0 | 10 |
| LAZY | 216,358 | 2,794 | 1,519 | **0 / 0 / 0** | 0 | 0 |
| HEAD | 11,477 | 467 | 75 | **0 / 0 / 0** | 0 | 0 |
| 合计 | 608,819 | 13,241 | **8,108** | **0 / 0 / 0** | 11（有界非证达） | 10 |

- `u64[0x4b13630]` 的**直接静态 EA 解析写者 0 条**；`ptr_cells` 全镜像仅 1 条，即 `0x3447cf0 028f06a9 stp x2,x3,[x24,#0x68]` 写 `0x4b16a88`（源 `[0]` 来自静态零字节，VERIFIED 有界）。APP 11 条邻近候选如 `0x34479fc 027821b8 str w2,[x0,x1,lsl #2]`（值 2、基址标签 `0x4b13620`，索引未解析）、`0x3447ea0 637a22b8 str w3,[x19,x2,lsl #2]`（值 3、基址 `0x4b13620`，索引未解析）均不能静态证达 `0x4b13630`，属 `UNTESTED` 而非证实。
- OS/LAZY `ctx+0x3468` 相邻初始化流：LAZY 0 条；OS 10 条全在 `0x161a59c..0x161a83c`（`#0x3460/#0x3464/#0x3468/#0x346c/#0x3470` 的 `str w19`/`ldr` 各 5），基址 `0x29d3100` ⇒ EA `0x29d6560..0x29d6570`，**与 `ctx=0x4b13620` 无关**（VERIFIED 有界非目标，窗 `0x161a400..0x161a800` SHA `ffba40a6a29d891c38dae61f86a4a28ffd60a0c6f98d0f685f7a245d514241a7`）。

## 6. 判定与门禁

| 命题 | 等级 | 依据 |
|---|---|---|
| `0x3447cec` 的 `x19 = 0x4b13620`（ctx） | **VERIFIED** | §3：`0x3447c78` + `0x3447c7c`，0 级别名 |
| `u64[0x4b13630]` 存在经 OS 复制 helper 的静态间接写链 | **VERIFIED（字节/指令）/ INFERRED（memcpy 语义）** | §4：`0x17eef8c` + `0x17f20c8`，写 `ctx[0..0x28]` 覆盖 `+0x10`；源为事件消息 payload，业务归属未证 |
| 直接 EA=`0x4b13630` 的静态写者与扩展常量 2/4 写 `0x4940588`/`P+0x169a0` | **有界 0 命中** | §5：8,108 候选、608,819 store；有界 0 ≠ 不存在 |
| `P=P2`（`P+0x169a0=0x4940588`）与 `0x4940588` 的 AF/追焦业务归属 | **INFERENCE / UNTESTED** | §4：`0x4b13630` 与 `0x49297c0`/`0x4940588` 无静态别名边；不命名 AF/追焦状态机 |

**结论：`x19` 基址已 VERIFIED 闭合，`ctx+0x10` 的写入机制已定位为 OS 通用消息复制（而非 APP 静态常量初始化），但 `P=P2` 与 AF 归属仍未闭合；门禁（AF 补丁冻结 / 禁止刷写建议 / 真机 NOT TESTED）不变。**

## 7. 唯一下一步（仅静态、有界）

从 §4 已证的 OS 复制链反向追 `0x17eeee8` 的三处事件 `0x17d1` 消息提交者所传 0x30 B payload 的第 3 qword（即 `u64[0x4b13630]` 的实参来源），在 `<=0x400 B` 窗、≤2 级别名口径下判定其能否静态证达 `0x4929be8`/`P2`；在直接写者与业务锚点被证前继续冻结 AF 命名与补丁操作。

## 8. 本轮产物与纪律

新增本文；脚本与原始输出存于 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r36_af_ctx/`。未改 `docs/116`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、旧文档、固件/DAT 原件或 GitHub 仓库；无模拟器、无补丁/打包/SD/真机操作、无图片生成。
