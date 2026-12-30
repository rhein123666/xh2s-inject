# 283 · X-H2S v7.30 照片 LUT 两槽选择 id（0x1fdd3/0x1fdd4）持久化 / 菜单归属静态回溯（第22轮）

> **性质与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`。仅只读切片字节、Capstone 5.0.7 静态反汇编与有界字节模式检索；未跑模拟器、未补丁、未打包、未写 SD、未触真机 / 原件 / 刷写路径、未提交或推送 GitHub、未改 `116/CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 旧文档。按 docs/266 §L4 执行：不输出补丁地址、不进入 G2/G3/G4，G4 维持 `BLOCKED`。业务命名一律 `INFERENCE`。

## 1. 输入口径与关键映射订正（VERIFIED）

| 项 | 值 |
|---|---|
| APP（stream_01） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，14,843,904 B，base `0x2CCA000`，VA `[0x2CCA000,0x3AF2000)`，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` |
| OS（stream_00） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，12,015,376 B，base `0x1421000`，VA `[0x1421000,0x1F96710)`，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` |
| 前置锚点 | docs/279 §2.2 OS 4 槽 `0xb640` 步长、count `0x1f6c3a8`=4、chokepoint `0x169b750`、count getter `0x169b78c`；docs/188 §② 通用设置 GET `0x14535ec` / SET `0x14535c4`；docs/273 行 40 确认两者属 OS 薄包装 |

**关键订正（VERIFIED，VA 区间算术）**：APP 发出的 `bl #0x17ba9c0`、`bl #0x1853394`、`bl #0x1853354` 与 docs/279 中 `bl #0x169b78c` / `bl #0x169b750` 一样，目标地址均落在 **OS stream_00（base `0x1421000`）** 区间内，是跨流调用，不是 APP 段内函数；`0x1f3eaa8` / `0x169b750` / `0x169b6fc` / `0x169b78c` / `0x17ba9c0` / `0x1853394` 均不属 APP。

## 2. APP `0x32400a8` 附近 `bl #0x17ba9c0` 有界调用上下文（VERIFIED）

### 2.1 函数入口与参数来源（384 B，VERIFIED）

切片 APP `0x32400a8..0x3240228`（off `0x5760a8`，384 B）SHA256 `afaf5509278e6abf4010ab483d992db12296978556d944ae0bea109c8641fae4`。入口：`w21=w1`（槽选择 0/1，来自调用方 `w19`）、`x20=x2`（输出字指针）、`x19=x3`（输出字节指针）；`add x1,sp,#0x30; bl #0x1853394` 先复制 16 B 上下文。随后两条互斥分支构造 `w0`：

| 分支 | 地址 / 字节 | 反汇编 | 返回值用途 |
|---|---|---|---|
| `w21==0` | `0x32400d0` `60ba9f52` / `0x32400d4` `2000a072` / `0x32400d8` `3aea9597` / `0x32400dc` `151c0012` | `mov w0,#0xfdd3; movk w0,#1,lsl #16; bl #0x17ba9c0; and w21,w0,#0xff` | 低 8 位存入 `w21`，与 `0x1853354` 返回值共同决定后续分支与 `[x19]` 输出字节 |
| `w21!=0` | `0x3240110` `80ba9f52` / `0x3240114` `2000a072` / `0x3240118` `2aea9597` / `0x324011c` `151c0012` | `mov w0,#0xfdd4; movk w0,#1,lsl #16; bl #0x17ba9c0; and w21,w0,#0xff; b #0x32400e0` | 同上 |

两条 64 B 切片 SHA256：`0x32400d0..0x3240110` = `b0f480fe862f35a3cee511406e51dd9147da138bf1004eda878c84218fbb893c`；`0x3240110..0x3240150` = `0b35fc076302be2e5d81352ec3c26ee53d6b534c3a5418229995972de8c6d6c6`。

合流后（VERIFIED）：`0x32400e0 add x0,sp,#0x30; 0x32400e4 bl #0x1853354`（OS 16 B 上下文校验，96 B SHA256 `bfd87e2d3b71ad75c6f0e3e9536ee72da9cb24d685400031ae50be40e3e4a632`）；`0x32400e8 cmp w0,#0; 0x32400ec mov w1,#0; 0x32400f0 ccmp w21,#0,#4,eq; 0x32400f4 b.ne #0x3240124`。若二者同时为 0，则 `0x32400f8 str wzr,[x20]; 0x32400fc strb w1,[x19]`（输出 0）并返回。非零时 `0x3240124..0x3240158` 调用 APP `0x323ffec`（64 B SHA256 `df4528758fc893ff561497e85be9bebd4afba2b3c83c26a511e6754a5dcd36ae`），把返回字节与 `0/2/3/1` 比较后 `cset w1,eq`，最终同样写 `*x20=0`、`*x19=w1`（0 或 1）并返回。

OS 上下文复制 `0x1853394..0x18533b8`（96 B）SHA256 `c89b31ce38c6192b9bcd22d9b1815a4b07dca8e42b513a95cb3a2737c91279d8`：`[x0+0x298]→[x1]`、`[x0+0x12c]→[x1+4]`、`[x0+0x130]→[x1+8]`、`[x0+0x100]→[x1+0xc]`（4×u32 = 16 B，VERIFIED）。

### 2.2 被调方 `0x17ba9c0` 语义（OS，VERIFIED）

OS `0x17ba9c0..0x17baac0`（256 B）SHA256 `d6d168e343f4cbb8a29994e3870fe380f0d969a5a0ebbb8fe7f1b0440078586e`，核心 36 B（`0x17ba9c0..0x17ba9e8`）：

```text
017ba9c0  fd7bbea9  stp        x29, x30, [sp, #-0x20]!
017ba9c4  fd030091  mov        x29, sp
017ba9c8  f30b00f9  str        x19, [sp, #0x10]
017ba9cc  016100b0  adrp       x1, #0x23db000
017ba9d0  331846f9  ldr        x19, [x1, #0xc30]
017ba9d4  d8ffff97  bl         #0x17ba934
017ba9d8  604a6038  ldrb       w0, [x19, w0, uxtw]
017ba9dc  f30b40f9  ldr        x19, [sp, #0x10]
017ba9e0  fd7bc2a8  ldp        x29, x30, [sp], #0x20
017ba9e4  c0035fd6  ret
```

`0x17ba934..0x17ba988`（96 B，SHA256 `5afa6a78c4db3f047ee774c0e1c262daed79ae84ec9e5919bec4461d09b54467`）仅对 `w0 ∈ [0x720000,0x87cfff]` 或 `[0x740000,0xa3ffbf]` 调用 `0x18051d8`（读 `[0x2552a30]`，VERIFIED），否则原样返回 `w0`。**`0x1fdd3`/`0x1fdd4` 均小于 `0x720000`，走直通分支**，故 `0x17ba9c0(0x1fdd3/4)` = `ldrb w0, [*(0x23dbc30) + id]`。

指针 `*0x23dbc30` 由 OS `0x17bb064..0x17bb088` 初始化（128 B SHA256 `6ac2d8a53a61c5cb49d9a44d6577d78e691f43d0a2145ed46a17e42cd477d17e`）：`adrp x19,#0x23db000; mov x0,#0x8000; movk x0,#0x2700,lsl #16; str x0,[x19,#0xc30]` ⇒ 缓冲区基址 `0x27008000`；`mov x1,#0x800000; mov w2,#3; bl #0x17f16b4`（入参 8 MiB / 3；被调方语义本轮 `UNTESTED`）；`mov w1,#0x200000; ldr x0,[x19,#0xc30]; bl #0x17bc368`（同上）。清零函数 `0x17babd0..0x17bac20`（80 B SHA256 `6a03d635b4d9fff7e17a889784bb6ff7e257f6e8cd89faa4853d38940c5937a6`）：`ldr x0,[0x23dbc30]; mov w1,#0; mov w2,#0x7e0000; bl #0x17f22b8`（清零 8,257,536 B，memset 语义沿用 docs/279）；并遍历表 `0x1de25f8` 用 `0x17baba4` 回写。配对字节写函数 OS `0x17baba4..0x17babe4`（64 B SHA256 `887d5e4557fc47f111223f2eed36cf1e417b814bdedf549859a7adc897ff5add`）：`and w20,w1,#0xff; ldr x19,[0x23dbc30]; bl #0x17ba934; strb w20,[x19,w0,uxtw]`。

**VERIFIED 语义**：`0x17ba9c0` 是 OS 通用 **8 MiB RAM 字节缓存 GET**（配对 SET 为 `0x17baba4`），按 17-bit id 索引 `0x27008000 + id`；既不是通用设置分发 `0x14535ec`，也不是 4 槽指针 chokepoint `0x169b750`。该缓冲区位于 RAM/BSS 页 `0x2700000`（超出两流镜像 VA），静态反汇编显示其被初始化与 memset 清零，未在本轮有界窗口内见到 SD/NVRAM 持久化写出链。

### 2.3 是否传给 OS chokepoint `0x169b750`（VERIFIED，间接成立）

`0x32400a8` **内部**没有调用 `0x169b750`；它把结果写成 `*x19`（1 B）。在调用者 `0x3240bd0..0x3240c40`（112 B SHA256 `54b449fc72a194f44a6c4a10d1b399cae9f835e29b1d2e3bd50767e7f69dbef3`）中：`0x3240bd4 add x3,sp,#0x9b`（输出字节）、`0x3240bd8 add x2,sp,#0x9c`、`0x3240bdc mov w1,w19`、`0x3240be0 bl #0x32400a8` → `0x3240be4 bl #0x169b78c`（取 count=4）→ `0x3240be8 ldrb w2,[sp,#0x9b]; cmp w0,w2; b.ls #0x3240ce8`（上界钳制）→ `0x3240bf4 cmp w19,#1; b.ne #0x3240cf8` → `0x3240bfc ldrb w1,[sp,#0x9b]; add x0,sp,#0x90; 0x3240c04 bl #0x169b750`。

因此 **VERIFIED**：`0x1fdd3/0x1fdd4 → 0x17ba9c0 → [sp+0x9b] → 0x169b750` 成立，但传入 `0x169b750` 的 `w1` 是经上界钳制的**派生槽字节**，不是设置 id 本身；`w19==1` 分支才进入 `0x169b750`，`w19!=1` 分支走向 `0x3240cf8`。第 2 组读取点在 APP `0x32406e4..0x3240754`（128 B SHA256 `2e0d138b847b4e72fbc28b5bb665ccd42c6157ec06170d15c60f92d4834ca059`）：同样以 `w1` 选择 `0x1fdd3/0x1fdd4` 调 `0x17ba9c0`，但只与 `0x1853354`/`0x323ffec` 组合返回 0/1 标志，不进入 `0x169b750`。

## 3. 设置 id `0x1fdd3/0x1fdd4` 的 GET/SET 分发现有界检索（VERIFIED 有界；归属 UNVERIFIED）

**扫描口径与上限**（全为 4 B 对齐 / C 级字节查找，不建全局 CFG）：

1. `MOVZ wN,#0xfdd3|0xfdd4` + 后续 ≤3 条指令内 `MOVK wN,#1,lsl #16`（N=0..30）复合立即数编码，上限：APP 全流 14,843,904 B、OS 全流 12,015,376 B。
2. 原始 32-bit 字面量 `0x001fdd3` / `0x001fdd4` 全流查找（覆盖菜单/属性表字面量池），上限同 ①。
3. ADRP 页 `0x23db000` 线性 4 B 扫描：OS `[0x1421000,0x1a00000)`（0x7e0000 B，72 命中；其中 `[0x17b9000,0x17bc000)` 0x3000 B 内 30 命中），APP `[0x2cca000,0x3400000)`（0x736000 B，0 命中）；ADRP 页 `0x2700000` 于 OS `[0x17b9000,0x17bc000)`（0x3000 B，0 命中）。

| 检查 | APP | OS | 等级 |
|---|---|---|---|
| 复合 `0x1fdd3/0x1fdd4` 立即数编码 | **4 处**：`0x32400d0`、`0x3240110`、`0x32406f8`、`0x324072c`；4 处下一条 BL 均为 OS `0x17ba9c0` | **0 处** | **VERIFIED（全流字面编码口径）** |
| 原始 32-bit 字面量 `0x001fdd3/4` | 0 处 | 0 处 | **VERIFIED（全流口径）** |
| `0x14535ec`（GET）/ `0x14535c4`（SET）包装 | 不在 APP | 16 B 薄包装：SET `0x14535c4 fd7bbfa9 … bl #0x15c8cb0`；GET `0x14535ec fd7bbfa9 … bl #0x15f51bc`（64 B 簇 SHA256 `a2f815d1ef9bc96306158551569be0d1aba4c575e1557e37ecba866a03e84c24` / `ed797537173a494ef925eec29e3231359fcace1315e55f6048bcecbf0bbb1d4b`） | **VERIFIED**，与 docs/188、docs/273 一致 |
| 通用 SET 内核 ID 上界 | — | OS `0x150532c`（192 B SHA256 `54e0675c49ea0bef94cea51d06ac80e7cdac0596f93982dcc5dc6bd1538c9c05`）：`0x150535c sub w0,w21,#1; 0x1505360 cmp w0,#0xd67; 0x1505364 b.hi #0x15c8624` ⇒ 仅服务 ID `1..0xd68`（1..344） | **VERIFIED** |
| `0x1fdd3/4` 的 `0x14535c4`/`0x14535ec` 调用或 SET 调用 | 0 处命中 | 0 处命中 | **VERIFIED（有界负结果）** |

**算术排他（VERIFIED）**：`0x1fdd3 = 130259`、`0x1fdd4 = 130260`，远大于通用设置分发内核上界 `0xd68 = 344`（docs/188 记 ID 空间 15..3426 十进制 = `0xf..0xd62`），故两 id **在结构上不属于 `0x14535ec/0x14535c4` 通用（可持久化）设置分发 ID 空间**；本轮全流字面编码检索也未见对 `0x17baba4` 或 `0x14535c4` 传入两 id。

## 4. 持久化 / 菜单归属判定与自定义 LUT 线索

### 4.1 两槽选择 id 的持久化 / 菜单归属是否 VERIFIED？—— **否（NOT VERIFIED）**

- **VERIFIED 的部分**：`0x1fdd3/0x1fdd4` 是 OS 8 MiB RAM 字节缓存 `0x27008000 + id` 的读取下标（GET via `0x17ba9c0`），只出现在 APP 图像构建/校验相关函数 `0x32400a8` 与 `0x32406e4` 中，用于派生两个槽选择分支的 0/1 标志/槽字节；派生槽字节最终喂给 `0x169b750`。
- **UNVERIFIED / INFERENCE 的部分**：全流未检出两 id 的 SET 写入调用、未见通用设置分发 `0x14535ec/0x14535c4` 引用（且 ID 越出其上界）、未见含 `0x001fdd3/4` 字面量的菜单项/属性表、未见从 `0x27008000` 缓存到 SD/NVRAM 的保存链；`0x17bb064` 初始化 + `0x17babd0` memset 清零说明至少存在易失 RAM 生命周期。**因此「持久化设置」与「菜单项」归属均不是 VERIFIED**；将其称为「两槽选择设置 id / LUT 槽菜单项」仍为 G1 `INFERENCE`，不得写成已证事实或补丁入口。

### 4.2 「自定义 LUT 加载 / 上传」静态证据 —— **未出现（有界负结果）**

本轮全 APP + 全 OS 字面正则（`CUSTOM[_-]?LUT|USER[_-]?LUT|LOAD[_-]?LUT|UPLOAD[_-]?LUT|LUT[_-]?(FILE|DATA|LOAD|UPLOAD)|\.CUBE\b|3DLUT_[A-Z0-9_]*`，每流命中上限 40）仅检出 APP `0x3724e18 3DLUT_S`、`0x3724e20 3DLUT_E` 两处，OS 0 处；与 docs/279 §4（7 窗 ≤2 MiB、每窗 60 上限；`CUSTOM` 仅见 `CUSTOM_SUPER_RESOLUTION_ZOOM`，另有 `HDR_LUT_EEPROM_DR1/FSIM_ERROR!!`、`recmvGet3DLUTParamWorkArea`）合并后，在已扫口径内**无 `CUSTOM_LUT` / `USER_LUT` / LUT 文件加载或上传入口的静态证据**。此为有界负结果，不等于全机负断言；业务命名继续 `INFERENCE`。

## 5. 证据分级总览

| 条目 | 等级 | 依据 |
|---|---|---|
| `0x17ba9c0` 属 OS，语义为 `ldrb [*(0x23dbc30)+w0]` 字节缓存 GET；配对 SET `0x17baba4`；缓冲区 init `0x27008000`、8 MiB | **VERIFIED**（反汇编/切片 SHA） | §2.2 |
| APP `0x32400a8` 两分支以 `0x1fdd3`/`0x1fdd4` 调 `0x17ba9c0`，`and w0,#0xff` 后经上下文校验输出 1 B | **VERIFIED** | §2.1 |
| 派生槽字节经 `[sp+0x9b]` + `0x169b78c` 上界钳制后传入 `0x169b750`（`w19==1` 分支）；id 本身不进 `0x169b750` | **VERIFIED** | §2.3 |
| 通用设置分发 `0x14535ec/0x14535c4` 的 ID 上界 `0xd68` 排除 `0x1fdd3/4`；全流 4 处 APP 命中 / 0 处 OS 命中，均调 `0x17ba9c0` | **VERIFIED（有界）** | §3 |
| 两槽选择 id 的持久化设置 / 菜单归属 | **NOT VERIFIED**（RAM 字节缓存读取 VERIFIED；持久化/菜单 INFERENCE） | §4.1 |
| 「自定义 LUT 加载/上传」入口、`0x1fdd3/4` 与 4 槽业务的正式命名 | **有界未见 / INFERENCE** | §4.2 |
| 真机效果、运行时值、持久化落盘、7.31/其他机型一致性 | **UNTESTED** / 禁止平移 | docs/266 §L4 |

**扫描上限与排除**：见 §3 三项 + §4.2 字面正则；所有小于所在段基址的 VA 不解释为段内偏移；不做全镜像无界 CFG、指针穷举或跨块数据流求解。负结果仅在上述口径内成立。

## 6. 唯一下一步与红线声明

**唯一下一步**：在同等 `STATIC ONLY` / 低 CPU / ≤0x400 B 有界窗口内，对 OS `0x17baba4`（字节缓存 SET）的全部有界调用者预筛中查出是否有对 `0x1fdd3/0x1fdd4` 的间接写入或由 `0x27008000` 缓存向非易失存储同步的函数，以判定这两 id 的运行时写入/持久化链是否成立；仍属 G1 静态线索，不输出补丁地址、不进 G2/G3/G4。

**红线声明**：本轮未触真机、真实 SD 卡、固件 DAT 原件或刷写路径；未跑模拟器、未补丁、未打包、未提交 GitHub；全部结论限于 X-H2S v7.30 静态字节，不得写成真机可用或安全可刷。

## 7. 复现脚本与输出

目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r22_lut_slot/`：`r22s1_context.py` / `.out.txt`（`0x32400a8` 调用上下文与 `0x17ba9c0` 语义）、`r22s2_ids.py` / `.out.txt`（全流 `0x1fdd3/4` 复合编码扫描与 `0x17ba934`）、`r22s3_persist.py` / `.out.txt`（字面量、ADRP 页 `0x23db000` 有界窗、第 2 读取点）、`r22s4_shadow.py` / `.out.txt`（OS/APP 大窗 ADRP 页 `0x23db000` 与 `0x1453818`/`0x150532c`/`0x1650818`）、`r22s5_final.py` / `.out.txt`（`0x17baba4` SET / `0x17bb064` 初始化 / 自定义 LUT 字面正则）。固定解释器 `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。
