# 367 · `[x20,#0xc7a]` UNRES 索引候选跨窗闭合（v7.30，STATIC ONLY，2026-12-31）

> **纪律与分级**：仅 host 只读静态字节 + Capstone 5.0.7 反汇编；**STATIC ONLY / X-H2S v7.30**，**真机 NOT TESTED**。单窗 `<=0x400 B`，不建全局 CFG；不跑模拟器、不补丁/打包/写 SD、不触真机或固件 DAT 原件、不改旧文档/`116`/状态文件、不提交推送。证据分级：`VERIFIED`（静态字节/反汇编与有界值流）、`CONFLICT`（与既有记载冲突）、`UNTESTED`（有界未覆盖/业务归属未证）。**有界 0 命中 ≠ 全局不存在**；严禁命名 AF/追焦业务语义，严禁输出补丁地址或刷写建议；AF 归属未证、补丁冻结与真机 NOT TESTED 均不变。
> **承接**：`docs/366` §3 的 3 条 UNRES 索引候选与 §4 的 `#0xc68..#0xd4f` 连续字节数组；基线只读 `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`（98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，VA == 文件偏移）；Python `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。

## 1. 有界跨窗寄存器/栈值流补证方法（VERIFIED）

在 `docs/366` 的窗内传播基础上，按连续 `0x400 B` 窗顺序**携带**寄存器值集、污点集、栈指针增量 `sp_off` 与 `sp/wsp` 相对栈槽值集跨窗传播（每窗仍只读 `<=0x400 B`；`ret` 清空状态、`bl/blr` 清空调用者保存寄存器 `x0..x18`，不建全局 CFG、不做跨函数摘要）。覆盖 APP `0x2cca000..0x3af2000`、OS `0x1421000..0x1f96710`、LAZY `0x4ff7000..0x5e1a000`、HEAD `0x0..0x1421000` 共 **61,318 窗 / 12,371,182 条指令**（APP 14,496/3,179,179；OS 11,734/2,311,485；LAZY 14,476/3,019,709；HEAD 20,612/3,860,809）。目标字节 `0x4a5b43a`（`x20=0x4a5a7c0` + `#0xc7a`，基线静态字节 `0x00`）；对照数组区间 `0x4a5b428..0x4a5b51f`。

## 2. 3 条 UNRES 索引候选解析结论（VERIFIED 排除；原 UNTESTED 闭合）

| VA | 原始字节 | 指令 | 窗（≤0x400 B）SHA256 | 跨窗基址/索引域与 EA 界 | 结论 |
|---|---|---|---|---|---|
| `0x33742d0` | `006b7c78` | `ldrh w0, [x24, x28]` | `0x3374000..0x3374400`：`6638ee4aa915ad9f1ab8f2fb05e5eefbdda7d02aa6dc70806baf64234475418c` | `0x3374234 38b700f0 adrp x24,#0x4a5b000` + `0x3374238 18831491 add x24,x24,#0x520` ⇒ `x24=0x4a5b520`；`0x3374220 140080d2 mov x20,#0`，`0x33742ec 94060091 add x20,x20,#1`，`0x33742f4 9f0204f1 cmp x20,#0x100` ⇒ `x20∈[0,0xff]`；`0x33742ac 9c02148b add x28,x20,x20` ⇒ `x28=2*x20∈[0,0x1fe]`；EA `=0x4a5b520+2*x20∈[0x4a5b520,0x4a5b720)`，最小 EA 高于 `0x4a5b43a` `0xe6`；命中需 `x28=-0xe6`，不可能 | **VERIFIED 排除**（独立 u16 缓冲；配对写者 `0x33742b8 806b3878 strh w0,[x28,x24]` 同窗同域） |
| `0x347ae2c` | `21786078` | `ldrh w1, [x1, x0, lsl #1]` | `0x347ac00..0x347b000`：`9639813c725342972c9357963e37b8812b7caffe4b38b6f15c1fe707fd86f314` | `0x347ae24 01af00d0 adrp x1,#0x4a5c000` + `0x347ae28 21003d91 add x1,x1,#0xf40` ⇒ `x1=0x4a5cf40`；`0x347ae08 003c4092 and x0,x0,#0xffff` ⇒ `x0∈[0,0xffff]`；EA `=0x4a5cf40+2*x0∈[0x4a5cf40,0x4a6cf3e)`，最小 EA 高于目标 `0x1b906` | **VERIFIED 排除** |
| `0x347aee4` | `02783578` | `strh w2, [x0, x21, lsl #1]` | `0x347ac00..0x347b000`：`9639813c725342972c9357963e37b8812b7caffe4b38b6f15c1fe707fd86f314` | `0x347aedc 00af00d0 adrp x0,#0x4a5c000` + `0x347aee0 00003d91 add x0,x0,#0xf40` ⇒ `x0=0x4a5cf40`；`0x347ae00 153c0012 and w21,w0,#0xffff` + `0x347aed4 b57e4093 sxtw x21,w21` ⇒ `x21∈[0,0xffff]`；EA `=0x4a5cf40+2*x21∈[0x4a5cf40,0x4a6cf3e)`，最小 EA 高于目标 `0x1b906`（`w2=0x347aed8 e203024b neg w2,w2` 派生，非 `wzr` 清零） | **VERIFIED 排除**（与 `0x347ae2c` 构成同表 u16 读/写对） |

3 条候选全部解析为**异对象非负索引访存**，`0x4a5b43a` 的读取者/清除者 UNRES 数由 `3 → 0`；`CONFLICT 0` 条（与 `docs/366` 已 VERIFIED 事实无冲突，属 `UNTESTED → VERIFIED` 补证闭合）。

## 3. `0x4a5b43a` 读取者/清除者命中数（VERIFIED 有界统计）

| 项 | 命中数 | 明细 |
|---|---|---|
| `ldrb`/`ldr`/`ldrh` 读取 `0x4a5b43a` | **0** | 4 区 61,318 窗跨窗寄存器+栈传播，含 3 条 UNRES 索引域闭合 |
| `strb wzr` / 写 0 清除 `0x4a5b43a` | **0** | #0xc7a 本身无 `wzr` 清除；`strh` 半字跨格核对亦 0 |
| 基于该字节的 `tbz`/`tbnz`/`cmp`/`tst` 判定 | **0** | 污点传播不进入条件判定 |
| `strb` 已知写者 | **2** | `0x33277a8 80ea3139 strb w0,[x20,#0xc7a]`（窗 `0x3327400` SHA `089c0c2279aec37b5d432001c0634c8662be8c1d1dcf6de3c0daeb2e782e3bdf`）；`0x3327838 81ea3139 strb w1,[x20,#0xc7a]`（`w1=1`，窗 `0x3327800` SHA `55a58509c66f57cc8463804008aad44ed09470b5e8c73ffbf6beaf29fe53c358`） |

正对照：同一解析器解析出上述 2 条写者及 `#0xc76/#0xc77/#0xc78` 等邻格访存，非检测器失效。

## 4. `#0xc76/#0xc77/#0xc78` 的 `strb wzr` 与数组语义核对（VERIFIED）

字节界换算：`0x4a5a7c0 + #0xc68 = 0x4a5b428`；`+ #0xd4f = 0x4a5b50f`；派发所述上端 `0x4a5b51f` 对应 `#0xd5f`（`0x4a5b428..0x4a5b51f` 与 `#0xc68..#0xd4f` 相差 1 格，二者均覆盖以下 3 格）。

| VA | 原始字节 | 指令 | 窗 SHA256 | 有效地址 / 判定 |
|---|---|---|---|---|
| `0x3327760` | `9fda3139` | `strb wzr, [x20, #0xc76]` | `089c0c22…e782e3bdf` | `0x332775c 74c64491 add x20,x19,#0x131,lsl #12` ⇒ `x20=0x4a5a7c0`；EA `0x4a5b436` |
| `0x3327958` | `bfde3139` | `strb wzr, [x21, #0xc77]` | `55a58509…fe53c358` | `0x33278cc 95c64491 add x21,x20,#0x131,lsl #12`（此时 `x20=0x49297c0`）⇒ `x21=0x4a5a7c0`；EA `0x4a5b437` |
| `0x332795c` | `bfe23139` | `strb wzr, [x21, #0xc78]` | `55a58509…fe53c358` | 同上 `x21=0x4a5a7c0`；EA `0x4a5b438` |

3 条清零格均落在与 `#0xc7a`（`0x4a5b43a`）**同一连续字节数组**内，且紧邻 `#0xc7a` 左侧（`#0xc76/#0xc77/#0xc78` 与 `#0xc7a` 间隔 `#0xc79`），支持"`#0xc7a` 是连续数组中的一格"的字节级结论（**VERIFIED**）；但 `#0xc7a` 无 `wzr` 清零，且数组与格位的业务语义仍 **UNTESTED**。相邻半字清零 `0x3327858 7f023979 strh wzr,[x19,#0x1c80]` 解析 EA `0x4a5b480`，不覆盖目标。

## 5. 判定与门禁

| 命题 | 等级 | 依据 |
|---|---|---|
| 3 条 UNRES 索引候选均不覆盖 `0x4a5b43a` | **VERIFIED** | §2 基址与索引非负域闭合 |
| `0x4a5b43a` 读取者 / `wzr` 清除者命中数 | **0 / 0（有界）** | §3，61,318 窗跨窗传播 |
| `#0xc76/#0xc77/#0xc78` 清零在同一连续字节数组语义内 | **VERIFIED** | §4，同一 `0x4a5a7c0` 基址与相邻格 |
| `0x4a5b43a` 业务命名（AF/追焦状态机） | **UNTESTED / 不可闭合** | 非纯布尔字节、连续数组、作者侧 `0x4940588` 多值状态未命名（docs/257/325/366） |

**门禁不变**：AF 归属未证、补丁冻结、禁止输出补丁地址与刷写建议、真机 NOT TESTED。**有界 0 命中 ≠ 全局不存在**：未覆盖跨 `0x400 B` 窗的长程函数间寄存器/栈 spill、运行期 `blr` 回调、未建 CFG 的间接跳转、DMA/硬件写与未对齐别名。

## 6. 唯一下一步（仅静态、有界）

在 `0x4940588` 作者侧业务锚点与读取侧闭合前，保持 AF 命名与补丁冻结；唯一下一步是仅静态、有界地追查 `0x4940588` 的作者侧业务锚点（不命名 AF/追焦状态机、不输出补丁地址、不触真机或原件）。

## 7. 本轮产物

目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r58_c7a_index/`：`r58_dump.py`/`r58_dump.out.txt`、`r58_candidates.py`/`r58_candidates.json`/`r58_candidates.out.txt`、`r58_cross.py`/`r58_cross.log`/`r58_{APP,OS,LAZY,HEAD}.json`、`r58_write_doc.py`。新增本文；未改 `docs/116`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、旧文档、基线镜像或 GitHub 仓库。
