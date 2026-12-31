# 348 · P3 上游索引与 code=0xf8/0x99 调用链有界反查（v7.30，STATIC ONLY，2026-12-31）

> **纪律与分级**：仅 host 只读静态字节 + Capstone 5.0.7 反汇编；**STATIC ONLY / X-H2S v7.30**，**真机 NOT TESTED**。每解码窗 ≤`0x400 B`（`0x400` 对齐）、≤2 级别名/直接调用回溯，不建全镜像无界 CFG；不跑模拟器、不补丁/打包/写 SD、不触真机或固件 DAT 原件、不改旧文档/`116`/状态文件、不提交或推送 GitHub、不生成图片。分级：`VERIFIED`（静态字节/反汇编/有界别名与调用扫描/有界负结果）、`CONFLICT`（与既有有界结论冲突）、`UNTESTED`（有界未覆盖/运行期/业务归属）。**有界 0 命中 ≠ 运行期不存在**；不强行闭合、不命名业务语义、严禁命名 `0x4940588` 为 AF/追焦状态机。
> **承接**：`docs/347_P3_PARENT_TABLE_STATE_WRITERS_2026-12-31.md` §5 唯一下一步；沿用 `docs/325`–`347` 已证结论。

## 1. 基线、工具链与产物（VERIFIED）

- 基线：`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，VA == 文件偏移，只读；Python `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。
- 新建 UTF-8 无 BOM/LF `docs/348_P3_CODE_UPSTREAM_2026-12-31.md`（创建前已确认同名不存在）；脚本与输出 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r48_p3_code/`（`lib48.py`、`s1_windows`、`s2_scan`、`s3_ea`、`s4_chain`、`s5_callers`、`s6_lits`、`s7_table`、`s8_anchors`、`s9_final` 及各 `.out.txt`）。
- 检索口径：全镜像 4 B 对齐字面量扫描 + ADRP 页 `0x4a5c000`/`0x3ada000`/`0x4c90000` 的 475 条命中按同窗 ADRP+1 有效地址（EA）解析；全镜像 PC-相对 `BL/B` 直接调用扫描。所有解码均限制在单个 `0x400 B` 窗内。

## 2. 上游一：`0x4a5cce8`（`0x33f6f38` 读取）的合法来源（VERIFIED 有界 0 写者；UNTESTED）

| VA | 原始字节 | 指令 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x33f6f1c` | `fd7bbfa9` | `stp x29,x30,[sp,#-0x10]!`（函数入口；`w0`=入参 code） | `2c486f6c1e8ed4dd5dfdb5133a12973cf78940126acd80b8f5a86cabed99eb3a`（窗 `0x33f6c00`） | VERIFIED |
| `0x33f6f24` | `e203002a` | `mov w2, w0` | 同上 | VERIFIED |
| `0x33f6f28` | `20b300d0` | `adrp x0, #0x4a5c000` | 同上 | VERIFIED |
| `0x33f6f2c` | `03a03391` | `add x3, x0, #0xce8` → `0x4a5cce8` | 同上 | VERIFIED |
| `0x33f6f30` | `620400b9` | `str w2, [x3, #4]` → 写 `0x4a5ccec`（**非** `0x4a5cce8`） | 同上 | VERIFIED |
| `0x33f6f38` | `01e84cb9` | `ldr w1, [x0, #0xce8]` → 读 `0x4a5cce8` | 同上 | VERIFIED |
| `0x4a5cce8` | `00000000` | 静态数据（同窗 `0x4a5cce4..0x4a5ccf0` 全 0） | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`（窗 `0x4a5cc00`） | VERIFIED |
| `0x33f5530` | `02ec4cb9` | `ldr w2, [x0, #0xcec]`（读 `0x4a5ccec`） | `08b4ab23e17f61d284bca5132312304ea96d7d55eba6b76cc6965c9376f01094`（窗 `0x33f5400`） | VERIFIED |
| `0x33f6c10` | `02ec4cb9` | `ldr w2, [x0, #0xcec]`（读 `0x4a5ccec`） | `2c486f6c1e8ed4dd5dfdb5133a12973cf78940126acd80b8f5a86cabed99eb3a` | VERIFIED |

- **判定（VERIFIED 有界负结果）**：4 B 对齐字面量 `0x4a5cce8`/`0x4a5ccec` 全镜像 **0 命中**；475 条 ADRP 命中中，落到 `0x4a5cce8` 的仅地址计算 `0x33f6f28/2c`（且其后Store偏移 `#4` 指向 `0x4a5ccec`），**精确 `str* [0x4a5cce8]` 写者 0 条**；`0x4a5ccec` 唯一有界写者为 `0x33f6f30`。故 `0x33f6f38` 读取的 `w1` 在静态镜像中恒为 `0`（字节 0）；运行期是否存在其他写入/别名 **UNTESTED**。

## 3. 上游二：`0x3adaf10`/`0x3adaf00` 指针数组索引 `w1`（VERIFIED 有界；运行期 UNTESTED）

| VA | 原始字节 | 指令 / 数据 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x33f6f3c` / `0x33f6f40` | `20370090` / `00403c91` | `adrp x0,#0x3ada000` + `add x0,x0,#0xf10` → `0x3adaf10`（唯一） | `2c486f6c1e8ed4dd5dfdb5133a12973cf78940126acd80b8f5a86cabed99eb3a` | VERIFIED |
| `0x3adaf08` / `0x3adaf10` | `202ba20300000000` / `b82ca20300000000` | `0x3a22b20` / `0x3a22cb8`（`0x3adaf00=0`） | `1687436b047b9ddb07fe2c00fe9a7da43d258660809397c2490d12dd5b23d039`（窗 `0x3adaf00`） | VERIFIED |
| `0x33f4bdc` / `0x33f4be0` | `353700d0` / `b5023c91` | `adrp x21,#0x3ada000` + `add x21,x21,#0xf00` → `0x3adaf00`（唯一） | `f5a20d2ead0c2eb108c6ffb2336674272b32fb68a8374664b891f4d36c85cc65`（窗 `0x33f4800`） | VERIFIED |
| `0x33f4c08` / `0x33f4c10` | `810240b9` / `81000094` | `ldr w1,[x20]`（`x20=0x4c90d08`）+ `bl 0x33f4e14`（`x0=x21=0x3adaf00`） | `62c2e164ea4bc1927e355a88d42cea5bff062564d6fe8b0082c0f2165fbe4b33`（窗 `0x33f4c00`） | VERIFIED |
| `0x33f4bb4` | `1f080db9` | `str wzr,[x0,#0xd08]`（`0x4c90d08` 初始化 0） | `f5a20d2ead0c2eb108c6ffb2336674272b32fb68a8374664b891f4d36c85cc65` | VERIFIED |
| `0x33f4c94` / `0x33f4c98` | `21008052` / `01080db9` | `mov w1,#1` + `str w1,[x0,#0xd08]`（`0x4c90d08=1`） | `62c2e164ea4bc1927e355a88d42cea5bff062564d6fe8b0082c0f2165fbe4b33` | VERIFIED |
| `0x33f4ca4` | `1f080db9` | `str wzr,[x0,#0xd08]`（`0x4c90d08=0`） | `62c2e164ea4bc1927e355a88d42cea5bff062564d6fe8b0082c0f2165fbe4b33` | VERIFIED |
| `0x4c90d08` | `00000000` | 静态数据（同窗 `0x4c90d04..0x4c90d10` 全 0） | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`（窗 `0x4c90c00`，全零窗与 `0x4a5cc00` 同 SHA） | VERIFIED |

- **`0x3adaf10` 路径（VERIFIED）**：`w1` 来自 `0x33f6f38 ldr w1,[x0,#0xce8]`；静态 `w1=0` ⇒ `0x33f4e18 ldr x0,[x0,w1,uxtw #3]` 取 `0x3adaf10` = `0x3a22cb8`（P3 父槽表，与 `docs/347` §2 一致）。`w1=0` 以外取值 >2 级写者范围 **UNTESTED**。
- **`0x3adaf00` 路径（VERIFIED）**：`w1` 来自 `[0x4c90d08]`，精确合法写者三处（`0x33f4bb4`=0、`0x33f4c90/98`=1、`0x33f4ca0/a4`=0），故有界合法 `w1∈{0,1}`，对应 `0x3adaf00`(null) 与 `0x3adaf08`=`0x3a22b20`（15 项 code→thunk 表）。**`w1=2`（取 `0x3adaf10` P3 父槽表）在本口径下 0 写者**；`0x33f4c04 ldr x3,[x19,#0x10]` 与 `0x33f4bf4` 的 `w2` 派生仅作 `0x33f4e14` 的 `code`/`x3` 入参，**UNTESTED** 运行期取值。无 CONFLICT。

## 4. 上游三：`code=0xf8`/`0x99` 传入 `0x33f6f20`/`0x33f4e14` 的调用链（VERIFIED 静态链；运行期 UNTESTED）

- **CODE 源 A（新证，VERIFIED）**：`0x3a22b20` 为 15 条 16 B `(u32 code,u64 ptr)` 表 + 末条 `0x170/0` 哨兵，15 条 `ptr` **全部**为 `0x33f4b74`，含 `code=0xf8` @`0x3a22b40`、`code=0x99` @`0x3a22b50`；唯一目录字面量 `0x3a22b20` @`0x3adaf08`（4 B 对齐全镜像字面量 1 命中）。

| VA | 原始字节 | 指令 / 数据 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x3a22b40` / `0x3a22b48` | `f800000000000000` / `744b3f0300000000` | code=`0xf8` → ptr=`0x33f4b74`（idx2） | `de2be3908ed747650a02044e7f576a4e0c4862bf930bf9447ac7c352b0cfc9c7`（窗 `0x3a22800`） | VERIFIED |
| `0x3a22b50` / `0x3a22b58` | `9900000000000000` / `744b3f0300000000` | code=`0x99` → ptr=`0x33f4b74`（idx3） | 同上 | VERIFIED |
| `0x33f4c00` / `0x33f4c04` | `820600b9` / `630a40f9` | `str w2,[x20,#4]`；`ldr x3,[x19,#0x10]` | `62c2e164ea4bc1927e355a88d42cea5bff062564d6fe8b0082c0f2165fbe4b33` | VERIFIED |
| `0x33f4e40` / `0x33f4e60` | `a410427a` / `80003fd6` | `ccmp w5,w2,#4,ne`；`blr x4`（`mov w0,w2` @`0x33f4e5c`） | 同上（窗 `0x33f4c00`，与 `0x33f4e14` 同窗） | VERIFIED |
| `0x33f4b7c` / `0x33f4b80` | `e8080094` / `40008052` | 唯一直接调用 `bl 0x33f6f1c`；`mov w0,#2` | `f5a20d2ead0c2eb108c6ffb2336674272b32fb68a8374664b891f4d36c85cc65`（窗 `0x33f4800`） | VERIFIED |
| `0x3a22cc8` / `0x3a22cd0` | `f800000000000000` / `a4623f0300000000` | P3 表 code=`0xf8` → `0x33f62a4`（idx1） | `3e972ce7f8de16edd116b4338aa263bfcf8fb649823edd947a7c4f7e66fda608`（窗 `0x3a22c00`，见 `docs/347`） | VERIFIED |
| `0x3a22cd8` / `0x3a22ce0` | `9900000000000000` / `70693f0300000000` | P3 表 code=`0x99` → `0x33f6970`（idx2） | 同上 | VERIFIED |
| `0x33f4f0c` / `0x33f4f10` | `20138052` / `ddffff97` | `mov w0,#0x99` + `bl 0x33f4e84`（**独立事件构造链，非 P3 链**） | `62c2e164ea4bc1927e355a88d42cea5bff062564d6fe8b0082c0f2165fbe4b33` | VERIFIED |

- **静态链（VERIFIED）**：`0x3adaf08` → `0x3a22b20` 表 code `0xf8`(@`0x3a22b40`)/`0x99`(@`0x3a22b50`) → `0x33f4e14` `ccmp`+`blr` → 传参 thunk `0x33f4b74`（`bl 0x33f6f1c`，透传 `w0`/`x1`）→ `0x33f6f1c` 即 `0x33f6f20` 函数体（`mov w2,w0`、写 `0x4a5ccec`、读 `0x4a5cce8`）→ `bl 0x33f4e14`（`x0=0x3adaf10`, `w1=[0x4a5cce8]=0`, `w2=code`）→ P3 表 `0x3a22cb8` 匹配 `0xf8`/`0x99` → `blr` `0x33f62a4`/`0x33f6970`。
- **直接调用闭合（VERIFIED 有界）**：`0x33f6f1c` 唯一 `BL` 调用者 `0x33f4b7c`；`0x33f4e14` 仅 `0x33f4c10` 与 `0x33f6f44`；`0x33f4b74` 字面量 15 次全在 `0x3a22b20` 表内；`0x33f4b74`/`0x33f4b8c`/`0x33f6c0c`/`0x33f552c` 的 `BL/B` 直接调用者 **0 命中**（经数据表或间接跳转，>2 级 **UNTESTED**）。`0x33f7c64/68` → `0x3adaf18`(=`0x19`) 为计数锚点，与 `w1` 无直接有界耦合（UNTESTED）。无 CONFLICT。

## 5. 判定与门禁

| 命题 | 等级 | 依据 |
|---|---|---|
| `0x4a5cce8` 精确静态写者 0 条；静态 `w1=0`；唯一写 `0x4a5ccec` 为 `0x33f6f30` | **VERIFIED 有界负结果** | §2（475 ADRP + 字面量 0） |
| `0x3adaf10` 索引由 `[0x4a5cce8]` 提供，静态 `w1=0` → `0x3a22cb8` | **VERIFIED** | §2–3 |
| `0x3adaf00` 索引由 `[0x4c90d08]` 提供，精确写者 `0/1`，`w1=2` 0 写者 | **VERIFIED 有界** | §3（`0x33f4bb4`/`c90`/`ca0`） |
| `code=0xf8`/`0x99` 静态链 `0x3a22b20` → `0x33f4b74` → `0x33f6f1c` → `0x33f4e14` → `0x3a22cb8` | **VERIFIED** | §4 |
| 运行期 `w1`/`code` 取值与 `blr` 目标可达性 | **UNTESTED** | §2–4 |

- **222/1 与 G4 门禁无变化**：**222 排他 / 1 有界未证达（`0x1803ba0`）**；`0x1fdd3/0x1fdd4` 运行时写入 **NOT VERIFIED**、持久化/菜单归属 **NOT VERIFIED**、业务命名 **INFERENCE**、**G4 BLOCKED**；`0x1800f80` 运行期 `x0` 绑定 **UNTESTED**；`0x81000` 仍**不可静态闭合**；真机 **NOT TESTED**。
- **P=P2 与 AF 归属无变化**：本轮补齐 P3 code 上游静态链，但仍未发现 `0x4b1909e`/`0x4b190a8` 单一最后写者，三状态带互斥仍不可静态证明，`P=P2` 维持 **INFERENCE**；继续冻结 AF 命名与补丁/刷写建议，不命名 `0x4940588` 为 AF/追焦状态机。

## 6. 有界边界与唯一下一步

- **未覆盖范围（UNTESTED）**：`0x4a5cce8` 运行期其他写者；`0x3adaf00` 索引 `w1=2` 运行期来源；`0x3a22b20`/`0x3a22cb8` 两表 15/13 条记录的运行期写入；`0x33f4b74` 上层间接调用者与 `0x33f4b8c` 调用方；`0x33f4bf4`/`0x33f4c04` `w2`/`x3` 来源；跨 >2 窗函数体、间接跳转/BLR 与运行期 `blr` 目标；所有 0 命中均为 ≤`0x400 B` 窗、≤2 级别名/调用的**有界负结果，≠ 运行期不存在**。
- **唯一下一步**：若需继续，仅在 ≤`0x400 B` 窗、≤2 级别名口径下，反查 `0x3a22b20`（目录 `0x3adaf08`）表 15 项 `code`/`ptr` 与 `0x3adaf00` 索引 `w1` 写入函数 `0x33f4c90`/`0x33f4ca0` 的上层间接调用锚点，以及 `0x33f4b74` 经 `0x33f6f1c` 后 `0x4a5cce8` 运行期初值来源；在单一最后写者与直接业务锚点被证前，**维持 `P=P2` 为 INFERENCE、222 排他 / 1 有界未证达、G4 BLOCKED、继续冻结 AF 命名与补丁操作**。
- 本轮仅新增本文与 `r48_p3_code/` 脚本输出；未改 `docs/116`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、旧文档、固件/DAT 原件或 GitHub 仓库；无模拟器、无补丁/打包/SD/真机操作、无图片生成。
