# 349 · P3 入口锚点与 `0x4c90d08`/`0x4a5cce8` 上游有界反查（v7.30，STATIC ONLY，2026-12-31）

> **纪律与分级**：仅 host 只读静态字节 + Capstone 5.0.7 反汇编；**STATIC ONLY / X-H2S v7.30**，**真机 NOT TESTED**。每解码窗 ≤`0x400 B`（`0x400` 对齐）、一层/≤2 级别名与直接调用回溯，不建全镜像无界 CFG；不跑模拟器、不补丁/打包/写 SD、不触真机或固件 DAT 原件、不改旧文档/`116`/状态文件、不提交或推送 GitHub、不生成图片。分级：`VERIFIED`（静态字节/反汇编/有界别名与调用扫描/有界负结果）、`CONFLICT`（与既有有界结论冲突）、`UNTESTED`（有界未覆盖/运行期/业务归属）。**有界 0 命中 ≠ 运行期不存在**；不强行闭合、不命名业务语义、严禁命名 `0x4940588` 为 AF/追焦状态机。
> **承接**：`docs/348_P3_CODE_UPSTREAM_2026-12-31.md` §6 末段唯一下一步；沿用 `docs/325`–`348` 已证结论。

## 1. 基线、工具链与产物（VERIFIED）

- 基线：`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，VA == 文件偏移，只读；Python `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。
- 新建 UTF-8 无 BOM/LF `docs/349_P3_ENTRY_ANCHORS_2026-12-31.md`（创建前已确认同名不存在）；脚本与输出 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r49_p3_anchors/`（`s1_windows`、`s2_scan`、`s3_ea`、`s4_callers`、`s5_context`、`s6_extra`、`s7_mov` 及各 `.py`/`.out.txt`）。
- 有界口径：全镜像 4 B 对齐 32/64 位字面量扫描；全镜像 `ADRP`（`sf=1, op=1, 10000`）、`ADR`（`op=0, 10000`）、`MOVZ/MOVK` 与 PC-相对 `BL/B` 目标扫描，命中后仅在所属 `0x400 B` 对齐窗内 Capstone 解码并按同窗 `ADRP` 页 + 紧接着 ≤10 条指令的 `add`/`ldr`/`str` 立即数解析 EA；`ADRP` 页 `0x33f4000` 仅 **1** 命中，`0x4a5c000` **425** 命中，`0x4c90000` **620** 命中（共 1046，落 202 个 `0x400 B` 窗）。

## 2. ① `0x33f4b74` 间接调用/入口锚点（VERIFIED 有界负结果 + 唯一同页注册锚点）

| VA | 原始字节 | 指令 / 数据 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x3a22b40` / `0x3a22b48` | `f800000000000000` / `744b3f0300000000` | `0x3a22b20` 表 idx2：code=`0xf8` → `0x33f4b74` | `de2be3908ed747650a02044e7f576a4e0c4862bf930bf9447ac7c352b0cfc9c7`（窗 `0x3a22800`） | VERIFIED |
| `0x33f4b74` / `0x33f4b78` | `fd7bbfa9` / `fd030091` | thunk 入口 `stp x29,x30,[sp,#-0x10]!`；`mov x29,sp` | `f5a20d2ead0c2eb108c6ffb2336674272b32fb68a8374664b891f4d36c85cc65`（窗 `0x33f4800`） | VERIFIED |
| `0x33f4b7c` / `0x33f4b80` / `0x33f4b84` / `0x33f4b88` | `e8080094` / `40008052` / `fd7bc1a8` / `c0035fd6` | `bl 0x33f6f1c`；`mov w0,#2`；`ldp`；`ret` | 同上 | VERIFIED |
| `0x33f4c6c` / `0x33f4c70` | `00000090` / `00302e91` | **全镜像唯一** `ADRP #0x33f4000` + `add x0,x0,#0xb8c` → `0x33f4b8c`（**非** `0x33f4b74`） | `62c2e164ea4bc1927e355a88d42cea5bff062564d6fe8b0082c0f2165fbe4b33`（窗 `0x33f4c00`） | VERIFIED |
| `0x33f4c74` / `0x33f4c78` / `0x33f4c7c` / `0x33f4c80` | `e02700f9` / `ff2b00f9` / `e0c30091` / `c6e38f97` | `str x0,[sp,#0x48]`（存 `0x33f4b8c`）；`str xzr,[sp,#0x50]`；`add x0,sp,#0x30`；`bl 0x17edb98`（注册锚点） | 同上 | VERIFIED |
| `0x33f4c18` / `0x33f4c24` / `0x33f4c2c` | `fd7bbaa9` / `53098052` / `132805b9` | `stp x29,x30,[sp,#-0x60]!`（注册封装函数入口）；`mov w19,#0x4a`；`str w19,[x0,#0x528]`（`x0=0x4b13000`） | 同上 | VERIFIED |
| `0x33f4c50` / `0x33f4c54` / `0x33f4c58` | `603100d0` / `00602c91` / `e01f00f9` | `adrp x0,#0x3a22000` + `add #0xb18` → `0x3a22b18`；`str x0,[sp,#0x38]` | 同上 | VERIFIED |
| `0x3a22b18` | `733263616c636300` | ASCII `s2calcc\0`（`0x3a22b20` code 表前 8 B 标签，仅作静态描述，不命名业务语义） | `de2be3908ed747650a02044e7f576a4e0c4862bf930bf9447ac7c352b0cfc9c7` | VERIFIED |
| `0x33f4c5c` / `0x33f4c64` | `a0008052` / `00008652` | `mov w0,#5` → `[sp,#0x40]`；`mov w0,#0x3000` → `[sp,#0x44]` | `62c2e164ea4bc1927e355a88d42cea5bff062564d6fe8b0082c0f2165fbe4b33` | VERIFIED |

- **判定（① VERIFIED 有界负结果，UNTESTED 运行期）**：`0x33f4b74` 的 4 B 对齐字面量全镜像 **15 命中且全部落在 `0x3a22b20` 表**（`0x3a22b28`–`0x3a22c08`，步长 `0x10`）；`ADRP #0x33f4000` 全镜像仅 **1** 命中（`0x33f4c6c`），EA 为 `0x33f4b8c`，**形成 `0x33f4b74` 者 0 命中**；`ADR` 直达 `0x33f4b74` **0**；`BL/B` 直达 `0x33f4b74` **0**；`MOVZ+MOVK` 同窗构造 `0x33f4b74` **0**。故本轮**未发现 `0x33f4b74` 在 `0x3a22b20` 表之外的独立入口锚点**，不强行闭合其上层间接调用者。
- **同页新锚点（VERIFIED 有界）**：`0x33f4b8c`（`0x33f4bb4` 写 `0x4c90d08=0` 所在函数）由 `0x33f4c6c/70` 唯一同页 `ADRP+add` 形成并经 `0x33f4c80 bl 0x17edb98` 注册；其 `0x33f4b8c` 字面量 **0**、`BL/B` 直达 **0**，故 `0x17edb98` 内部是否以 `blr` 调起该指针 **UNTESTED**（不扩展进 `0x17edb98` 函数体）。`0x33f4c18` 的唯一直接调用者为 `0x33f4cb4`（`0x33f4cac` 内），`0x33f4cac` 的唯一 2 级调用者为 `0x329b790`（`47650594`，窗 `0x329b400`，SHA `4e6f9723a4487d434ed62ec33a72c1beebda06fd2015ac33073bb90ac2f2db1d`）；`0x33f4c18` 字面量 **0**、`ADRP #0x33f4000` 外无第二命中。

## 3. ② `0x4c90d08` 写 0/1 函数的上层调用者与三条写入触发条件（VERIFIED 有界）

| VA | 原始字节 | 指令 / 数据 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x33f4b8c` / `0x33f4bb0` / `0x33f4bb4` | `fd7bbca9` / `e0c40090` / `1f080db9` | 函数入口；`adrp x0,#0x4c90000`；`str wzr,[x0,#0xd08]` → **`0x4c90d08=0`**（入口至写入间无分支） | `f5a20d2ead0c2eb108c6ffb2336674272b32fb68a8374664b891f4d36c85cc65`（窗 `0x33f4800`） | VERIFIED |
| `0x33f4c90` / `0x33f4c94` / `0x33f4c98` / `0x33f4c9c` | `e0c40090` / `21008052` / `01080db9` / `c0035fd6` | `adrp x0,#0x4c90000`；`mov w1,#1`；`str w1,[x0,#0xd08]` → **`0x4c90d08=1`**；`ret`（无条件） | `62c2e164ea4bc1927e355a88d42cea5bff062564d6fe8b0082c0f2165fbe4b33`（窗 `0x33f4c00`） | VERIFIED |
| `0x33f4ca0` / `0x33f4ca4` / `0x33f4ca8` | `e0c40090` / `1f080db9` / `c0035fd6` | `adrp x0,#0x4c90000`；`str wzr,[x0,#0xd08]` → **`0x4c90d08=0`**；`ret`（无条件） | 同上 | VERIFIED |
| `0x33f4cc0` / `0x33f4cc4` / `0x33f4cc8` | `fd7bbfa9` / `fd030091` / `f2ffff97` | 1 级封装：`bl 0x33f4c90`（写 1） | 同上 | VERIFIED |
| `0x33f4cd4` / `0x33f4cd8` / `0x33f4cdc` | `fd7bbfa9` / `fd030091` / `f1ffff97` | 1 级封装：`bl 0x33f4ca0`（写 0） | 同上 | VERIFIED |
| `0x32c4588` | `cec10494` | 2 级调用者：`bl 0x33f4cc0`（写 1） | `1ef6eeb805f49ea7aa1172d66cb86a64a08d9eaf073a1b0d8505b595ffbf936b`（窗 `0x32c4400`） | VERIFIED |
| `0x32c454c` / `0x32c4550` | `1f080071` / `81070054` | 同窗前置门：`adrp x0,#0x2871000` + `ldr w0,[x0,#0xc00]`（`0x32c4544/48`），`cmp w0,#2` + `b.ne 0x32c4640`（`0x32c4588` 落在该分支不跳侧） | 同上 | VERIFIED |
| `0x32c42e0` / `0x32c42e8` / `0x32c42ec` | `fd7bbfa9` / `49db0394` / `7ac20494` | 2 级调用者：`stp` 入口，`bl 0x33bb00c`，随后无条件 `bl 0x33f4cd4`（写 0；入口至此无分支） | `b0d2c44c7a99b2b77635040197a987b35bdd71223792e04526ae0476d1d932c4`（窗 `0x32c4000`） | VERIFIED |
| `0x4c90d08` | `00000000` | 静态数据，`0x4c90d00..0x4c90d1f` 全 0 | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`（窗 `0x4c90c00`） | VERIFIED |

- **上层调用者（VERIFIED 有界）**：全镜像 PC-相对 `BL/B` 至 `0x33f4c90` 仅 `0x33f4cc8`；至 `0x33f4ca0` 仅 `0x33f4cdc`；至 `0x33f4cc0` 仅 `0x32c4588`（`0x33acfe4` 的 `528f9a80` 实为 `mov w0,#0x7cd4`，已剔除误判）；至 `0x33f4cd4` 仅 `0x32c42ec`；`0x33f4c90`/`0x33f4ca0`/`0x33f4cc0`/`0x33f4cd4` 的 4 B 对齐字面量均 **0 命中**，`ADRP #0x33f4000` 唯一命中不指向这些地址。
- **三条写入触发条件（VERIFIED 有界；跨窗/运行期 UNTESTED）**：
  - `0x33f4bb4`（=0）：位于 `0x33f4b8c` 入口 +`0x28`，无前置分支 ⇒ 条件等价于该指针被调起；有界入口锚点仅 §2 `0x33f4c6c/70` → `0x33f4c80 bl 0x17edb98` 注册，直接 `BL/B` 与字面量 **0 命中**。
  - `0x33f4c94`（`0x33f4c98` 写 1）：函数入口无条件；2 级链 `0x32c4588 bl 0x33f4cc0` → `0x33f4cc8 bl 0x33f4c90`，同窗可见前置门 `[0x28710c00] == 2`（`0x32c454c/50`）；是否存在其他跨窗跳入或间接调用 **UNTESTED**。
  - `0x33f4ca4`（=0）：函数入口无条件；2 级链 `0x32c42e0` 入口 → `0x32c42ec bl 0x33f4cd4` → `0x33f4cdc bl 0x33f4ca0`，无局部条件门；其他跨窗/间接入口 **UNTESTED**。

## 4. ③ `0x4a5cce8` 运行期初值来源（VERIFIED 有界负结果；UNTESTED）

| VA | 原始字节 | 指令 / 数据 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x33f6f28` / `0x33f6f2c` | `20b300d0` / `03a03391` | `adrp x0,#0x4a5c000` + `add x3,x0,#0xce8` → `0x4a5cce8` | `2c486f6c1e8ed4dd5dfdb5133a12973cf78940126acd80b8f5a86cabed99eb3a`（窗 `0x33f6c00`） | VERIFIED |
| `0x33f6f30` | `620400b9` | `str w2,[x3,#4]` → **写 `0x4a5ccec`，非 `0x4a5cce8`** | 同上 | VERIFIED |
| `0x33f6f38` | `01e84cb9` | `ldr w1,[x0,#0xce8]` → 读 `0x4a5cce8` | 同上 | VERIFIED |
| `0x33f5530` / `0x33f6c10` | `02ec4cb9` / `02ec4cb9` | `ldr w2,[x0,#0xcec]` → 读 `0x4a5ccec` | `08b4ab23e17f61d284bca5132312304ea96d7d55eba6b76cc6965c9376f01094`（窗 `0x33f5400`）/ `2c486f6c1e8ed4dd5dfdb5133a12973cf78940126acd80b8f5a86cabed99eb3a` | VERIFIED |
| `0x4a5cce8` | `00000000` | 静态值 0（`0x4a5cce0..0x4a5cceff` 全 0） | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`（窗 `0x4a5cc00`） | VERIFIED |

- **判定（③ VERIFIED 有界负结果；运行期 UNTESTED）**：425 条 `ADRP #0x4a5c000` 命中（同窗 `ADRP` 页 + `add`/`ldr`/`str` ≤10 条指令 EA 解析）中，**精确 `str*` 到 `0x4a5cce8` 的写者 0 条**；`0x4a5cce8` 4 B 对齐 32 位字面量 **0 命中**、64 位字面量低半 `0x004a5cce` **0 命中**、`ADR` 直达 **0 命中**、`MOVZ+MOVK` 同窗构造 **0 命中**。故在 ≤2 级有界口径下**未发现 `0x4a5cce8` 静态 0 之外的运行期初值写者链**；运行期 DMA/其他别名/未解码路径写入 **UNTESTED**，不强行闭合。

## 5. 判定与门禁

| 命题 | 等级 | 依据 |
|---|---|---|
| ① `0x33f4b74` 表外入口锚点 0 命中；唯一同页 `ADRP #0x33f4000` 指向 `0x33f4b8c` 并经 `0x33f4c80` 注册 | **VERIFIED 有界负结果 + VERIFIED 锚点** | §2（15 字面量全在表内；`ADRP` 1 命中；`ADR`/`BL/B`/`MOVZ+MOVK` 0） |
| ② `0x33f4c90`/`0x33f4ca0` 唯一 1 级封装 `0x33f4cc0`/`0x33f4cd4`，唯一 2 级调用者 `0x32c4588`/`0x32c42ec`；三条写入入口无局部条件，`0x32c4588` 另有同窗门 `[0x28710c00]==2` | **VERIFIED 有界** | §3 |
| ③ `0x4a5cce8` 精确写者 0 条、静态 0，无 ≤2 级运行期初值写者链 | **VERIFIED 有界负结果** | §4 |
| `0x33f4b74` 上层间接调用、`0x17edb98` 内部 `blr`、跨窗分支与运行期取值 | **UNTESTED** | §2–4 |

- **222/1 与 G4 门禁无变化**：**222 排他 / 1 有界未证达（`0x1803ba0`）**；`0x1fdd3/0x1fdd4` 运行时写入 **NOT VERIFIED**、持久化/菜单归属 **NOT VERIFIED**、业务命名 **INFERENCE**、**G4 BLOCKED**；`0x1800f80` 运行期 `x0` 绑定 **UNTESTED**；`0x81000` 仍**不可静态闭合**；真机 **NOT TESTED**。
- **P=P2 与 AF 归属无变化**：本轮仅补齐 `0x33f4b8c` 注册锚点与 `0x4c90d08` 写 0/1 函数的 ≤2 级调用者，仍未发现 `0x4b1909e`/`0x4b190a8` 单一最后写者，三状态带互斥仍不可静态证明，`P=P2` 维持 **INFERENCE**；继续冻结 AF 命名与补丁/刷写建议，不命名 `0x4940588` 为 AF/追焦状态机。
- **静态扩展可收口**：三项均有界完成且均为负结果或 ≤2 级闭合锚点，无 CONFLICT；按 `docs/348` §6 约定，在单一最后写者与直接业务锚点被证前，**不再向新地址族扩展**，收口静态扩展。

## 6. 有界边界与未覆盖范围

- **未覆盖范围（UNTESTED）**：`0x17edb98` 函数体内对 `[sp,#0x48]`（即 `0x33f4b8c`）的实际调用；`0x33f4b74` 经数据表/间接跳转的上层调用者；`0x32c4588`/`0x32c42ec` 所在函数的跨窗分支可达性与调用者；`0x4a5cce8` 运行期 DMA/别名/未解码路径写入；`0x3a22b20`/`0x3a22cb8` 两表条目的运行期写入；跨 >2 窗函数体、间接 `blr` 与运行期取值。所有 0 命中均为 ≤`0x400 B` 窗、≤2 级别名/调用的**有界负结果，≠ 运行期不存在**。
- 本轮仅新增本文与 `r49_p3_anchors/` 脚本输出；未改 `docs/116`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、旧文档、固件/DAT 原件或 GitHub 仓库；无模拟器、无补丁/打包/SD/真机操作、无图片生成。
