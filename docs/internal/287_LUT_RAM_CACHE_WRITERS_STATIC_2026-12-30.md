# 287 · X-H2S v7.30 照片 LUT RAM 缓存写入方与持久化链有界静态预筛（第22轮）

> **性质与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`。仅只读切片字节、Capstone 5.0.7 有界静态反汇编与线性字节模式检索；未跑模拟器、未补丁、未打包、未写 SD / 原件、未触真机 / 刷写路径、未提交或推送 GitHub、未改 `116/CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 旧文档。按 docs/266 §L4 执行：不输出补丁地址、不进入 G2/G3/G4，G4 维持 `BLOCKED`。业务命名一律 `INFERENCE`；有界负结果不得写成全机负断言。

## 1. 输入口径与承接锚点（VERIFIED）

| 项 | 值 |
|---|---|
| APP（stream_01） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，14,843,904 B，base `0x2CCA000`，VA `[0x2CCA000,0x3AF2000)`，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` |
| OS（stream_00） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，12,015,376 B，base `0x1421000`，VA `[0x1421000,0x1F96710)`，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` |
| 承接 | docs/283 §6 唯一下一步：`0x17ba9c0` = OS 8 MiB RAM 字节缓存 GET，`*(0x23dbc30)=0x27008000`；配对 SET `0x17baba4`（`strb`），清零 `0x17babd0`（memset `0x7e0000`）；`0x1fdd3/4` 仅 4 处 APP GET，通用设置 GET/SET `0x14535ec/0x14535c4` 限定 ID `1..0xd68`，结构性越界 |
| 工具 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7 |

**本轮预筛口径（无全局 CFG）**：① 全流 4 B 对齐线性 `BL/B` 目标匹配（每目标上限 4000 命中，实际未触顶）；② 对全部命中以 `BL-0x200..BL+0x200` 取 **≤0x400 B/入口**窗口（窗口上限 800，实际 756）；③ 缓存→非易失同步检索以 `0x23db000` ADRP 页、`0x27008000` 立即数/字面量锚点为中心取 `锚点-0x100..锚点+0x300` **≤0x400 B/入口**（窗口上限 120，实际 19），并对一跳被调方取 ≤0x100 B（上限 30，实际 30）。所有小于所在段基址的 VA 不解释为段内偏移。

## 2. OS `0x17baba4` 有界调用者预筛（VERIFIED 有界）

### 2.1 被调方与调用者总量（VERIFIED）

OS `0x17baba4..0x17babe4`（64 B，SHA256 `887d5e4557fc47f111223f2eed36cf1e417b814bdedf549859a7adc897ff5add`）：`and w20,w1,#0xff; adrp x1,#0x23db000; ldr x19,[x1,#0xc30]; bl #0x17ba934; strb w20,[x19,w0,uxtw]`。`0x17ba934..0x17ba988`（96 B，SHA256 `5afa6a78c4db3f047ee774c0e1c262daed79ae84ec9e5919bec4461d09b54467`）对 `w0<0x720000` 直通（仅调用 `0x18051d8` 读 `[0x2552a30]` 后 `mov w0,w19` 原样返回；`0x18051d8..0x1805218` 64 B SHA256 `05529e6d760c0db8d1da737d3562acda9791c51c4e036e0a8d5fe00ae1e957ab`）。**算术结论**：`0x1fdd3/0x1fdd4 < 0x720000`，若被传入 SET，将直通写 `0x27008000 + 0x1fdd3/4`。

全流线性 `BL/B` 枚举（OS 3,003,844 words / APP 3,710,976 words；上限 4000/目标）：

| 流 | `BL #0x17baba4` | `B #0x17baba4` | `BL #0x17ba9c0`（GET 参照） | SET 64 KiB 分布 |
|---|---|---|---|---|
| OS | **311** | 0 | 2254 | `0x17a0000..0x17b0000`:259、`0x1850000`:23、`0x17b0000`:16、`0x1700000`:6、`0x1720000`:2、`0x1740000`:2、`0x1630000`:1、`0x1800000`:1、`0x1810000`:1 |
| APP | **445** | 0 | 2118 | `0x3050000`:193、`0x3060000`:164、`0x3070000`:42、`0x2fc0000`:13、`0x2fe0000`:12、`0x31a0000`:7、`0x3290000`:5、`0x3100000`:2、`0x32c0000`:2、`0x32d0000`:2、`0x33b0000`:2、`0x3280000`:1 |

**VERIFIED**：共 **756 个直接 BL 调用者（OS 311 + APP 445）**，无尾跳 `B`。因被调方 `0x17baba4` 无条件执行 `strb w20,[*(0x23dbc30)+w0]`，这 756 处**在结构上是 `0x27008000` 缓存的写入入口**；各调用点运行时是否被执行、w0 运行时取值 `UNTESTED`。

### 2.2 间接写入 `0x1fdd3/0x1fdd4` 核查（VERIFIED 有界 / 动态路径 UNTESTED）

对全部 756 个 ≤0x400 B 窗口分类（窗口上限 800，SHA256 逐窗留存于 `r22c2_windows.json`）：

| 检查项（窗口内） | OS 311 窗 | APP 445 窗 | 等级 |
|---|---|---|---|
| `MOV`/`MOVZ` + `MOVK` 复合构造 `0x1fdd3/0x1fdd4`（任意寄存器） | **0** | **0** | **VERIFIED（有界）**；实际复合值 OS 72 种 / APP 69 种，OS 多为 `0x72xxxx/0x74xxxx`，APP 多为 `0x7201f7..0x7201fe`、`0xf0009/0xf000a` 等 |
| 原始 32-bit 字面量 `0x001fdd3/0x001fdd4` | **0** | **0** | **VERIFIED（有界）** |
| `ADRP+ADD` 字面量池指向 id 值或 `0x23db000`/`0x2700000` 页 | **0** | **0** | **VERIFIED（有界）** |
| `w0` 末次写入者 ≤12 条指令分类 | `add` 204、`mov` 58、`movk` 26、`sub` 19、`ldrh` 1、`cbnz` 1、`ldr` 1、无 1 | `ldrh` 357、`mov` 64、`movk` 12、`add` 10、`ldr` 2 | **VERIFIED（统计）** |

- **半字常量路径结构排他（VERIFIED）**：APP 357 处 `ldrh w0` 与 OS `0x17bac08` 的 `ldrh w0,[x19]` 均为 16-bit 无符号 id，上界 `0xffff < 0x1fdd3 (130259)`；OS `0x17babd0..0x17bac50`（128 B，SHA256 `06ed3c62bfb0f38a430b896813fc18f73a918b7ed8e2624bcab172127b88d428`）的恢复表循环 `cmp w0,#0xfffe; b.hi` 同样限 `≤0xfffe`，对表静态段 `[0x1de25f8,0x1f96710)` 446,533 个 4 B 条目（31,013 种半字 id）核查 `0x1fdd3/4` 命中 **0 处**（SHA256 前 32 hex `34ab0ef5f5b44105b8cca693ca42400c`）。**无 CONFLICT**。
- **动态路径未排除（UNTESTED）**：OS `0x17a84xx` 簇 204 处 `add w0,w25,#k` + 19 处 `sub w0,w19,#1`（`w19=w25-0x5c`）、OS/APP `mov w0,wN` 寄存器传递（58/64）、`movk` 末写者（26/12）以及 `cbnz`/`ldr` 等，其源寄存器运行时范围需跨块数据流或真机观测，本轮有界预筛**不能证明其永不构造 `0x1fdd3/4`**，故标 `UNTESTED`，不得写成「已证无间接写入」。

### 2.3 代表性调用窗口与切片 SHA256（VERIFIED，每窗 0x400 B）

| 流 | BL 地址 | 窗口 | SHA256 | 观察到的 w0 传递 |
|---|---|---|---|---|
| OS | `0x16308b4` | `0x16306b4..0x1630ab4` | `f1504489dd2ad889a84eab0bd5aa7ca214e8e20f28ada36174cd7f3ac5bedc4f` | `mov w0,#0x53d3; mov w1,#2` |
| OS | `0x170d530` | `0x170d330..0x170d730` | `7511ae65033e77a455a421ae03d32d72cbf46f63c4abfd6e28521867aad9675e` | `mov w0,#0xa068; movk w0,#0x73,lsl #16`（`0x73a068`） |
| OS | `0x1722460` | `0x1722260..0x1722660` | `85307c0042d8fc184d7dfc458ce109472c6ce8c10dbf37c1a64968dd4d11315b` | `mov w0,#0x9000; movk w0,#2,lsl #16`（`0x29000`） |
| OS | `0x1742a08` | `0x1742808..0x1742c08` | `9a582862f8bbc6b7a2de435a686475f98fcd652abfb3bfd24f095b442aad284d` | `mov w0,#0x1ae4; movk w0,#1,lsl #16`（`0x11ae4`） |
| OS | `0x17a8480` | `0x17a8280..0x17a8680` | `a1d4ef2112a11aaf72967d1bde0eabaf40a981371d1081426f774a879781dedc` | 动态 `sub w0,w19,#1` / `add w0,w25,#k` 簇（259 处同簇） |
| OS | `0x17bac18` | `0x17baa18..0x17bae18` | `87bd3a4af11075977cb904a0c8318cffb90ba2e833b3ec4b922f6500ec21c329` | `ldrh w0,[x19]`（半字 ≤0xfffe） |
| APP | `0x2fcc410` | `0x2fcc210..0x2fcc610` | `e687dcfb33dc524d54a81c15cb307d819e298b5e0ea03dde30af3ae5d9c5cf63` | `mov w0,#0x9121` |
| APP | `0x3052c1c` | `0x3052a1c..0x3052e1c` | `5ea069b6a1ad5dcdc7c6e6fb0ee82dc66daaf2c9e9ec063cb03aafe155c6315a` | `mov w0,#0x1f7; movk w0,#0x72,lsl #16`（`0x721f7`） |
| APP | `0x33b2ffc` | `0x33b2dfc..0x33b31fc` | `3acf04f630dd07a81f71165de6d0495282ee30bb54764e753c0440f03ee633db` | `mov w0,#0xf120` |
| APP | `0x3057e84` | （0x60 B 核窗 `0x3057e60..0x3057ec0`） | `7c93448050cca38bc5d0bdeee944143c759713b5d34bf69eddecd9f5b4d99aad` | `ldrh w0,[x19,#4]`（半字 ≤0xffff） |

## 3. `0x27008000` 缓存→非易失存储 / DMA 同步链有界检索（有界负结果）

### 3.1 锚点统计（VERIFIED 有界）

| 流 | `ADRP` 页 `0x23db000` | `MOVZ+MOVK` 构造 `0x27008000` | 64-bit 字面量 `0x27008000` | 32-bit 字面量 `0x27008000` |
|---|---|---|---|---|
| OS | **72**（全在 `[0x17b9a3c,0x17c04a4)` 连续 0x27000 B 模块） | **2**：`0x171fb6c`（读）、`0x17bb068`（init 写指针） | 0 | 1（`0x1c0da85`，数据区，窗内 BL=0） |
| APP | **0** | **0** | 0 | 0 |

- 去重 ≤0x400 B 窗口：**19 窗**（OS 19 / APP 0；上限 120，未触顶）；一跳被调方 **30 窗 × ≤0x100 B**（上限 30，触顶）；初始化 helper **4 窗 × ≤0x100 B**。窗口逐条 SHA256 见 `r22c5_persist.json`。
- **关键窗口（VERIFIED）**：`0x17ba8cc..0x17baccc`（SHA256 `c96806680a34751d`）、`0x17bac84..0x17bb084`（`885b7d47a1088e47`）、`0x17bb000..0x17bb400`（`78acbaa68b17b107`）、`0x17bb9c4..0x17bbdc4`（`690ad3629fa6b120`）、`0x17b993c..0x17b9d3c`（`06289417c5109135`）、`0x17b9d70..0x17ba170`（`c6ed0a4f8056e379`）、`0x17ba2c4..0x17ba6c4`（`2f87d3f79c231791`）。窗内 BL 仅命中 OS 内部 `0x17f20c8`（memcpy）、`0x17f22b8`（memset）、GET/SET/CLEAR/INIT/REMAP 与本地模块函数（如 `0x17eecb8`、`0x17ee4b0`、`0x17ee864`、`0x17f16b4`）。
- **直接读入口（VERIFIED）**：OS `0x171fa00..0x171fc40`（576 B，SHA256 `94e623f3e68a530590508f4ae917dd106b1a8e48c24b4606896db5766e05dcf6`）在 `0x171fb6c` 用 `mov x0,#0x8000; movk x0,#0x2700,lsl #16` 直读 `ldrb w0,[x1,x0]`，索引来自 443 项、0x3c 步长表 `0x1c89320`（表 SHA256 `e6172feb782dbeab36fd34f5d48843b6de14373d5aa720ca27626fa7ac7f8317`）；其 `+0x38` 字段仅 `0x720000`/`0x722000` 两值，`0x1fdd3/4` 命中 0。这是读路径，不是 NVRAM/SD 写出。

### 3.2 同步函数 / DMA / 拷贝入口判定

- **VERIFIED（有界）**：19 窗 + 30 一跳被调方窗中，**未检出**带 `NVRAM|SD|FILE|SAVE|EEPROM|BACKUP|DMA|LUT|CONFIG` 关键字的 `ADRP+ADD` 字符串引用；缓存模块 32 KiB `[0x17b9000,0x17c1000)` 字符串扫描（SHA256 前 16 `7c7ac28268ee22a1`，上限 80 条，实际 16 条）关键词命中 0；相邻设置段标签 `[0x1de2800,0x1de2c00)`（SHA256 前 16 `7a44cec5c1ac66eb`）仅见 `MAIN_S/LMAIN_S/LMAIN_E/DMAIN_S/DMAIN_E/MAIN_E/LAZY_S/LAZY_E/FONC_S/FONC_E` 段界标记。
- **UNTESTED（低 VA 边界）**：`0x17f16b4..0x17f17b4`（256 B，SHA256 `4de526a510f267696b98f171d07fd738ee7d5d5cb3a084e4a2048772dd211f28`）调用 `bl #0x591ec`，`0x17ee4b0`/`0x17eecb8` 等调用 `0x4f804`/`0x4ff80`/`0x50468`/`0x5297c`/`0x55838`/`0x57670`/`0x5883c`/`0x5de38` 等**低于 OS 基址 `0x1421000` 的系统调用/底层入口**；这些目标不在 OS/APP 两流 VA 内，无法从本轮两片切片判定其是否为 DMA/SD/NVRAM 写出，语义一律 `UNTESTED`。`0x17bc368..0x17bc468`（256 B，SHA256 `fe970ba15ba297f72465a773cb726a68e8a68bae612f1fda1ceeee3c5ee1dd0b`）的 2 MiB 初始化链同理。

**判定**：「`0x27008000` 缓存→非易失存储（NVRAM/SD/设置文件）同步链」**在本轮有界口径内未获得静态证据（VERIFIED 有界负结果）**；但低 VA 系统调用、lazy/param 其他流与跨块数据流均 `UNTESTED`，故**不得写成「无持久化」**。持久化链是否成立：`UNTESTED / 无静态正证据`。

## 4. 明确结论与证据分级

| 条目 | 等级 | 依据 |
|---|---|---|
| `0x17baba4` 有 756 个直接 BL 调用者（OS 311 + APP 445），结构上均写 `0x27008000 + w0` | **VERIFIED** | §2.1 |
| 756 个 ≤0x400 B 调用窗内无 `0x1fdd3/4` 的 `MOVZ/MOVK` 复合量、32-bit 字面量或 `ADRP+ADD` 字面量池 ID；358 处 `ldrh w0` 半字路径结构排他；恢复表 446,533 条目 0 命中 | **VERIFIED（有界）** | §2.2–2.3 |
| OS `0x17a84xx` 动态 `add/sub` 簇、`mov w0,wN` 寄存器传递等能否在运行时构造 `0x1fdd3/4` | **UNTESTED** | §2.2 |
| `0x27008000` 缓存→NVRAM/SD/设置文件同步函数或 DMA 入口 | **有界未检出（VERIFIED 有界负结果）；低 VA 入口 UNTESTED** | §3 |
| `0x1fdd3/4` 运行时写入是否 VERIFIED | **否（NOT VERIFIED；GET 读 VERIFIED，SET 写入无直接证据且动态路径 UNTESTED）** | §2、docs/283 §3 |
| `0x1fdd3/4` 持久化是否 VERIFIED | **否（NOT VERIFIED；ID 越出 `0x14535c4/0x14535ec` 上界 `0xd68`，有界未见缓存→非易失同步链；不等于无持久化）** | §3、docs/283 §3 |
| `0x1fdd3/4` 菜单归属 /「照片 LUT 两槽选择」业务命名 | **NOT VERIFIED / 继续 INFERENCE** | §3、docs/283 §4 |
| CONFLICT（与 docs/279、docs/283 冲突） | **0 处** | 本轮全部切片 |

**红线**：业务命名继续 `INFERENCE`；不输出补丁地址、不进入 G2/G3/G4、不给出真机动作；真机效果、运行时值、持久化落盘、7.31/其他机型一致性均 `UNTESTED` 且禁止平移。

## 5. 唯一下一步与红线声明

**唯一下一步**：在同等 `STATIC ONLY` / 低 CPU / ≤0x400 B 有界窗口内，对 OS `0x17a84xx` 动态 `add/sub` id 簇（311 个 OS SET 调用者中的 223 处）做源寄存器上界回溯，判定 `0x1fdd3/4` 能否经动态计算到达 `0x17baba4`；仍属 G1 静态线索，不输出补丁地址、不进 G2/G3/G4。

**红线声明**：本轮未触真机、真实 SD 卡、固件 DAT 原件或刷写路径；未跑模拟器、未补丁、未打包、未提交 GitHub；全部结论限于 X-H2S v7.30 静态字节，不得写成真机可用或安全可刷。

## 6. 复现脚本与输出

目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r22_lut_cache/`：`r22c1_callers.py` / `.out.txt`（线性 BL/ADRP 预筛）、`r22c1b_enumerate.py` / `.out.txt` / `r22c1b_hits.json`（756 调用点全枚举）、`r22c2_window_classify.py` / `.out.txt` / `r22c2_windows.json`（756 个 ≤0x400 B 窗分类与 SHA256）、`r22c3_representative.py` / `.out.txt`（MOVZ/MOVK 值普查与代表窗反汇编）、`r22c4_clear_table.py` + `r22c4b_table.py`（清零/恢复循环与半字表排他）、`r22c5_persist.py` / `.out.txt` / `r22c5_persist.json`（19 窗缓存→非易失/DMA 检索）、`r22c6_callees.py`（一跳被调方 30 窗）、`r22c7_summary.py`（聚合与有界字符串）、`r22c8_direct_read.py`（`0x171fb6c` 直接读窗与 443 项表核验）。固定解释器 `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。
