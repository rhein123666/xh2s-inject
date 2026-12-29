# 246 · AF Fix1：event 0x17d1 六 qword 参数写入 ctx 的静态链（2026-12-29）

> 范围：只读反汇编 X-H2S 7.30 APP/OS 两份已校验镜像；没有执行固件、模拟器或任何安装步骤，没有改字节、补丁、打包、触碰真机/真实 SD 卡。
> 证据口径：地址、原指令、跨函数直接分支与寄存器/栈字节搬用=**VERIFIED（本地静态）**；OS 复制 helper 的 memcpy 语义、回调/字段业务名=**INFERRED**；固件运行时实际调用、AF 效果和真机安全性=**未测**。
> **2026-12-29 后续订正（依据 docs/247，第 9 轮）**：§2.2 旧表的“所在函数入口”后两项是错误配对，已就地改为 CFG 验证的 caller 入口：`0x3327a9c → 0x33275b8`、`0x33f6250 → 0x33f5e24`；旧记 `0x332672c`/`0x33f5188` 经直接 CFG 不能到达对应 wrapper 调用，作为入口归属作废。其余 x0..x5 实参值、wrapper/写者链不受影响。新证据和边界面见 `research-history/docs/247_AF_FIX1_CALLER_CFG_CORRECTION_AND_PARENTS_2026-12-29.md`。

## 0. 本轮结论

1. **已静态闭合 event 0x17d1 对 `ctx[0..0x28]` 的写入路径。** 写入不是 APP handler 内的 ARM store，而是 OS 的接收函数按 handler 预先放在消息头 `[sp+0xa8]` 的 destination=`ctx` 把 0x30 B payload 搬进来。因此，docs/245 §6 的“APP 线性扫描直接 store=0”作为原口径的观测仍成立，但不能理解成 ctx 头块只读或恒为零；该项未解问题现改记为**静态已解释**。
2. **发送入口** `0x345aeec` 把 x0..x5 六个 qword 放在栈 payload，构造 event id=`0x17d1`、queue=`0x65`、length=`0x30` 的消息并调用 `0x17eecb8`。APP 内针对该入口的对齐 B/BL 与 raw qword 查询只找到 3 个直接 BL 调用点：`0x32e0e70`、`0x3327a9c`、`0x33f6250`；没有 qword 字面量引用，尚未检查所有间接引用。
3. **六个参数的去向**（handler `0x3447cdc` 的复制顺序）为：

   | 发送参数 | 接收 payload 偏移 | handler 复制到 | 旧文已有别名 |
   |---|---:|---:|---|
   | x0 | +0x00 | `ctx+0x3458` | — |
   | x1 | +0x08 | `ctx+0x3460` | — |
   | x2 | +0x10 | `ctx+0x3468` | **P** |
   | x3 | +0x18 | `ctx+0x3470` | — |
   | x4 | +0x20 | `ctx+0x3478` | **Q** |
   | x5 | +0x28 | `ctx+0x3480` | **R** |

4. 三个调用点均在 APP 代码中以可执行函数入口/对象相关指针填上述六槽；这些值是“哪类对象、什么回调或配置”的业务语义**未证**。本轮没有证据表明此消息会优化 AF，也没有应用任何候选修改。

## 1. 全 APP 立即数扫描：从 handler 比较转到发送入口

- 脚本 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/scan_event17d1.py` 对 `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`（base `0x2cca000`，14843904 B）用 Capstone ARM64 detail+skipdata 线性解码 **3710976** 条指令（93.23 s）。目标只是指令立即数等于 `0x17d1` 与到三个 OS helper 的直接 BL，从而寻找 AF 窗口之外的发送者，不把结果当控制流图。
- 立即数共 7 条，落盘 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/event17d1_immediates.txt`：
  - `0x3447cd0 mov w1,#0x17d1`：旧 docs/245 已知的 handler 比较。
  - **`0x345af0c mov w0,#0x17d1`：新入口 `0x345aeec` 的发送 event id。** 邻接反汇编证实它随后 `strh w0,[sp,#0x40]` 并走队列发送，不是一般常量。
  - `0x379c254, 0x37ab164, 0x3828930, 0x3828958, 0x3a36144`：Capstone 解为 `udf #0x17d1`，属数据/非法指令噪声，立即排除，不作发送证据。
- 同一遍对 OS primitive 的直接 `bl` 线性计数：`0x17eecb8` 447 条、`0x17eeee8` 55 条、`0x17ee0a8` 557 条；地址表见 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/msg_primitive_refs_app.txt`。这些是通用发送/接收/头字段 helper 的全项目调用，不是 447 个地方都能发 0x17d1。

## 2. 发送 wrapper 与三个直接调用者

### 2.1 `0x345aeec..0x345af50`（APP，纯静态）

- 入口 `stp x29,x30,[sp,#-0x50]!` 后依次把 `x0,x1,x2,x3,x4,x5` 存到 `sp+0x10,0x18,0x20,0x28,0x30,0x38`，就是连续 0x30 B payload。
- 消息头在 `sp+0x40`：`mov w0,#0x17d1; strh w0,[sp,#0x40]`；`strb` 写 `[sp+0x42]`（`0x17ee0a8` 返回字节）和 `[sp+0x43]=0x65`；`mov w0,#0x30; str w0,[sp,#0x44]`；`str x0_from_sp10,[sp,#0x48]`。
- 随后 `x1=sp+0x40, w0=0x65` 调 `0x17eecb8`。返回后 `cmp w0,#0; mov w0,#0x86; csel w0,w0,wzr,ne` → enqueue 返回 0 时 wrapper 返 0，否则返 0x86。
- 紧邻的 `0x345ae8c` 是同形态 event 0x17d0/0x20 B wrapper（x0..x3），用于对照消息头布局；它不是本轮证明的 0x17d1 入口。

### 2.2 直接调用者（APP，静态分支解码）

- `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/scan_wrapper17d1_xrefs.py` 按 4-byte 对齐解码 B/BL 的立即数，并扫描对齐 8-byte raw 字面量；输出 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/xrefs_wrapper17d1.txt`。到 `0x345aeec` 的 **BL=3、B=0、qword_literal=0**。结论限于该种静态引用，不排除间接表、未对齐指针或运行时计算。
- 三个调用点的实参由原汇编的 `adrp/add/mov/ldr/movk` 直接推算：

| 调用点 | 所在函数入口 | x0 | x1 | x2 | x3 | x4 | x5 |
|---|---:|---:|---:|---:|---:|---:|---|
| `0x32e0e70` | `0x32e0a5c` | `0x32df608` | `0x4c3be38` | `0x4bb7e08` | `0x4c655b8` | `0x4c3be70` | `u64[obj+0x150]+0xab8` |
| `0x3327a9c` | **`0x33275b8`**（原记 `0x332672c` 作废） | `0x33254f0` | `0x49adc18` | `0x4929be8` | `0x457e828` | `0x49adc50` | 之前 `x22 = u64[obj+0x78]+0x94`，调用前 `mov x5,x22` |
| `0x33f6250` | **`0x33f5e24`**（原记 `0x33f5188` 作废） | `0x33f537c` | `0x47f57f8` | `0x47f5830` | `0x4879860` | `0x4879880` | `u64[obj+0xf0]+0x10c30a0` |

- 三个 x0（`0x32df608`、`0x33254f0`、`0x33f537c`）分别解到 APP 内的 `stp x29,x30,[sp,#-...]!` 函数入口，属于可执行代码地址；表内其它固定地址位于本 APP 文件镜像外，可能是运行时数据/对象/代码段地址，不能仅凭指针值命名其对象。第 2 行 `x22` 的最终赋值是 `0x3327664 ldr x22,[x19,#0x78]; 0x3327668 add x22,x22,#0x94`；该处 `obj` 指当时 x19 指向对象，不是声称三行同一结构体布局。
- 调用点 2 在 `0x3327a48..0x3327a8c` 还构造了 `x3=0x457e828` 所指的 0x20 B 结构：`[+0]=u32[x23+0x7c0]`、`[+8]=0x49299f0`、`[+0x10]=0x4a5b428`、`[+0x18]=0x4a5b434`。这只能证明传入了对象描述符样式的数据，不能替它取业务名。
- 原始窗口（wrapper、三个调用点及 OS 路径）均存 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/event17d1_chain.txt`（404 行，17.4 KB）；生成脚本 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229/dump_event17d1_chain.py`。

## 3. OS 收发复制：为什么 APP“看不到写 store”

以下 VA 属于 `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`（base `0x1421000`），只在 OS 镜像内解码，不再把小于 APP base 的地址拿到 APP 偏移上解释。

1. **消息头布局（发送/接收两端一致）**：`+0` u16 event id，`+2` byte，`+3=0x65`，`+4` u32 payload 长度，`+8` qword payload 指针。带 payload 的发送 wrapper 把参数放栈，把其地址放 `+8`；不带 payload 时长度 0，不搬。
2. **发送 `0x17eecb8`**：先复制上面的头字段；`0x17eed3c` 取 payload 长度，非零则 `0x17eede8 ldr x1,[x20,#8]; add x0,x0,#8; bl 0x17f20c8`，把调用者 payload 搬入新消息对象 `+8` 开始的内联区，再加队列。这解释了为何从 wrapper 的栈传出后，参数仍随消息到达 handler。
3. **handler 预置目的地址**：`0x3447c48` 入口 `x19=0x4b13620`，`0x3447c68 str x19,[sp,#0xa8]`。循环 `0x3447ff0 add x1,sp,#0xa0; 0x3447ff4 mov w0,#0x65; 0x3447ff8 bl 0x17eeee8`。因此 `sp+0xa0` 的 `+8` 槽在调用前已等于 ctx 地址，是 OS 写入的目标。
4. **接收 `0x17eeee8`**：`0x17eef1c..0x17eef3c` 只从内核消息复制 `+0..+7` 的头到调用者 `[x20]`；`0x17eef38 ldr w2,[x1,#4]`，非零跳 `0x17eef88 add x1,x1,#8; ldr x0,[x20,#8]; bl 0x17f20c8`。所以这里 x0=`ctx`、x1=消息内联 payload 起点、x2=长度 0x30。
5. **复制 helper `0x17f20c8`**：开头先按对齐处理 1..3 B，之后有 8-byte/4-byte 块循环与字节尾循环，`0x17f2184 ret`；逻辑是典型 memcpy，x0 目的、x1 源、w2 长度（语义 INFERRED，但指令搬运方向明确：`ldrb w4,[x1,x3]; strb w4,[x0,x3]` 等）。不是另一个 ctx 业务写者。
6. **返回 handler 后**：`ldrh w0,[sp,#0xa0]` 读刚收到的 event id；等于 `0x17d1` 时走 `0x3447cdc`，从现在已被填好的 `ctx` 复制六 qword 到 `ctx+0x3458..0x3480`，赋值 P/Q/R。写者链到此闭合。

## 4. 修正口径与仍未证

- **对 docs/245 §6 的订正**：当时“APP 中 `ctx[0..0x30)` 21 条直接 tracked access 全读、写 0”和“三镜像无指向头块的对齐 raw qword”仍是各自扫描口径下的输出，不是伪结果；但随后把“没有抓到写者”当成待查间接别名，现在已有更直接解释：payload 由 handler 提供的 destination 指针经 OS 通用 receive/copy 写入，API 被调方在 OS 文件里，不在当时的 APP store 计数范围。不得再将“ctx 头块很可能是恒零/只读”作为工作假设。
- `[ctx+0..0x28]` 不是 handler 内部生成的状态，而是三处事件提交者提供的 0x30 B 参数块。**哪些业务路径使哪个调用者发消息、参数对应什么对象/回调/配置、消息到达时这些对象是否已初始化、是否有其他并发路径改写同一全局 ctx，均未证。**
- `ctx+0x3458/0x3460/0x3468/0x3470/0x3478/0x3480` 在后续分支的具体语义、`P+0x169a0` 的 `w1==2`、以及任何 AV/AF 性能改善仍未闭合。本轮未运行指令，OS memcpy 语义是静态推断，非模拟器/真机结果，也没有生成可应用补丁。
- 下一步（仅静态）：围绕三个调用点的 x0 回调目标与 x2/P、x4/Q、x5/R 对象读取者追用途；先确认每个调用者的高层事件/队列语义，再判断是否有可隔离的只观测或门限假说。保持原优先级：波形图 + 对焦/追焦，其他备选；不上机、不打包。

## 5. 产物与复跑

工作目录 `E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229`：

| 产物 | 大小/摘要 |
|---|---|
| `scan_event17d1.py` | 2059 B；SHA-256 `36ce00d1367068baddd00e3f8f98b9dec8815a8ffdd2a55b88a90ccb9a3c39ca` |
| `event17d1_immediates.txt` | 232 B；SHA-256 `30548b59843b4e8a7c138b945f6c60e08921f627f35b1901dd48ffb2dbd67be6` |
| `msg_primitive_refs_app.txt` | 22394 B；SHA-256 `c39d31f307758080c530dafe35043426f89f1f80163e90dcff43e770417cc745` |
| `scan_wrapper17d1_xrefs.py` | SHA-256 `009f720142d79ceb0f851239d49247ada82f0673a3b70af7990395776880df26` |
| `xrefs_wrapper17d1.txt` | SHA-256 `ffec7c377612c06f284892c3865f21381ace3d908a456214fc2c0ea2b01803c3` |
| `dump_event17d1_chain.py` | SHA-256 `7f66957cb89e68319f2c02dfb235c262dadab0caf19cbfd3ff626d6bd6f9a1fd` |
| `event17d1_chain.txt` | 404 行/17400 B；SHA-256 `48fd0fe88c5fb4e46b73df8791d8e3d5492f1c56ab693873ff89ab037223e3ad` |

复跑：`cd E:/AIWorkspace/cache/tmp/af_fix1_trace_20261229`；`PYTHONPATH=E:/AIWorkspace/cache/pylibs python scan_event17d1.py`；`python scan_wrapper17d1_xrefs.py`；`PYTHONPATH=E:/AIWorkspace/cache/pylibs python dump_event17d1_chain.py`。只读镜像，输出仅这四份文本产物；用 Capstone 5.0.x/Python，无反编译执行。
