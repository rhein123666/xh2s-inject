# 279 · X-H2S v7.30 照片 LUT / FilmSim 静态锚点有界字节级核验（第22轮）

> **性质与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`。仅只读切片字节、Capstone 5.0.7 静态反汇编与本地字符串池有界检索；未跑模拟器、未补丁、未打包、未触真机 / 真实 SD 卡 / 固件 DAT 原件 / 刷写路径、未提交推送 GitHub、未改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 116。按 docs/266 §L4 执行：永不自动刷写、不碰真实介质、7.30 与 7.31 不可平移、外部机型地址不可搬用、静态结果不得写成真机可用或安全可刷。本文**不输出补丁地址建议**，不进入 G2/G3/G4，G4 维持 `BLOCKED`。

## 1. 输入口径与关键映射订正（VERIFIED）

| 项 | 值 |
|---|---|
| APP（stream_01） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，14,843,904 B，base `0x2CCA000`，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` |
| OS（stream_00） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，12,015,376 B，base `0x1421000`，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` |
| 依据 | docs/274 §1.3 ③ 与 P1、docs/266 §0 四级门禁与 §L4 红线；外部 `arrebolmedia/xh2s-cine-mod` `RE_FILMSIM` 仅 `CITED` 方法论线索，外部 `0x1d1dd88` 为 X-T5 旧锚点，禁止平移 |

**关键订正（VERIFIED，算术 + 字节）**：docs/274 所列外部 X-H2S 库 VA `0x1f3eaa8` / file_off `0xB1DAA8`、全局 count `0x1f6c3a8` / `0xB4B3A8`、chokepoint `0x169b750` / `0x27A750` 三者差值一律为 `0x1421000`，即 **OS stream_00（base `0x1421000`）地址**，并非 APP stream_01（base `0x2CCA000`）地址。在 APP 中 `0x1f3eaa8`、`0x169b750`、`0x1f6c3a8` 均小于 APP 基址、映射越界；若按 APP 文件偏移 `0xB1DAA8` / `0x27A750` / `0xB4B3A8` 读取，只是无关数据/代码（见 §2.4），均非 4 槽库或 chokepoint。外部 setter `0x31796d0`、dispatch `0x373acb0`、build `0x32408a4`/`0x3240534`/`0x3240a2c` 与 APP 基址差值 `0x2CCC000 ≈ 0x2CCA000`，属 APP 段。

## 2. 锚点逐条字节与反汇编核验

### 2.1 OS 候选库 `0x1f3eaa8` / count=4（VERIFIED 字节与边界；业务名 INFERENCE）

- `0x1f3eaa8`（off `0xb1daa8`）前 128 B SHA256 `9a30518a5a8329fc7eead42721875f1680f92bb05df73871e035a2a96f4cdc7f`：起始字节 `00 00 00 00 00 00 00 00 00 01 00 00 00 00 00 00 00 02 ... 00 0f 00 00 00 00 00 00`，为 u64 递增索引 0..7（对应 8 parity-bank 结构，仅结构 VERIFIED）。
- 全局 count `0x1f6c3a8`（off `0xb4b3a8`）：`04 00 00 00 00 00 00 00` = u64 4；后续 `0x1f6c3b0` = `00 70 90 ff 00 00 00 00 1e 00 00 00 02 00 00 00`；`0x1f6c380..0x1f6c3c0` SHA256 `e3ed0de33119950426ab197685d5434904d88cef999e10ecef07e0914e6c4f4c`。
- 四个连续 `0xb640` B 表槽（每槽切片 SHA256，VERIFIED）：

| 槽 | VA | file_off | 前 16 B（u64 小端） | 切片 SHA256 |
|---|---|---|---|---|
| 0 | `0x1f3eaa8` | `0xb1daa8` | 0,256,512,768,1024,1280,1536,1792,2048,2304,2560,2816,3072,3328,3584,3840 | `b0e6c2e3c3a5c852ff1cd906a05a54e9cea379c51b503e2c5fb87b55c8a3b040` |
| 1 | `0x1f4a0e8` | `0xb290e8` | 0,255,507,752,987,1211,1423,1621,1806,1978,2138,2320,2565,2816,3079,3353 | `e002ef88688377dbc978d90756c2172a9a5bdc32bb9c17aa69734ae6f290207c` |
| 2 | `0x1f55728` | `0xb34728` | 与槽 0/1 不重复，后段出现大值（如 682918480287） | `15ab0890f570c27473d5a3496999cc4adc950672a3bbc8d837939972f5491ac8` |
| 3 | `0x1f60d68` | `0xb3fd68` | 与前三槽不重复 | `0dafeb91f76cda5008daeee7bc961fa09291730b2d0b5e024e60ef87bca6bc3b` |

- 边界闭合：`0x1f3eaa8 + 4 * 0xb640 = 0x1f6c3a8`，恰好紧邻 u64 count=4；各槽 `@+0x16b8`（729×8）16 B 互异（槽 0 为 `00 07 00 04 00 02 00 00 00 08 00 04 00 02 00 00`），各槽末端 16 B 全零。**VERIFIED**：4 个等步长 `0xb640` 数据块 + 紧邻计数 4；「3D LUT cube / 12-bit 输出 / Color Chrome 共享变体」为 `INFERENCE`，未赋业务名。
- 外部 X-T5 旧锚点核对：OS `0x1d1dd88`（off `0x8fcd88`）64 B SHA256 `5fb2463558222bb873c3247fb7f3b1acbcd53371f940994b8bf8307ba878eb64`，字节 `d8 1b d8 1b 13 10 13 10 00 00 00 00 ed ef ed ef 28 e4 ...`，为 12-bit 三元组样式，非本 4 槽库起始；**禁止平移的判据本地成立**。

### 2.2 OS chokepoint `0x169b750`（VERIFIED 字节与语义）

`0x169b700..0x169b800`（256 B）SHA256 `9dd8f980ae9759f48d312c1b616b80c3ae26870291d525c931cf9edd9e8bb49e`；`0x169b680..0x169b800`（384 B 簇）SHA256 `2c028b676a59c18de5669673e0cccee0016d0617ae65635c018023f49c55c8a7`。`0x169b750` 反汇编：

```text
169b750  824600b0  adrp     x2, #0x1f6c000
169b754  42a843b9  ldr      w2, [x2, #0x3a8]
169b758  1f0000f1  cmp      x0, #0
169b75c  4010417a  ccmp     w2, w1, #0, ne
169b760  29010054  b.ls     #0x169b784
169b764  e103012a  mov      w1, w1
169b768  03c896d2  mov      x3, #0xb640
169b76c  024500f0  adrp     x2, #0x1f3e000
169b770  42a02a91  add      x2, x2, #0xaa8
169b774  2108039b  madd     x1, x1, x3, x2
169b778  010000f9  str      x1, [x0]
169b77c  20008052  mov      w0, #1
169b780  c0035fd6  ret
169b784  00008052  mov      w0, #0
169b788  feffff17  b        #0x169b780
```

**VERIFIED 语义**：以 `[0x1f6c3a8]`=4 为上界检查 `w1`，计算 `&0x1f3eaa8[w1 * 0xb640]` 写入 `*x0`，返回 1/0；这是**按槽取指针 API，不是直接读 cube 内容的函数**，也不是按 sim 分派。邻函数（VERIFIED）：`0x169b6fc..0x169b748` 为 `0xb640` B 逐 4 B `ldr w2,[x3,x1]; str w2,[x0,x1]` 拷贝循环（越界返回 0）；`0x169b78c..0x169b794` 为 count getter（`adrp x0,#0x1f6c000; ldr w0,[x0,#0x3a8]; ret`）；`0x169b798` 起调用 `bl #0x17f22b8`（memset `0xb640`）与两次 `bl #0x169b474`（`w2=0/1`）。

### 2.3 APP 按 file_off 对照（VERIFIED 负结果）

把外部 file_off 直接套到 APP 段并加 `0x2CCA000`：`0xB1DAA8`（VA `0x37e7aa8`）64 B SHA256 `e575a2c2167ea66659b25ed1ff796a414e0d466858cc48fa745a98f1fa44b871`，字节 `ea 36 01 00 dc 37 01 00 ...`；`0x27A750`（VA `0x2f44750`）64 B SHA256 `03bef326a0452b4d999730976739a684f445cfd30380bae52292d1b3e816f954`，字节 `1f 44 00 71 80 02 00 54 ...`；`0xB4B3A8`（VA `0x38153a8`）64 B SHA256 `e6dc58fb4ba88697dc2cb73f255526faf1d92e29e9761bf2ec3bf6bd97325db6`。三者均非 4 槽表或 chokepoint，确认这些候选锚点必须按 OS 基址 `0x1421000` 解释。

## 3. 有界回溯：setter / 枚举 / 派发 / 消费链

扫描窗口上限：APP `0x3179000..0x317b000`（0x2000）BL/ADRP 命中 0，`0x323f000..0x3241000`（0x2000）命中 4，`0x373a000..0x373b400`（0x1400）命中 0；OS `0x1699000..0x169c000`（0x3000）命中 5；各反汇编窗 128–760 B。排除条件：不做全局 CFG、不做全镜像无界扫描、不把小于段基址的 VA 强行解释为段内偏移。

### 3.1 APP setter `0x31796d0` 与 23 项 halfword 派发（VERIFIED 编码；业务名 INFERENCE）

`0x31796b0..0x31797f0`（320 B）SHA256 `3a8ef99bf0dd1cdd800479ad4f13f6e5d9a65d8d659848bc081331cd7beac8e0`：

```text
31796d0  805e79b9  ldr      w0, [x20, #0x395c]
31796d4  1f580071  cmp      w0, #0x16
31796d8  28120054  b.hi     #0x317991c
31796dc  012e00b0  adrp     x1, #0x373a000
31796e0  21c03291  add      x1, x1, #0xcb0
31796e4  21586078  ldrh     w1, [x1, w0, uxtw #1]
31796e8  62000010  adr      x2, #0x31796f4
31796ec  41a8218b  add      x1, x2, w1, sxth #2
31796f0  20001fd6  br       x1
```

23 halfwords 表 `0x373acb0..0x373acdc`（46 B）SHA256 `5d362a517795ba2a1b28b7f549d467b8bdac7fb0a131933beaaad1dd9e1a6976`。enum→写入 `[x0,#0x1d]` 内部码（VERIFIED 编码）：0→1、1→3、2→拒绝、3→2、4→拒绝、5→0xa、6→拒绝、7→6、8→8、9→7、10→9、11→5、12→4、13→`0xb`、14→0xc、15→0xe、16→0xd、17→0xf、18→0x10、19→0x11、20→0x12、21→0x13、22→0x14；其余分支写 `+0x15/+0x19/+0x21` 等 develop-job 字段（`x19+0x200` 区域）。enum 13→`0xb` 与外部所述 Classic Chrome 映射吻合，但业务字段名保持 `INFERENCE`。

### 3.2 "cube 不按 sim 选择"的有界核验（VERIFIED 有界成立；非全局断言）

- 消费链 A（4 槽全遍历，VERIFIED）：APP `0x3240a28..0x3240d20`（760 B）SHA256 `10f084524422d376a6563894ff525699f3d5b69acc0ee97d472fa89365495130`：`0x3240a28 add w20,w20,#1`；`0x3240a2c cmp w20,#4`；`0x3240a30 b.eq #0x32409b4`；`0x3240a34 and w23,w20,#0xff`；`0x3240a38 mov w1,w20`；`0x3240a3c add x0,sp,#0xa8`；`0x3240a40 bl #0x169b750`；`0x3240a08 mov w2,#0xb640`；`0x3240a10 bl #0x17f20c8`（OS memcpy）。索引直接来自 0..3 循环计数，与 sim 无关。
- 消费链 B（按设置 id 选槽，VERIFIED）：APP `0x32400a8`（384 B）SHA256 `afaf5509278e6abf4010ab483d992db12296978556d944ae0bea109c8641fae4` 读取 OS helper `0x1853394` 后得到的设置 id `0x1fdd3`（`w21=0`）/ `0x1fdd4`（`w21=1`），经 `bl #0x17ba9c0` 取 `&0xff` 作为槽字节 `[sp+0x9b]`；`0x3240be4 bl #0x169b78c` 与 `cmp w0,w2; b.ls #0x3240ce8` 做上界钳制为 `count-1`；`0x3240bf4 cmp w19,#1` 后 `0x3240c04 bl #0x169b750` 取槽指针。
- sim 参数去向（VERIFIED 有界）：APP build `0x32408a4..0x32409a0`（252 B）SHA256 `86087f9b824377535f1ce7e3f0a26d268197b2844e43557c021154abffc326df`，`w26=w1`、`0x324099c mov w20,#0`、`0x3240998 bl #0x3240534`；矩阵分支 `0x3240530..0x3240670`（320 B）SHA256 `14ba265deb0c0c2665f7a90e375294c5d39c3a31e9b64924f9bc647b845851da`（`0x3240534 bl #0x32388a0`、`bl #0x32388e0`，半字写 x19+2..+0x24）；`0x32407a0..0x32408e0`（320 B）SHA256 `d321ab0aca69bb951b9ca4a1241d2bee774ddff468ed4a8506315dad8f06b2ae`（magic `0x33445353`/`0x3344534d`、`0x33444c53`/`0x33444c4d`）；`0x32409a0..0x3240ae0`（320 B）SHA256 `d126644509f31453be041831eb2a1fd7464be389708ffe772743fd9fa93a21fe`；`0x323fd7c`（384 B）SHA256 `d480f00287b2fcd86d2b109974bbafa435846675d7fa9dca39be2e623e2832a0` 按 `w1=0/1` 从参数结构拷贝 18 个 s16，`w26` 仅传入该函数作分支，未进入 `0x169b750` 索引寄存器。
- 结论：在已核验的 A/B 两消费者与 build 有界窗口内，**cube 槽索引由循环计数或设置 id `0x1fdd3/0x1fdd4` 决定，不由 sim enum 决定**；「cube 不按 sim 选择」本地 `VERIFIED（有界窗口）`。不得扩张为全镜像无 sim 依赖断言（有界负结果）；设置 id 的业务语义仍为 `INFERENCE`。

## 4. 本地 7.30 字符串池有界线索（仅 INFERENCE）

脚本 `r22_s5_strings.py`，正则 `FILM.?SIM|FILMSIM|3D.?LUT|CUSTOM.?LUT|LUT|CUBE|CLUT|CHROME|ACROS|ETERNA|PRO.?NEG|PROVIA|ASTIA|VELVIA|CLASSIC.?CHROME|MONOCHROME`，可打印长度 ≥6，每窗口 ≤2 MiB、每窗命中上限 60、总报告 195 条（窗口 SHA 见原始输出 `r22_s5_strings.out.txt`）：

| 窗口（VA） | 字节 | 命中 | 窗口 SHA256 | 代表线索 |
|---|---|---|---|---|
| OS `[0x1800000,0x1a00000)` | 2,097,152 | 61 (CAPPED) | `2ce95771607fc96bcde0b6b53464448cb7ec122cfdaa2cca638b4c52047125ec` | `0x19225b0 UI:AUTOSET:ui_film_sim_val Error`、`0x196d378 MODE_FSIM_CLASSIC_CHROME`、`0x19794b8 UI_SETP_FILM_SIM_SET`、`0x1984638 UI_SETP_FILM_SIM`、`0x1984730 UI_SETP_FILM_SIM_SELECT`、`0x199d6e8 UI_MENU_KIND_FUNC_FILM_SIM` |
| OS `[0x1a00000,0x1c00000)` | 2,097,152 | 61 (CAPPED) | `ee650d810c726c9cbdd9274f54a54e85933f6c5e0530a7c81729986fafe88f07` | `0x1a05a90 ICO_MENU_FILMNAMEBG_PROVIA_C2`、`0x1a05b50 ..._C_CHROME_C2`、`0x1a05cd0 ..._ETERNA_C4`、`0x1a05d60 ..._ETERNA_BLEACHBYPASS_C2` |
| OS `[0x1c00000,0x1e00000)` | 2,097,152 | 0 | `51f73497dd85ee8c7343967f787cef3126cb3bf3a5d395b2639a4908d5ec7ba7` | 无 |
| OS `[0x1e00000,0x1f96710)` | 1,664,784 | 2 | `9165f4d03187d6e1bc6e128cbd7292e34e8f889e4e7247fd8f3c2d9115cc1055` | 见输出 |
| APP `[0x3400000,0x3600000)` | 2,097,152 | 61 (CAPPED) | `cb093e79c0780215869502e89d2143a2a3b198e6f24e9af3912c8c3e168a3291` | `0x34c46d8 UI_MENUCOM_ITEM_FILM_SIM`、`0x34d1ae0 UI_Q_MENU_FILM_SIMULATION`、`0x34dad18 UI_FILM_SIM_STD`、`0x34dad80 UI_FILM_SIM_CHROME`、`0x34dae48 UI_FILM_SIM_CLASSIC_CHROME`、`0x34daeb8 UI_FILM_SIM_ETERNA`、`0x34daed0 UI_FILM_SIM_BLEACH_BYPASS`、`0x34daf90 UI_FILM_SIM_AUTO` |
| APP `[0x3600000,0x3800000)` | 2,097,152 | 13 | `e4f42c5ce85e6397be280d4fcedcafaf9541d4f2cf19d26aa625decf0ca476bf` | `0x3724e18 3DLUT_S`、`0x3724e20 3DLUT_E`、`0x3725460 HDR_LUT_EEPROM_DR1_ERROR!!`、`0x37254a0 HDR_LUT_EEPROM_FSIM_ERROR!!`、`0x373adf8 reccfSetDevelopParaFilmSimulation`、`0x373ae60 reccfSetDevelopParaColorChromeEffect`、`0x373ae88 reccfSetDevelopParaColorChromeEffectBlue`、`0x373be60 recmvGet3DLUTParamWorkArea` |
| APP `[0x3800000,0x3a00000)` | 2,097,152 | 0 | `75ede49af5d5ca96c04088dd53038ad0b6804afc655ba716b7c34a9f5c522a11` | 无 |

这些字符串仅证明本地存在官方 FilmSim 菜单/图标/`3DLUT_S`..`3DLUT_E`、HDR LUT EEPROM 报错与 `recmvGet3DLUTParamWorkArea` 等线索；在已扫窗口内**未检出 `CUSTOM_LUT` / `USER_LUT` 等自定义 LUT 文件加载标识**（出现的 `CUSTOM` 仅属 `CUSTOM_SUPER_RESOLUTION_ZOOM`），亦未证菜单/持久化自定义 LUT 入口。全部为 `INFERENCE`，不作业务结论。

## 5. 证据分级总览与边界

| 条目 | 等级 | 依据 |
|---|---|---|
| 4 槽 `0xb640` 数据块 + 紧邻 count=4（`0x1f6c3a8`）；映射属 OS `0x1421000` | **VERIFIED**（字节/算术） | §2.1、§2.3 |
| `0x169b750` = 按槽取指针 API（边界检查 `cmp w2,w1` + `madd x1,x1,#0xb640,x2`） | **VERIFIED**（反汇编） | §2.2 |
| 外部 `0x1d1dd88` 非本库；APP 同名 file_off 非库/chokepoint | **VERIFIED**（负结果） | §2.1、§2.3 |
| setter `0x31796d0` + 23 halfwords `0x373acb0` + enum 13→`0xb` | **VERIFIED**（编码）；业务名 `INFERENCE` | §3.1 |
| 有界窗口内 cube 不按 sim 选择（索引来自计数 0..3 与设置 id `0x1fdd3/0x1fdd4`） | **VERIFIED（有界）**；全局无依赖 `UNTESTED` | §3.2 |
| 4 块是「3D LUT cube / 12-bit / Color Chrome 变体」、设置 id 与 develop 字段业务语义、自定义 LUT 加载与 C1–C7 互斥 | `INFERENCE` | §2.1、§3.1–4 |
| 真机效果、运行时写入、7.31/其他机型一致性、补丁可行性 | `UNTESTED` / 禁止平移 | docs/266 L4 |

**扫描窗口与排除**：仅上述有界窗口（最大单窗 2 MiB，字符串每窗 60 命中上限，反汇编窗 128–760 B）；排除全镜像无界指令扫描、全局 CFG、指针表/跨块数据流/间接跳转穷举；所有小于所在段基址的 VA 不解释为段内偏移。负结果仅在这些窗口内成立。

## 6. 唯一下一步与红线声明

**唯一下一步**：在同等 STATIC ONLY / 低 CPU 边界内，对 APP `0x32400a8` 附近 `bl #0x17ba9c0` 与设置 id `0x1fdd3/0x1fdd4` 的 GET/SET 读写来源做 ≤0x400 B 有界回溯，以判定这两槽选择 id 的持久化/菜单归属（仍属 G1 静态线索，不输出补丁地址、不进 G2/G3/G4）。

**红线声明**：本轮未触真机、真实 SD 卡、固件 DAT 原件或刷写路径；未跑模拟器、未补丁、未打包、未提交 GitHub；全部结论限于 X-H2S v7.30 静态字节，不得写成真机可用或安全可刷。

## 7. 复现脚本与输出

目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r22_photo_lut/`：`r22_s1_anchors.py` / `.out.txt`（锚点字节与反汇编）、`r22_s2_chain.py` / `.out.txt`（4 槽切片、chokepoint 簇、BL/ADRP 命中）、`r22_s4_enum.py` / `.out.txt`（23 halfwords 分派与 build 循环）、`r22_s5_strings.py` / `.out.txt`（7 窗字符串池线索）。固定解释器 `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。
