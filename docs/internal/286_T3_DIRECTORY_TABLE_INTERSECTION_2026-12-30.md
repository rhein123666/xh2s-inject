# 286 — T3 目录派发器 `0x33f4e14` 表基有界枚举与 T1/T2/BSS 交集闭合（第22轮）

> 口径：**STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED**。仅离线字节读取与 Capstone 5.0.7 线性反汇编；不跑模拟器、不补丁/打包、不写 SD/原件、不触真机/刷写路径、不提交或推送 GitHub、不改 `116/CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 旧文档。
> 证据分级：`VERIFIED` = 本轮落盘字节/反汇编可复查静态事实；`INFERENCE` = 静态指针链或业务归属推断；`UNTESTED` = 需运行期/真机或未加载切片判定。
> 承接：`docs/278_TABLE_DISPATCHER_STATIC_2026-12-30.md` §6 唯一下一步；前置 `docs/275_AF_P_PARENT_CONTEXTS_STATIC_2026-12-30.md`。

## 0. 结论摘要

1. **枚举表基数量（VERIFIED）**：目录邻域 `[0x3adae58,0x3adaf80)` 共 **37 个 qwords / 31 个互异 APP 指针表基**；以 `0x3adaf00` 为基的 `w1∈[0,16)` 触达 16 项（10 个 APP 指针、2 个小整数、4 个零），以 `0x3adaf10` 为基的 `w1∈[0,14)` 触达 14 项（9 个 APP 指针、2 个小整数、3 个零）。其中仅 **2 张**为带 `0x170` 终止 sentinel 的 `0x33f4e14` 16 字节记录表：`0x3a22b20`（16 条，`w1=1` @`0x3adaf00`）、`0x3a22cb8`（13 条，`w1=2` @`0x3adaf00` / `w1=0` @`0x3adaf10`）。
2. **交集结论（VERIFIED，有界口径）**：两套派发器 `0x32a0b70` 与 `0x33f4e14` **共享任一表/键 = NO**：目录项/表基/记录 handler 与 T1 `0x3787090`、T2 `0x37846a8`、BSS 键表 `0x4af3f38`/`0x4b19068` 的指针交集为 0；两张有效 T3 表的 15 个数据键与 T1/T2 控制字节索引域及 BSS 半字静态写者值域交集均为空。`P=P2` 与 AF/追焦业务归属继续 **INFERENCE**，不升级、不提补丁地址或真机动作。
3. **派生勘误（VERIFIED）**：`docs/278` §4 的 `x20=0x4c9d08` 应为 **`0x4c90d08`**（`0x4c90000+0xd08`）；且 `0x33f6f3c` 的 `x0=0x3adaf10` 是目录基、`w1=u32[0x4a5cce8]` 是目录索引、而 `w2` 才是事件键，278 §4 对 `w1` 的语义表述需按本文 §2 订正。

## 1. 输入、工具与扫描上限（VERIFIED）

- APP：`E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，APP_BASE `0x2CCA000`，14,843,904 B（end `0x3AF2000`），SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- 工具链：`C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7；脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r22_t3_closure/r23_{common,s1_directory,s2_dispatcher_inputs,s3_w1_sources,s4_tables,s5_intersection,s6_semantic_and_sha}.py` 与对应 `*.out.txt`。
- **有界范围**：目录窗口 `[0x3adae58,0x3adaf80)` = 37 qwords（SHA `d4a7f19820a2b755bf3b06bab7a925ff5ffae56e7d56be2df915f89143a42a9e`）；每表线性扫描上限 **32 条 ×16 B = 0x200 B**（遇 `key=0x170` 或 handler 非 APP 停）；全 APP 4 字节对齐 ADRP 页扫描 + 8 字节对齐 qword 字面量全镜像扫描（仅数据字面量，非无界 CFG）；BSS 键表位于 APP end 之外，落盘无字节。未建全局 CFG，未求值 BSS 运行期值，未追 `BLR`/`BR` 动态目标。

## 2. `0x33f4e14` 的索引/边界/步长与两路入参（VERIFIED）

- 本体 `[0x33f4e14,0x33f4e84)`（SHA `eb0b5ff8e0c6040922941362681aa652393546cea210590615ad91957f3ea175`）：`0x33f4e14 c00200b4 cbz x0`（空目录返回 0）；`0x33f4e18 005861f8 ldr x0,[x0,w1,uxtw #3]`（目录项 **8 B qword**，`w1` 零扩展 u32 索引，无显式上界检查）；`0x33f4e1c cbz x0`（空表返回 0）；`0x33f4e24 mov w6,#0`；`0x33f4e30 c47c7cd3 ubfiz x4,x6,#4,#0x20` + `0x33f4e34 add x4,x0,x4` ⇒ **记录步长 16 B**；`0x33f4e38 ldr w5,[x4]`（低 32 位键）；`0x33f4e3c cmp w5,#0x170` + `0x33f4e40 ccmp w5,w2,#4,ne` ⇒ 匹配 `key==0x170` 或 `key==w2`；`0x33f4e48 ldr x4,[x4,#8]`（handler）；`0x33f4e60 blr x4`（`w0=w2, x1=x3`）。故记录格式为 `{u32 key, u32 pad, u64 handler}`，`0x170` 为终止 sentinel（对应 handler=0）。
- **入参路 1 `0x33f6f1c`**（SHA `4d9fbab67eafc1facac9f89e34c448f2358c4a36ab8d98ec3a4b40776f2d0ad2`）：`0x33f6f24 mov w2,w0`；`0x33f6f2c add x3,x0,#0xce8`（`0x4a5cce8`）；`0x33f6f30 str w2,[x3,#4]`（写 `0x4a5ccec`）；`0x33f6f34 mov x3,x1`；`0x33f6f38 ldr w1,[x0,#0xce8]`（**`w1=u32[0x4a5cce8]` 目录索引**）；`0x33f6f3c adrp x0,#0x3ada000` + `0x33f6f40 add x0,x0,#0xf10`（**`x0=0x3adaf10` 目录基**）；`0x33f6f44 bl 0x33f4e14`（`w2=入参 w0` 为事件键）。`0x4a5cce8` 在全 APP 精确 ADRP+MEM 扫描中仅见该处 `ldr`，**无直接 `str` 写者（UNTESTED 运行期值，BSS 零初始化候选）**。
- **入参路 2 `0x33f4bb0..0x33f4c14`**（SHA `d0702d3b85c167fc013aa08013814b61c5461832d0fc1beddb7ed23d4e031159`）：`0x33f4bdc adrp x21,#0x3ada000` + `0x33f4be0 add x21,x21,#0xf00`（`x0=0x3adaf00`）；`0x33f4bb0 str wzr,[x0,#0xd08]`（`0x4c90d08=0`）；`0x33f4bd4 add x20,x20,#0xd08`；`0x33f4c08 ldr w1,[x20]`（**`w1=u32[0x4c90d08]`**）；`0x33f4bf4..0x33f4bfc ldrh w2,[x19,#8]; sub w2,w2,#1,lsl #12; sub w2,w2,#0x467`（事件键）；`0x33f4c10 bl 0x33f4e14`。全 APP 精确写者集合：`0x33f4bb0` 与 `0x33f4ca0` 写 `0`，`0x33f4c90`（`mov w1,#1; str w1,[x0,#0xd08]`，SHA `5ce87277e8161999ac00d651ef99606d7ac98b61d95840ebc855251acbfd86c4`）写 `1` ⇒ **`w1∈{0,1}`（静态写者值域 VERIFIED；`w1=0` 时目录 [0]=0 直接返回）**。278 §4 称 `w1=2` 选中 `0x3adaf10` 属目录布局事实，但本轮静态写者集合未见 `w1=2`，运行期是否存在其他写者属 UNTESTED。
- **结构化上界**：`0x3adaf00` 起 `[0x3adaf00,0x3adaf80)` 为 16 qwords，`0x3adaf10` 起为 14 qwords；`w1` 越过窗口即进入未分类数据区（非有界证明）。

## 3. 有界枚举表基与逐条交集判定（VERIFIED / CONFLICT / UNTESTED）

- 目录布局：`0x3adae58..0x3adaef8` 为 21 个 16 B 记录表基（键族 `0x157d..0x1610`，由相邻派发器 `0x33b9794` 以 `0x1610` 消费，非 `0x33f4e14` 两路入参可达）；`0x3adaf00` 为 0 分隔；`0x3adaf08=0x3a22b20`、`0x3adaf10=0x3a22cb8`；`0x3adaf18..0x3adaf78` 为 4 组 `{u64 index, u64 handler}` 元数据数组与 4 个代码指针（`0x33f7a48/0x33f7af4/0x33f7bb0/0x33f7a10`）交替，非 16 B 记录表。

| 索引/目录项 | 原始字节 / 表基 | 类型与有效记录 | 与 T1/T2/BSS 交集 | 判定 |
|---|---|---|---|---|
| `0x3adaf00` `w1=0`(f00) | `0000000000000000` | 空项（与 T1/T2 `x25[0..1]` 的零值数值相同，非共享表） | 无（零值伪命中） | VERIFIED |
| `0x3adaf08` `w1=1`(f00) | `202ba20300000000` → `0x3a22b20` | 16 B 记录表，15 条数据 + `0x170` sentinel @`0x3a22c10`；有效 `[0x3a22b20,0x3a22c20)` SHA `a357691bbb9f2750bc36e549317a4cfb7236d73d334c7c8f2c93b8a03ce2a716`；键 `0x48/0x98/0x99/0x9a/0xaa/0xab/0xac/0xad/0xaf/0xb0/0xb1/0xb2/0xcd/0xf8/0xf9`；handler 均 `0x33f4b74` | 指针 0；键与 T1/T2 控制字节域、BSS 写者域均空 | VERIFIED（无交集） |
| `0x3adaf10` `w1=2`(f00) / `w1=0`(f10) | `b82ca20300000000` → `0x3a22cb8` | 16 B 记录表，12 条数据 + `0x170` sentinel @`0x3a22d78`；有效 `[0x3a22cb8,0x3a22d88)` SHA `f04ae811492d131c80616e7af405555e6beb3832da35b7c1b9d961fc8651b3ee`；键 `0x48` 缺、含 `0x98/0x99/0x9a/0xaa/0xab/0xac/0xad/0xaf/0xb0/0xb1/0xb2/0xf8`；handler `0x33f5068..0x33f6c60`（含 P3-A `0x33f62a4`、P3-B `0x33f6970`） | 指针 0；键与 T1/T2 控制字节域、BSS 写者域均空 | VERIFIED（无交集） |
| `w1=3,6`(f00) / `w1=1,4`(f10) | `1900000000000000` / `0100000000000000` | 小整数，非 APP 指针 | 无 | VERIFIED（非表） |
| `w1=4,7,10,13`(f00) / `w1=2,5,8,11`(f10) | `0x33f7a48/0x33f7af4/0x33f7bb0/0x33f7a10` | 代码指针（`stp x29,x30,...` 序言） | 无 | VERIFIED（非表） |
| `w1=5,8,11,14`(f00) / `w1=3,6,9,12`(f10) | `0x3adaf30/0x3adaf48/0x3adaf60/0x3adaf78` | `{u64,u64}` 元数据数组（非 16 B 键表；首键 `0x0/0x1` 与 BSS 写者集合数值碰撞但非 T3 键表） | 指针 0；键 0/1 属元数据非共享键 | VERIFIED（非表） |
| `dir[0..20]` `[0x3adae58,0x3adaf00)` | 21 个表基 `0x3a21ad0..0x3a22ad8` 等 | 16 B 记录表族，键 `0x157d..0x1610`，无 `0x170` sentinel（32 条上限内）；与 `0x33b9794` `cmp w0,#0x1610` 对应 | 指针 0；键全部 ≥`0x157d`，与 T1/T2/BSS 域空 | VERIFIED（相邻家族，非两路 `w1` 可达） |
| 全 31 个 table_base + 109 个 handler | 8 对齐 qword 全 APP 扫描 | T1 `0x3787090` 仅 `0x3789b48` 1 处字面量；T2 `0x37846a8` 仅 `0x3789b70` 1 处；BSS `0x4af3f38`/`0x4b19068` 0 处 | 与目录/记录 handler 完全不交 | VERIFIED（无交集） |
| 运行期 `w1` 取值与 `0x4a5cce8` 写者 | BSS，APP end 外 | 落盘无字节 | 无法证明运行期可达性 | UNTESTED（非 CONFLICT） |

- **数值碰撞审计（VERIFIED，非共享键）**：`0x3a22b20`/`0x3a22cb8` 的 `0x98/0xac/0xf8/0x48` 与 T1/T2 x24 控制字节数组原始偶字节有数值碰撞（`0x98/0xac/0xf8` @T1 `0x400 B` 窗口、`0x48/0xac` @T2 `0x100 B` 窗口），但 `x25[41]` 的落盘非零指针索引仅 `0x02..0x16`（T1）/ `0x02..0x17`（T2），≥`0x18` 越出 41 项数组，故碰撞不构成共享索引键；T1/T2 实际命中 `b0` 为 `{0x10,0x14,0x1a}` / `{0x11,0x15}`（docs/278 §3）。
- **CONFLICT**：本轮 **0 条**；未发现与 278/275 的实质矛盾（仅 278 §4 的 `0x4c9d08` 算术与 `w1` 角色属表述订正，见 §0.3）。

## 4. 最后有界判定与证据分布

- **判定**：`0x32a0b70` 与 `0x33f4e14` 是否共享任一表/键 ⇒ **NO（有界静态 VERIFIED）**。指针、表基、handler、语义键域四层均为空交集；`P=P2` 与 AF/追焦业务归属继续 **INFERENCE**，不升级、不提补丁地址或真机动作。
- **证据分布**：§3 逐条表共 9 行 ⇒ `VERIFIED` 8 行（覆盖目录 37 qword、31 个表基、2 张有效 T3 表全记录、两路入参与写者集合、全 APP 4 个目标字面量扫描、15 个 SHA 切片）、`CONFLICT` 0 行、`UNTESTED` 1 行（`0x4a5cce8` 运行期/BSS 写者及 `w1` 运行期值域）；`INFERENCE` 保持 P=P2 业务归属不变。
- **负结果限制**：扫描上限为目录 `[0x3adae58,0x3adaf80)` + 每表 32 条 + 4/8 对齐字面量/ADRP 扫描，**0 命中 ≠ 不存在**；未建全局 CFG、未求值 BSS 运行期值、未追 `BLR`/`BR` 与 OS/LAZY/PARAM 切片。

## 5. 唯一下一步（STATIC ONLY，有界）

以本轮 UNTESTED 的 `w1` 索引链为唯一对象：对 `0x4a5cce8`（调用路 1）与 `0x4c90d08`（调用路 2）做全 APP 有界别名/写者闭包（含 ADRP+ADD 后零偏移 `str`、寄存器传递基址、以及 `0x3adaf30/48/60/78` 四组元数据数组的写者），判定 `w1` 是否可能 >2 从而越出 `0x3adaf08/0x3adaf10` 两张有效表；在此之前继续冻结 P=P2 升级、补丁与真机动作。

## 6. 本轮产物

- 本文：`E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/286_T3_DIRECTORY_TABLE_INTERSECTION_2026-12-30.md`（UTF-8 无 BOM / LF）。
- 脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r22_t3_closure/r23_{common,s1_directory,s2_dispatcher_inputs,s3_w1_sources,s4_tables,s5_intersection,s6_semantic_and_sha}.py` 与对应 `*.out.txt`。未追加 116，未改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 旧文档，未提交 GitHub。
