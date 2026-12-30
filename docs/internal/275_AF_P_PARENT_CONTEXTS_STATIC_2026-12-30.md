# 275 — AF P 七处父调用点一层有界向后回溯与单一上层分派器核查（第21轮）

> 口径：**STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED**。只读离线字节与 Capstone 反汇编；不跑模拟器、不补丁/打包、不触碰真机/真实 SD 卡/固件 DAT 原件/刷写路径、不提交或推送 GitHub、不改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 116。
> 证据分级：`VERIFIED` = 本轮落盘字节/反汇编可复查的静态事实；`INFERENCE` = 静态指针链或业务归属推断；`UNTESTED` = 需运行期/真机或未加载切片判定。
> 承接：`docs/270_AF_P_SELECTION_STATIC_2026-12-30.md` §5 唯一下一步；前置 `docs/257`、`docs/261`、`docs/263`。

## 0. 结论摘要

1. **未发现单一上层事件/模式分派器（VERIFIED，有界窗口内）；三路为独立触发路径，P 选择条件未证。** 7 个父调用点分别落在 7 个不同父函数体内，分属三个互不重叠的地址/状态/辅助函数簇；父函数体内无任何 `0x17xx` 事件码立即数、无跨簇调用、无共同直接 BL 调用者；7 个父入口仅以 qword 形式出现在**三张互不相邻的函数指针表** T1/T2/T3 中。
2. **P=P2 不能升级（仍 INFERENCE），AF 补丁继续冻结。** 仅 P2 路径 caller C2（`0x33275b8`）有 VERIFIED 读取事实：`0x3327828 ldr w0,[x0,#0x2dc8]` 读 `0x4940588 = P2+0x169a0` 并与 4 比较；业务归属「AF 门字段/AF 任务」仍是 INFERENCE，且该比较两臂均汇合到 `0x3327a9c`，不构成 P2 必然被选中的证据。
3. **算术勘误沿用 docs/270**：`P3+0x169a0 = 0x47f5830+0x169a0 = 0x480c1d0`；docs/257 的 `0x48bf1d0`、docs/261/263 的 `0x48ec1d0` 均已作废。

## 1. 输入、上限与排除（VERIFIED）

- APP：`E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，base `0x2CCA000`，14,843,904 B / 3,710,976 ins，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`（与任务书一致）。
- 工具链：`C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe`（3.13.17）+ Capstone 5.0.7；脚本与输出目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r21_pparents/`。
- **每处回溯上限**：自 7 个父调用点（BL 至 C1/C2/C3 入口）各向后搜索 ≤`0x400 B` 内的 `stp x29,x30,[sp,#-imm]!` 序言，并以直接 CFG 可达性确认父函数起止；**「明确函数起止」先到即停**（实测父函数距调用点仅 `0x24..0x134 B`）。补充窗口 `[父函数入口-0x400, 父函数入口)` 仅用于负结果交叉核对，不跨函数建全局 CFG。
- **上层核查**：全 APP 4 字节对齐 `BL`/`B` 与 8 字节对齐 qword 字面量扫描到 7 个父入口（3,710,976 words）；对三张指针表另做 ADRP 后 ≤16 ins、literal pool 及 qword 基址引用扫描。
- **排除**：非 4 对齐字面量、ADRP+ADD 物化指针、寄存器间接 `BLR`/`BR`、重定位表、寄存器传递基址、OS/LAZY/PARAM 切片、运行期表索引/动态时序。负结果只在本口径内成立。

## 2. 七处父上下文逐条证据（VERIFIED 静态字节/反汇编；业务归属 INFERENCE）

调用点切片统一取 `[site-0x10, site+0x10)`；父函数 SHA 取 `[父入口, 父函数末指令+4)`。「触发事件码」列均为**无**（父函数内 `movz w?,#0x1000..#0xffff` 命中 0；补充窗口内的 `0x8627..0x862a`、`0x3000/0x300c/0x30a0`、`0x4350`、`0xcccd` 等为数据/错误常量，非 `0x17xx` 事件分派）。

| 标记 / 父调用点 | 原始字节 / 切片 SHA256 | 父函数入口 / 范围 / SHA256 | 上层条件与状态字段（原始字节） | 触发事件码 | 证据等级 |
|---|---|---|---|---|---|
| P1-A `0x32c0b30` → C1 `0x32e0a5c` | `cb7f0094` / `ab49b92ca6fb8b46f68f77e20ebb25094c463e38e1faa9842e05975ba7cbfe26` | `0x32c0ad0`；`0x32c0ad0..0x32c0b34`（0x64 B）/ `c4e81b8742a19c4642df213efc0cbf4ea2a85450f0a99a07a140f2b48239bf95` | `0x32c0b24 c0c200b0 adrp x0,#0x4b19000`；`c1008052 mov w1,#6`；`013c0179 strh w1,[x0,#0x9e]` ⇒ `u16[0x4b1909e]=6`；门控 `bl #0x32e26e0`==0 → `bl #0x32e1454`==1 → `bl #0x32e140c`==0（`0x32c0b14..0x32c0b34` SHA `232de26fe08b8d4e423b90a96a4837d5f4d2b6620913308e1ba697a5034b2972`） | 无 | VERIFIED（字节/写入/分支）；触发语义 INFERENCE |
| P1-B `0x32c0c64` → C1 | `7e7f0094` / `70ee850706b3304440bbbcb8e41beeb47f74e90dc67e60c3bb725b6df376b115` | `0x32c0be8`；`0x32c0be8..0x32c0c68`（0x80 B）/ `a7dcab0fa87999bcafeba47e60b21a222272f8f7e44d4403daf30e7c2a5cadb9` | `0x32c0c58 c0c200b0` / `c1008052` / `013c0179` ⇒ 同半字 `=6`；门控 `bl #0x32e26e0`==0、`bl #0x32e1454`==1、`bl #0x32e2930`==1、`bl #0x32e140c`==0（`0x32c0c48..0x32c0c68` SHA `94d8bf2df9ddb9bb8bd2957864f398f02bf8042ee4e4873206288691d2ebe2de`） | 无 | VERIFIED；触发语义 INFERENCE |
| P1-C `0x32c10b8` → C1 | `697e0094` / `a3084ea51200c828ba63cf93e74c9611ef63668cbafff46a08faeb3f92dc61fb` | `0x32c1080`；`0x32c1080..0x32c10bc`（0x3c B）/ `7f284a90ef95056b2664309058c8e4c195ef392a7f9f7de215a89ece72401dd3` | `0x32c10ac c0c20090` / `c1008052` / `013c0179` ⇒ `u16[0x4b1909e]=6`；`mov w0,#0; bl #0x32e06a8; bl #0x32d7c44; bl #0x32e1454; cmp w0,#1; b.eq`（`0x32c1094..0x32c10bc` SHA `e654fe86f68e75c97624fa528a5230410515f78dd83b1503f4444fd700a1d86e`） | 无 | VERIFIED；触发语义 INFERENCE |
| P2-A `0x32c2d98` → C2 `0x33275b8` | `08920194` / `d72ab0b08b1882e078ee70bf0fa19818bc70bbcdc12ea863c96c83f9d81b9629` | `0x32c2ce8`；`0x32c2ce8..0x32c2d9c`（0xb4 B）/ `d73b71673dc84c73f938212414177aa5f4b13d5b3c1d2519498acf6e3f64294f` | `0x32c2d8c a0c200f0 adrp x0,#0x4b19000`；`61008052 mov w1,#3`；`01500179 strh w1,[x0,#0xa8]` ⇒ `u16[0x4b190a8]=3`；门控 `bl #0x3325ba8`!=0 → `bl #0x33280b8` / `bl #0x3325cb4`!=0（`0x32c2d6c..0x32c2d9c` SHA `19f20817c90a2a3bd93f1c10b85bb7bb1ec5576980a7c15e2d72ee03ffb148f1`）；同函数另写同半字为 5/1/7/2（多值状态机） | 无 | VERIFIED；触发语义 INFERENCE |
| P2-B `0x32c2e7c` → C2 | `cf910194` / `62b22b66a63aee863ce6d62cfa23588fbee43277afce0a8881d730663f946b35` | `0x32c2e3c`；`0x32c2e3c..0x32c2e80`（0x44 B）/ `7ed5e5d585c64758cd61ce16ce2b79924c6fc8d58b75ca755932f87c2e83ecbd` | `0x32c2e44 bl #0x3325bbc; cbz w0,#0x32c2e70`；零分支 `0x32c2e70 a0c200f0` / `61008052` / `01500179` ⇒ `u16[0x4b190a8]=3` 后 `bl #0x33275b8`；非零分支写 `=1` 并 `ret`（`0x32c2e44..0x32c2e80` SHA `d929beba33dc797d20b565ba21829066f5aca39813502915999d9128c8398575`） | 无 | VERIFIED；触发语义 INFERENCE |
| P3-A `0x33f62c8` → C3 `0x33f5e24` | `d7feff97` / `eb2a79f2baa93952b2d3725d0ba86d437df3a9fb1ed8d40d4c833e3f431d1757` | `0x33f62a4`；`0x33f62a4..0x33f62d8`（0x34 B）/ `629911311684b1a3e9cc851bf070a1239bcff68939a8d80206ab513857d64b35` | `0x33f62ac e09f00f0 adrp x0,#0x47f5000` + `00401391 add #0x4d0` + `00604291 add #0x98,lsl#12` + `00604bf9 ldr x0,[x0,#0x16c0]` ⇒ `x0=u64[0x4886b90]`；`39fbff97 bl #0x33f4fa0`；`21008052 mov w1,#1`；`011000b9 str w1,[x0,#0x10]`（`0x33f62ac..0x33f62cc` SHA `848d370770f522694fceacbdabcd278b065f196d09da3f22eae35d738e895112`） | 无 | VERIFIED；触发语义 INFERENCE |
| P3-B `0x33f6aa4` → C3 | `e0fcff97` / `ee1434dc7780581861175899f02614c44d4ee6f6ecba1f8ecc9eb620eeab8eeb` | `0x33f6970`；`0x33f6970..0x33f6ad8`（0x168 B）/ `007d6de49b396557d5099ecc89bb32f04670da514494258329c34a52dd226c71` | 大结构拷贝后：`0x33f6a40 ldr w0,[x19,#0x20]; cmp w0,#1; b.eq` 避开；`0x33f6a4c ldr w0,[x19,#0x8c]; cbnz` 避开；`mov w0,#4; bl #0x33f4fec; cmp w0,#1; b.eq #0x33f6a94`；`0x33f6a94 600a40b9 ldr w0,[x19,#8]`、`1f100071 cmp w0,#4`、`a1feff54 b.ne` ⇒ `mov x0,x19; bl #0x33f5e24`（`0x33f6a54..0x33f6aa8` SHA `65034555e982ae4e0550e3cabb64bb769159f0dc9b6476f693df5d244111678a`；`0x33f6a94..0x33f6aa8` SHA `15390f356cf320498b0a2434877a866dcbfbb792e54b2a6d2c8b4b5d8698f9ff`） | 无 | VERIFIED；触发语义 INFERENCE |

## 3. 单一上层事件/模式分派器核查（VERIFIED 有界负结果）

1. **7 个父入口无直接 BL/B 调用者**：全 APP BL/B/qword 扫描结果均为 `BL=0`、`B=0`、`qword=1`（VERIFIED）。7 条 qword 命中分属**三张互不相邻的表**：
   - T1 `[0x37870e0,0x3787190)`（SHA `e66bee2c89ff9b9fe4ce9e9e096b3b2558bf54eb7d03f456721edaa7219d6d69`）：`0x3787110`→P1-A、`0x3787130`→P1-B、`0x3787160`→P1-C（密集函数指针数组）。
   - T2 `[0x3784700,0x3784780)`（SHA `febe2e6a73a4036e8b5c0b6ed599a117c5ae70eb70b88bd2283fe2c1aeab0774`）：`0x3784730`→P2-A、`0x3784750`→P2-B。
   - T3 `[0x3a22ca0,0x3a22d10)`（SHA `1638bd1149679c1c41bfd1d18f9829cd70ecdd1d6a8d81176d17d88eedb3fc4e`）：`0x3a22cd0`→P3-A（配对字节 `0x99` @`0x3a22cd8`）、`0x3a22ce0`→P3-B（配对 `0xab` @`0x3a22ce8`），为 `(handler_ptr, id)` 结构体数组。
2. **三张表的索引派发点未在有界窗口内识别**：ADRP（每处前向 ≤16 ins，页 `0x3787000`/`0x3784000`/`0x3a22c000`）命中 **0**；`ldr literal` 命中 **0**；表基址 qword 引用仅 1 处 `0x3adaf10` → `0x3a22cb8`（T3 内偏移），且 `0x3adaf000` 页 ADRP 命中 0。故「是否存在按同一事件/模式键索引三张表的单一表驱动分派器」在 STATIC ONLY 有界口径下 **UNTESTED**，不得推断为存在。
3. **状态带与依赖簇互不重叠**：`u16[0x4b1909e]` 的 113 条 `strh` 命中全在 `0x32c0638..0x32c16a8`；`u16[0x4b190a8]` 的 39 条命中全在 `0x32c2be0..0x32c2f78`；两段无交集，P3 两父函数均不写这两半字（docs/270 §2 / `r20_s2_parentcfg.out.txt`，本轮 `r21_s4_window.out.txt` 复核）。7 个父函数 CFG 的 BL 目标分属 `0x32d7xxx/0x32e0xxx`、`0x3325xxx/0x3328xxx`、`0x33f4xxx/0x33f5xxx` 三个不交簇，且无一 BL 到另外两个 caller 入口（C1 `0x32e0a5c`、C2 `0x33275b8`、C3 `0x33f5e24`）。
4. **判定**：**三路为独立触发路径，P 选择条件未证**。本轮未在 ≤`0x400 B` + 明确函数起止的一层向后回溯内找到区分 `u16[0x4b1909e]=6`、`u16[0x4b190a8]=3` 与 C3 `[x0+0x10]=1`/`[x19+8]==4` 的单一上层事件/模式分派器；三个半字/字段的拍摄模式、AF、追焦语义均 **未证**。

## 4. AF 耦合与 P=P2 升级判定

- **VERIFIED 读取事实**（docs/257 §4、docs/270 §3，本轮复核 `r21_s4_window.out.txt`）：C2 内 `0x3327818 00b000d0 adrp x0,#0x4929000`、`0x3327824 60524091 add x0,x19,#0x14,lsl#12`、`0x3327828 00c86db9 ldr w0,[x0,#0x2dc8]` 读 `0x4940588 = P2+0x169a0`，`0x332782c 1f100071 cmp w0,#4`；切片 `0x3327818..0x3327848` SHA `3d6ee61aa160421fd2204393b1e5a6d624bba03902914c77db3b3f2e53cd37f2`。C1/C3 函数体与 7 个父函数窗口对该读取模式 0 命中（有界负结果）。
- **INFERENCE 业务归属**：把 `u32[0x4940588]` 称为「AF 门字段」、把 P2 路径归为 AF/追焦任务链，仅属静态指针耦合推断；`cmp w0,#4` 两臂均汇合到 `0x3327a9c`（非必要门控），无法证明 P2 是运行时实际写入 `u64[ctx+0x3468]` 的最后一次 `0x17d1` 发送者。
- **P=P2 升级判定：不能升级（仍 INFERENCE）**；三路父上下文均未给出「谁最后发 `0x17d1`」的静态时序或唯一模式键，AF 补丁保持冻结。
- **算术勘误（VERIFIED）**：`P3+0x169a0 = 0x47f5830+0x169a0 = 0x480c1d0`，非 `0x48bf1d0`（docs/257）或 `0x48ec1d0`（docs/261/263）。

## 5. 勘误/作废注记（按工程纪律，保留原文、仅追加）

| 文档 | 追加位置（各 +2 行，保留原文） | 作废的具体表述 |
|---|---|---|
| `docs/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md` | 标题下显眼位置 | §3 表 P3+`0x169a0`=`0x48bf1d0` 作废→`0x480c1d0`；§6「静态三选一 INFERENCE」作废→三个独立 caller，谁最后发 `0x17d1` 谁写 `ctx+0x3468` |
| `docs/261_AF_GATE_EVENT17E6_DOWNSTREAM_STATIC_2026-12-30.md` | 标题下显眼位置 | §1 表 P3+`0x169a0`=`0x48ec1d0` 作废→`0x480c1d0`；§6「静态三候选之一」作废→三个独立 caller，谁最后发 `0x17d1` 谁写 `ctx+0x3468` |
| `docs/263_AF_STATE_ALIAS_WRITERS_STATIC_2026-12-30.md` | 标题下显眼位置 | §1 表 P3+`0x169a0`=`0x48ec1d0` 与 §4/§5/§6「静态三选一」作废→三个独立 caller，谁最后发 `0x17d1` 谁写 `ctx+0x3468` |

## 6. 负结果边界与唯一下一步

- **边界**：未建全局 CFG、未追表索引运行期键值、`BLR`/`BR` 间接调用与 OS/LAZY/PARAM 切片、未做动态时序或真机验证；「0 命中 ≠ 不存在」，三张指针表的上层索引派发点仍 UNTESTED。
- **唯一下一步（STATIC ONLY，有界可判定）**：以已定位的 T1/T2/T3 三张函数指针表为起点，围绕唯一表基址 qword 引用 `0x3adaf10`（→`0x3a22cb8`）及 T1/T2 近邻区做 ≤`0x400 B` 有界回溯，判定是否存在单一表驱动派发器能够索引三张表并读出其事件/模式键；在此之前**不升级 P=P2、不猜测 AF/追焦归属、不生成补丁或真机动作**。

## 7. 本轮产物

- 本文：`E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/275_AF_P_PARENT_CONTEXTS_STATIC_2026-12-30.md`（UTF-8 无 BOM / LF）。
- 脚本与输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r21_pparents/r21_{common,s1_parents,s2_upper,s3_tables,s4_window}.py` 与对应 `*.out.txt`。
- 另在 `docs/257`、`docs/261`、`docs/263` 显眼位置各追加中文勘误注记；未追加 116，未改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md`。
