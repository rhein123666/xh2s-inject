# 247 · AF Fix1：event 0x17d1 调用者 CFG 边界订正、返回路径与直接父调用

> 范围：只读 host Capstone 分析已校验的 X-H2S 7.30 APP 镜像 `stream-00840274_app.bin`（base `0x2cca000`），无执行、模拟器、安装步骤或任何固件/DAT 字节修改。
> 口径：指令/分支/可达性是对本地静态 CFG 的 **VERIFIED（host 静态）**；字段业务名、回调用途、高层触发与 AF 效果为 **INFERRED/未测**。这里的“所有正常返回经过事件”只描述指定函数在本次直接分支 CFG 中的路径，不等于运行时必然被调用或必然发送成功。

## 0. 本轮结论：先撤回错误入口，再给出 CFG 证据

1. **docs/246 §2.2 的两个“所在函数入口”归属错误，现作废。** `0x32e0e70` 仍属于入口 `0x32e0a5c`；但 `0x3327a9c` 的所在函数入口应为 **`0x33275b8`**（不是 `0x332672c`），`0x33f6250` 的应为 **`0x33f5e24`**（不是 `0x33f5188`）。上一轮把邻接的 `stp x29,x30` 入口直接配对调用点，没有做前驱/CFG 验证；本轮从候选入口做可达性后否定后两者。
2. **首次 `ret` 并不自动等于函数终点。** `0x33f5e24` 所在函数的直接 CFG 中存在早退块，线性顺序中先遇到 `ret`，其它可达分支却继续到 `0x33f6250`；反过来，`0x332672c` 与 `0x33f5188` 的直接 CFG 都到不了 wrapper。因此必须按分支可达性判定，不能只看线性“首个 ret”。旧的线性跨越 return 得到的 262/301/235 条 BL 计数亦全部报废，不得引用。
3. **三调用点的已修正静态控制流**：
   - caller1 `0x32e0a5c`：直接 CFG 279 个指令地址，唯一 `ret` 在 `0x32e0e84`；删除调用点后没有正常 `ret` 可达（事件调用支配该 CFG 的正常返回）。分支只改变内部路径，不跳过这次 wrapper 调用。
   - caller2 `0x33275b8`：直接 CFG 320 个指令地址，唯一 `ret` 在 `0x3327ab4`；同样所有正常返回经过事件调用。这里“无条件”限定在这条函数 CFG，并不表示运行时或某种 AF 模式一定走到该函数。
   - caller3 `0x33f5e24`：直接 CFG 288 个指令地址；事件调用**不**支配正常返回。入口要求传入对象的 `u32[x0+0x10]`、`u32[x0+0x14]`、`u32[x0+0x18]` 三个字段全非零，否则直接在 `0x33f5e4c→0x33f5e54` 返回；后续还有经 `0x33f6264→0x33f537c→0x33f5e4c` 的旁路返回。
4. **找到直接父调用（仍只是函数层，不是最终业务链）**：经对齐 BL 引用，caller1 有 3 个直接父调用，调用前均把 `u16[0x4b1909e]` 设为 `6`；caller2 有 2 个，调用前均把 `u16[0x4b190a8]` 设为 `3`；caller3 有 2 个，一处在返回前把对象 `+0x10` 写 1，另一处仅当 `u32[x19+8]==4` 时调用。未命名这些状态字，也没有把父调用追踪冒充为已闭合高层触发。

## 1. 方法与订正依据

- 新脚本 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/analyze_event17d1_callers.py`（SHA-256 `bd3ab74e…baf3d7c`）用 Capstone ARM64 解码每个候选入口；`b` 走目标，`b.cond`/`cbz/cbnz/tbz/tbnz` 同时考虑分支与 fallthrough，`bl` 继续到下一指令，`ret`/间接 `br` 停止。有界搜索只含直接控制流，不把 callee 内指令并入，也不处理异常、信号、间接跳转表或运行时写代码。
- 复核 `0x332672c`：可达 472 地址，范围 `0x332672c..0x3326fc8`，没有到达 `0x3327a9c`。复核 `0x33f5188`：可达 33 地址，范围 `0x33f5188..0x33f5208`，没有到达 `0x33f6250`。二者仍有其他调用者（raw BL 分别 1 处/4 处），所以是别的函数；这反证“因地址相邻就属于同一函数”的错误，不足以推断其业务。
- 真实 caller1/2/3 分别直接可达 wrapper 调用 `0x32e0e70/0x3327a9c/0x33f6250`，指令均为 `bl #0x345aeec`，调用前驱分别是 `0x32e0e6c/0x3327a98/0x33f624c`。入口都有匹配的 `stp x29,x30,[sp,#-…]!` 与后续恢复栈帧的返回/共享尾声，并有来自 APP 内其它函数的直接 BL 父调用。
- 可达性反证脚本：在 CFG 中删去该 `bl` 节点，从入口重新搜索是否仍有 `ret` 可达。caller1/2 的 bypass 返回节点为空；caller3 可绕过并到达 `0x33f5e54`。方法只证直接 CFG 结论，不证明边界以外的间接入口或运行时行为。

## 2. 三个真实调用者的 CFG 结果

| caller | 入口 | 调用点 | 可达指令地址数 | 可达范围 | `ret` | 调用前驱 | 删除调用后可达 `ret` |
|---|---|---:|---:|---|---:|---:|---|
| caller1 | `0x32e0a5c` | `0x32e0e70` | 279 | `0x32e0a5c..0x32e0eb4` | `0x32e0e84` | `0x32e0e6c` | 无 |
| caller2 | `0x33275b8` | `0x3327a9c` | 320 | `0x33275b8..0x3327ab4` | `0x3327ab4` | `0x3327a98` | 无 |
| caller3 | `0x33f5e24` | `0x33f6250` | 288 | `0x33f5e24..0x33f62a0` | `0x33f5e54` | `0x33f624c` | `0x33f5e54` |

- **caller1 路径要点**：`0x32e0cf8 ldrb/cmp #2 → b.eq 0x32e0e88` 看似跳过尾部，但 `0x32e0eb4 b #0x32e0d14` 重新进入主路径；`0x32e0e88..0x32e0eb4` 仍可达事件路径。其它 `b.ne 0x32e0b44`、`cbnz/b.eq 0x32e0bfc` 等只在内部合并。整个函数 CFG 的返回仍须经过尾部事件构造 `0x32e0e40..0x32e0e70`。
- **caller2 路径要点**：`0x3327748 cbnz`、`0x33277b4/77c4/7830 b.eq/ne`、`0x3327814 b.hi`、`0x3327974 cbz` 均汇合到同一尾部；唯一 `ret` 紧接 `bl 0x345aeec` 后的恢复序列。即在静态 CFG 中，该函数只要正常返回，就已走完 wrapper 调用（返回 0/0x86 只是 wrapper 的返回值，caller2 随后恢复并返回，不据此判断队列是否被消费者处理）。
- **caller3 入口三字段门**（全部使用 `x19=x0`）：`0x33f5e34 ldr w0,[x0,#0x10]; cbz w0,0x33f5e4c`；`0x33f5e3c ldr w0,[x19,#0x14]; cbz w0,0x33f5e4c`；`0x33f5e44 ldr w0,[x19,#0x18]; cbnz w0,0x33f5e58`，若为 0 则 fallthrough 到 `0x33f5e4c` 的 `ldp.../ret`。所以三者全非零才进入主体。
- **caller3 后续旁路门**：`0x33f5e5c` 读 `w0=[0x47f54f8]`，为零则 `cbz` 去 `0x33f6264`；`0x33f5e68` 读 `w0=[0x47f5830]`，等于 1 则 `b.eq 0x33f6264`；`0x33f5e74 bl 0x345e1bc`，返回 1 则 `b.eq 0x33f6264`。三条都走 `0x33f6264 str wzr,[0x47f54fc]; bl 0x33f537c; b 0x33f5e4c`，绕开 wrapper 并返回。`0x33f610c cbz→0x33f6274` 等分支会回到主路径，不构成已见的 bypass ret。字段业务名未证；这里仅列直接条件。
- 可达 CFG 内直接 `bl` 数（只统计，不按 callee 名命名）：caller1 41、caller2 41、caller3 31。全表在摘要输出，不宜把 callee 的数量当作高层事件数量。

## 3. 直接父调用与入口 x0 的静态形态

### 3.1 到 caller 入口的 APP raw 引用

只读脚本 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/scan_real_caller_xrefs.py` 逐个 4-byte 对齐字提取 B/BL 立即数并扫描对齐 qword 字面量。结果 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/refs_real_caller_entries.txt`：

| 目标入口 | 对齐 BL 来源 | B | qword literal | 父调用点即时设置 |
|---|---|---:|---:|---|
| caller1 `0x32e0a5c` | `0x32c0b30`, `0x32c0c64`, `0x32c10b8` | 0 | 0 | 三处均先 `adrp x0,#0x4b19000; mov w1,#6; strh w1,[x0,#0x9e]`，即 `u16[0x4b1909e]=6`，再 BL |
| caller2 `0x33275b8` | `0x32c2d98`, `0x32c2e7c` | 0 | 0 | 两处均先 `adrp x0,#0x4b19000; mov w1,#3; strh w1,[x0,#0xa8]`，即 `u16[0x4b190a8]=3`，再 BL |
| caller3 `0x33f5e24` | `0x33f62c8`, `0x33f6aa4` | 0 | 0 | `0x33f62c8` 前一函数先 `mov w1,#1; str w1,[x0,#0x10]` 再 BL；`0x33f6aa4` 前为 `ldr w0,[x19,#8]; cmp w0,#4; b.ne …`，在该分支等于 4 时以 `x0=x19` 调用 |

此表仅覆盖 APP 文件镜像的对齐 B/BL/qword；未覆盖 `adrp+add` 地址材料化、未对齐字节、重定位表、运行时注册/链表/栈回调，故不能称“全部调用者只有这些”。状态字 `0x4b1909e=6`、`0x4b190a8=3` 的枚举含义未证；父调用本身也没有被追到顶层任务/外部事件。

### 3.2 三个 x0 是代码入口；只做形态观察

- `0x32df608`（caller1 x0）：标准 `stp x29,x30,[sp,#-0x40]!` 开头；`mov w0,#0x40; bl 0x185bf0c`，随后读多个全局旗标/字段。可以确认是 APP 内函数入口样代码；0x40 是否分配大小、helper 是何 API 未证。
- `0x33254f0`（caller2 x0）：薄函数 `mov w2,#0; mov x1,#0; mov w0,#0xf9; bl 0x329d20c; ret`。这是静态可见的“以常量 0xf9 进入 helper”调用，无证据把 0xf9 命名为某 AF/模式事件。
- `0x33f537c`（caller3 x0）：读 `x19=0x47f54d0`、从 `add #0x98000` 后 `[+#0x16c0]` 取指针并 `bl 0x33f4fa0`，将若干字段放栈，设 `w0=0xad,w2=0x20` 并 `bl 0x33f4e84`。同样是外围 helper 回调形态；0xad 的业务含义未证。该入口也是 caller3 bypass 分支调用的同一代码地址。
- x1..x4 的固定指针大多落在 APP 文件范围外的 RAM 区域，静态镜像内无常驻初值可直接读取；x5 依赖对象内指针再加偏移（详见 docs/246 §2.2，只改正表内两个入口）。不能由这些数值命名业务对象、线程或 AF 子模块。

## 4. 证据等级、限制与唯一下一步

- **VERIFIED（host 静态）**：三个真实 caller 入口与调用可达性、入口/ret 地址、前驱、删除调用后的返回可达性、父调用点地址及其紧邻 store/compare 指令、qword/B 计数为 0、三个 x0 入口的起始指令形态。
- **INFERRED / 未证**：把 u16 状态值 6/3 或 0xf9/0xad 解释为具体模式；把函数参数对象字段命名为 AF/对焦配置；把“正常返回经过 wrapper”等价为运行时每个 AF 帧必发事件、队列消费成功或 AF 改善。没有任何新运行时/模拟器/真机结论，更未形成补丁。
- **下一步（仅静态）**：沿已找到的七个直接父调用点找各自所在函数入口与前驱，并结合状态字写入 `0x4b1909e/0x4b190a8` 的读者，确认三路径分别属于哪条模式/状态机；另查 `[x0+0x10,+0x14,+0x18]` 的初始化点及三个 x0 回调的 callee。不要回到“三镜像没有 store 就认为只读”的旧解释，也不应用任何修改。

## 5. 新产物与复跑（均在 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/`）

| 产物 | 大小 | SHA-256 |
|---|---:|---|
| `analyze_event17d1_callers.py` | 6357 B | `bd3ab74e6051c813576c10be7d3c5de2f26ba82c09345a6d68d4a0be1baf3d7c` |
| `event17d1_caller_cfg_summary.txt` | 5647 B | `31c5bb5367fb3d25a57333df03ee2f9be2e057e1ec30351b07f2fe95d24dba97` |
| `event17d1_real_callers.txt`（改为按 CFG 可达地址排序） | 31730 B | `980affe5e7aa303a6a4d9b2cd5538cd5faefac18258dfade87aee94998e89797` |
| `scan_real_caller_xrefs.py` | 1584 B | `faa6cdc025ec8c91aa1d3a9f1b95368f1e3d9cf3fdaeabc3eb306f10a1e71115` |
| `refs_real_caller_entries.txt` | 525 B | `b0f14e546bde0ac3ae47953966e02205b33af8a2bda1cd69a0fa0060e568cba4` |

复跑：`cd E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229`；`PYTHONPATH=E:/AIWorkspace/cache/pylibs python analyze_event17d1_callers.py`；`python scan_real_caller_xrefs.py`。脚本只读 `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，只写上述审计文本；本表文件是 CFG 可达版本，已覆盖先前误以 assumed-start 线性扫、跨过 return 的临时文本。
