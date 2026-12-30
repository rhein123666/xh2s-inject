# 281 · LUT 监看外部锚点 × X-H2S v7.30 逐条编码级对账

- 轮次：第 22 轮并行静态任务；日期：2026-12-30；文档编号：`281_LUT_MONITOR_ANCHOR_CROSSCHECK_2026-12-30.md`。
- 约束：**STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED**。不跑模拟器、不打补丁、不打包、不写 SD、不触真机/原件/刷写路径、不提交/推送 GitHub、不改 `116/CONTINUOUS_TASKS.md` 与 `PROJECT_STATE.md`、不覆盖旧文档、不占高 CPU（无全镜像 CFG/无界扫描）。
- 方法：参照 `docs/273_ARREBOL_RE_AF_CROSSCHECK_2026-12-30.md` 逐条编码级对账格式；按 docs/274「②LUT 监看」与「方法层红线」、docs/266 分层门禁执行。每个入口解码窗口 **≤0x400 B**，Capstone 5.0.7 线性反汇编，记录原始字节、反汇编、完整切片 SHA256。
- 工具链：`C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7；脚本与输出见 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r22_lut_monitor/`（`r22_final.py`、`r22_final_evidence.json`、`r22_final.out.txt`、`r22_recon.py`、`r22_probe.py`、`r22_detail.py` 及其 `.out.txt`）。
- 校验基线：APP `stream-00840274_app.bin`（14,843,904 B，base `0x2CCA000`）SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`（与任务指定一致）；OS `stream-00300274_os.bin`（12,015,376 B，base `0x1421000`）SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 判定语义：`VERIFIED` 仅指字节/局部编码等价，**不等于业务命名或功能可用**；`CONFLICT` 指编码与 CITED 声明在局部不符；`UNTESTED` 指本轮有界窗口未覆盖或未做对应扫描。外部地址一律 **CITED，禁止平移**。

## 1. 外部锚点归属与 RE 证据等级（CITED，禁止平移）

本地外部 repo 缓存：`E:/AIWorkspace/GPT/Temp/xh2s_ext/`（docs/274 所引用的同一批 RE 文档）；未联网，未在 `E:/AIWorkspace/cache/` 发现 `arrebolmedia/xh2s-cine-mod` 完整仓库，故仅依据该批 RE 文档已记录线索做 7.30 本地有界核验。证据等级：`L1` = 对 X-H2S v7.30 的反汇编级 RE 声明；`L2` = 对 v7.31 的反汇编级 RE 声明（**跨版本不可平移业务命名**）；`L3` = 外部源码/计划级 CITED；`L4` = 外部自承未验证或实现 INFERENCE。

| 外部来源 | 机型/版本归属 | RE 证据等级 | 与本任务相关的 CITED 线索 |
|---|---|---|---|
| `RE_FALSE_COLOR.md` | X-H2S **v7.30**；外部标「VERIFICADO por disasm, stream_00 base 0x1421000」 | L1（核心显示寄存器/FLUSH/COMMIT）；`commit 无 bl xref` 依赖外部 full scan 记 L4；false-color LUT 填充为候选 L4 | bank0 `0xff990000`、bank1 `0xff9a0000`（两个内部面板，**bank1≠HDMI**，后置 LCD 900×600 在 bank1）；HDMI 独立发射器 `0xffd22000`；镜像 `0x29b9320+bank*0x10f0`、getter `0x1751c6c`；SNAPSHOT `~0x1750560`（`0x1750590` 读 +0x50..0x84、`0x1750690` 读 +0x1d8..0x1ec 至 `x21+0x8e8`）；FLUSH bank1 `0x1757d20`/`0x1757e00`、bank 选择 `0x1757d0c`；COMMIT `0x1757f00`/bank0 `0x1759300`；MMIO `0x5de10`/`0x5de38`；+0x08 bit20/bit16 enables、OSD0 +0x58/+0x50、OSD1 +0x1e4/+0x1e0、stride 3600 B / ~2.06 MiB；zebra `0x147656c`/`0x1476578`/`0x1472230`/`0x1bddf00`/`0x1bddf20`；ABGR8888 PREMULTIPLICATED、alpha=255 覆盖；`tools/falsecolor-preview/ire_lut.py` 1024 项 host 资产 |
| `COLOR_CHROME_VIDEO.md` | X-H2S **v7.31**（自述「VERIFICADO en firmware 7.31」），**≠7.30** | L2（7.31 局部 RE）；计划 B「把 CC bake 进 movie 3D LUT」为 L4 INFERENCE | movie 3D LUT work-area `0x7fd00000`、getter `0x3180244`、函数名串 `0x373be60`、builder `0x3240988`、唯一 chokepoint `0x169b750`、count `[0x1f6c3a8]`=4、base `0x1f3eaa8`、stride `0xb640`（4 个 RIFP 立方体）；边界线索 `0xffd02000`、`0xffd08100..0x081a4`、`0x318e338` |
| `RE_FILMSIM.md` | X-H2S 7.30 target（实现计划，非逐字节 RE） | L3/L4 | develop 参数基 `0xffd02000`、`FilmLut::from_table_bytes`、`recmvGet3DLUTParamWorkArea`、选择性色彩 `0xffd08100`；movie 3D LUT 注入与 CC 复用属 INFERENCE |
| `patches.json` | 声明「firmware 7.30」；本轮特征 mostly 7.30 | L3/L4；`false_color_osd` blocker 自承「Nada verificado contra el stream todavía」 | 仅作动机/元数据 CITED，**不得视作可用补丁或已验证实现** |

## 2. 逐条编码级对账总表（27 条；每窗口 ≤0x400 B）

| # | 外部地址 CITED | 归属/等级 | 本地窗口与结论 | 切片 SHA256（完整） | 语义边界 |
|---|---|---|---|---|---|
| A01 | `0x1751c6c / 0x29b9320+bank*0x10f0` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1751c40..0x1751cc0 · **VERIFIED** · `0x1751c6c e003002a / mov w0, w0` | `c16753a0e829dec038ea350ad694700dd39285da3ddf39abcc96b674c38a6982` | RAM 镜像寄存器 getter；CITED 不平移 |
| A02 | `~0x1750560 / shadow x21+0x8e8` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1750560..0x17505a0 · **VERIFIED** · `0x1750570 000180d2 / mov x0, #8` | `eef92d9d37dd1b2e4aed8ab0b274eaaa707b6409a1e66e63f77dd5f26b960b9e` | SNAPSHOT 头；shadow 布局为外部 CITED |
| A03 | `0x1750590 (+0x50..0x84)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1750580..0x17505c0 · **VERIFIED** · `0x1750590 000a80d2 / mov x0, #0x50` | `bb8644192e99662cc6db78f204c5dd89ae63ed557c35f3d27abd8b43c9c5e02a` | bank1 OSD0 读；OSD0 组基 +0x58/+0x50 |
| A04 | `0x1750690 (+0x1d8..0x1ec)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1750680..0x17506c0 · **VERIFIED** · `0x1750690 003b80d2 / mov x0, #0x1d8` | `02510a93aa0350ee7ebeaf0273e29ca3c2585429726a0e8c2db588038f274f66` | bank1 OSD1 读；OSD1 组基 +0x1e4/+0x1e0 |
| A05 | `0x1757d0c (w28)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1757cf0..0x1757d30 · **VERIFIED** · `0x1757d0c bc9d0034 / cbz w28, #0x17590c0` | `22cbe3e8767ee1e75f180937135da3ed8699c380d4b8de375e268f00fdc397aa` | FLUSH bank 选择；w28 语义 CITED |
| A06 | `0x1757d10 (+0x08 bit20/bit16)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1757d10..0x1757d30 · **VERIFIED** · `0x1757d10 000180d2 / mov x0, #8` | `c98321abb9b7279d59cc50b5eea62abca6bd4d4afdf420b71d1311931f3010cc` | bank1 OSD enable 寄存器写 |
| A07 | `0x1757d20 (+0x50..)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1757d20..0x1757d60 · **VERIFIED** · `0x1757d20 000a80d2 / mov x0, #0x50` | `62c81809f4db9e7f476a4516be2385d8c14554ae8834399b4912c8727a95374d` | bank1 OSD0 FLUSH 起点 |
| A08 | `0x1757e00 (+0x1e4)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1757e00..0x1757e20 · **VERIFIED** · `0x1757e00 803c80d2 / mov x0, #0x1e4` | `8211321ccc1394d2c042bfc17cf6cc6994787be987d3b12ad39d13ce43a6df60` | bank1 OSD1 FLUSH 起点 |
| A09 | `0x1757f00 (COMMIT picture)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1757f00..0x1757f20 · **VERIFIED** · `0x1757f00 807080d2 / mov x0, #0x384` | `c4ab504ee1ab0f70cff39d84955f0fd01b218d60d9fe306e973bc079a98e1174` | bank1 picture +0x380..0x5e4 |
| A10 | `0x1759300 (bank0 COMMIT)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x17592c0..0x1759340 · **VERIFIED** · `0x17592c0 007080d2 / mov x0, #0x380` | `f43155874ab0c6f323478bc7c9ff7c0476ebac3411c9b9bf9d638a0958c2c667` | bank0 picture +0x380.. |
| A11 | `0x5de10 (MMIO store)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1757d10..0x1758110 · **VERIFIED** · `0x1757d18 3e18a497 / bl #0x5de10` | `10a132c61552b97141b465f88383f2534b2f4e60343b9341b17e994997acf359` | BL 目标编码 VERIFIED；helper 本体在解码流外 |
| A12 | `0x5de38 (MMIO load)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1750560..0x1750960 · **VERIFIED** · `0x1750578 3036a497 / bl #0x5de38` | `8b085e032725915e44c59c335f227ca82b9b0d06c0fa6015b343c0bd4fd7b7b8` | BL 目标编码 VERIFIED；helper 本体在解码流外 |
| A13 | `0x1757f00 无 bl xref / category2` | RE_FALSE_COLOR · 7.30 · L1/L4 | `OS` 0x1757f00..0x1758000 · **UNTESTED** · `0x1757f00 807080d2 / mov x0, #0x384` | `8359a79045e16efd24804dfcfa0e46ed7a04d56b3a128f69012fba9b993fc05a` | 外部 full-scan 结论；本轮不做全镜像 xref 复扫 |
| A14 | `0x147656c (UI_SETP_MOVIE_ZEBRA_SETTING)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1476560..0x14765a0 · **VERIFIED** · `0x147656c 60280090 / adrp x0, #0x1982000` | `dfb29a9f6107ee2729d7d6eb57d26e92d2f546061414da3a7a9aecc11c04620f` | 仅编码 VERIFIED；业务名 CITED/INFERENCE |
| A15 | `0x1476578 (+level)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1476570..0x14765b0 · **VERIFIED** · `0x1476578 60280090 / adrp x0, #0x1982000` | `adfcdb907068fc7607983dc0177f53c46e69e436df46d05639a86c8d91275a23` | 同上；+level 语义 CITED |
| A16 | `0x1472230 (通用 setter)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1472230..0x1472250 · **VERIFIED** · `0x1472230 c0035fd6 / ret` | `b04ad01d3aa85b3be8f7d87b4b576ec803705c93bbc39825122a8ff7de456e40` | ret 尾 thunk；通用 setter 语义 UNTESTED |
| A17 | `0x1bddf00 (eModeZebra)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1bddf00..0x1bddf20 · **VERIFIED** · `0x1bddf00 654d6f64655a656272612025… / ASCII b'eModeZebra %s->%s\r\n\x00\x00\x00\x00\x00\t$INPUT '` | `18f0b2252dd4733a233d7bc0e01249a5f7d8189f726ae0ff05b31c6acffab02f` | 属性字符串 VERIFIED，非代码 |
| A18 | `0x1bddf20 (uwModeZebraLevel)` | RE_FALSE_COLOR · 7.30 · L1 | `OS` 0x1bddf20..0x1bddf40 · **VERIFIED** · `0x1bddf20 75774d6f64655a656272614c… / ASCII b'uwModeZebraLevel %d->%d\r\n'` | `c3a630630cb18139903d1876b8b3a05d8266cd35db498e0e931e058f5fc0b29d` | 属性字符串 VERIFIED，非代码 |
| A19 | `0xffd22000 (HDMI 发射器)` | RE_FALSE_COLOR · 7.30 · L3 | `OS` 0x1757c00..0x1758000 · **UNTESTED** · `0x1757d14 40f3bff2 / movk x0, #0xff9a, lsl #16` | `1109e61f24fb85846f7f985b736a2d484d28fb6a6b49a2ba52e3f7695a0abf07` | 外部自承不在显示寄存器模型；源码级 CITED |
| A20 | `~0x1757c00-0x1757f00 false-color LUT` | RE_FALSE_COLOR · 7.30 · L4 | `OS` 0x1757d00..0x1758100 · **UNTESTED** · `0x1757f00 807080d2 / mov x0, #0x384` | `d9df7d67dec2c003725ff87a2e68d5d6091dcd08d794731dfcdcf46ff8c12460` | 外部标候选未验证；1024 项色 LUT 属 host 资产 |
| A21 | `0x3180244 (work-area getter)` | COLOR_CHROME_VIDEO · 7.31 · L2 | `APP` 0x3180240..0x3180280 · **CONFLICT** · `0x3180244 0c000014 / b #0x3180274` | `c0e15c21271598f593e35985f30851a99a248d5214e3409851664bfde79371ae` | 跨版本 CITED，禁止平移至 7.30 业务名 |
| A22 | `0x373be60 (函数名串)` | COLOR_CHROME_VIDEO · 7.31 · L2 | `APP` 0x373be60..0x373bea0 · **VERIFIED** · `0x373be60 7265636d7647657433444c55… / ASCII b'recmvGet3DLUTParamWorkArea'` | `9a847667b044e76e6309931f270e57e1a4fb50dc991341882229e8cb99f75aa0` | 外部已订正为仅函数名字符串 |
| A23 | `0x3240988 (movie LUT builder)` | COLOR_CHROME_VIDEO · 7.31 · L2 / RE_FILMSIM · CITED | `APP` 0x3240a10..0x3240a50 · **VERIFIED** · `0x3240a2c 9f120071 / cmp w20, #4` | `19bcaf26cd86707597edfdaffe5448462c72816966717b17a10dfd36a6f87d85` | 仅局部 4 次循环与调用编码 VERIFIED |
| A24 | `0x169b750 共享 chokepoint` | COLOR_CHROME_VIDEO · 7.31 · L2 | `APP` 0x3240bd0..0x3240c10 · **VERIFIED** · `0x3240be4 ea6a9197 / bl #0x169b78c` | `4133fd9fc82c764cd392f9a42d48a2141227dbbe1a562d12aca772d43a432980` | 编码等价 VERIFIED；业务名 INFERENCE |
| A25 | `0x169b750 / [0x1f6c3a8] / 0x1f3eaa8` | COLOR_CHROME_VIDEO · 7.31 · L2 | `OS` 0x169b750..0x169b790 · **VERIFIED** · `0x169b750 824600b0 / adrp x2, #0x1f6c000` | `79d2deac9b45a4c419d17b289eadeda8b4a557e7f9a13916f42ecf531615b9bf` | 照片侧由 r22-photo-lut-anchor 并行核验；此处仅记共享引用 |
| A26 | `0x7fd00000 (movie 3D LUT work-area)` | COLOR_CHROME_VIDEO · 7.31 · L2 | `APP` 0x31801c0..0x31805c0 · **UNTESTED** · `0x31801cc c02d00f0 / adrp x0, #0x373b000` | `01be44d60f365a5bb2a5107ac54743f403d0911095a28eeb85a5bdf771dce79b` | 7.31 归属；7.30 有界窗口无该常量编码 |
| A27 | `0x318e338 (post-flush 候选)` | COLOR_CHROME_VIDEO · 7.31 · L2/L4 | `APP` 0x318e320..0x318e360 · **CONFLICT** · `0x318e338 c0035fd6 / ret` | `1260d7cc36130678a76f0779ed9e1383b67943485db13afcebddd675defc72e9` | CC 视频边界线索，非 LUT 监看主体 |

分布：**VERIFIED 21 / CONFLICT 2 / UNTESTED 4**（共 27 条；OS 流 20 条、APP 流 7 条）。

## 3. 逐条证据明细（原始字节 / 反汇编 / 切片 SHA256）

### A01 · VERIFIED · OSD image mirror getter 0x29b9320+bank*0x10f0
- 外部 CITED：`0x1751c6c / 0x29b9320+bank*0x10f0`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：RAM 镜像寄存器 getter；CITED 不平移
- 本地：`OS` 流，窗口 `0x1751c40..0x1751cc0`（128 B），切片 SHA256 `c16753a0e829dec038ea350ad694700dd39285da3ddf39abcc96b674c38a6982`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x1751c68`  `f5ffff17`  `b #0x1751c3c`
- **关键** `0x1751c6c`  `e003002a`  `mov w0, w0`
- 上下文 `0x1751c70`  `021e82d2`  `mov x2, #0x10f0`

### A02 · VERIFIED · SNAPSHOT 头: x21+0x8e8 shadow 目标 + bl 0x5de38
- 外部 CITED：`~0x1750560 / shadow x21+0x8e8`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：SNAPSHOT 头；shadow 布局为外部 CITED
- 本地：`OS` 流，窗口 `0x1750560..0x17505a0`（64 B），切片 SHA256 `eef92d9d37dd1b2e4aed8ab0b274eaaa707b6409a1e66e63f77dd5f26b960b9e`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x175056c`  `386a0034`  `cbz w24, #0x17512b0`
- **关键** `0x1750570`  `000180d2`  `mov x0, #8`
- 上下文 `0x1750574`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- **关键** `0x1750578`  `3036a497`  `bl #0x5de38`
- 上下文 `0x175057c`  `b3a22391`  `add x19, x21, #0x8e8`

### A03 · VERIFIED · SNAPSHOT OSD0 0xff9a0000+0x50..0x84
- 外部 CITED：`0x1750590 (+0x50..0x84)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：bank1 OSD0 读；OSD0 组基 +0x58/+0x50
- 本地：`OS` 流，窗口 `0x1750580..0x17505c0`（64 B），切片 SHA256 `bb8644192e99662cc6db78f204c5dd89ae63ed557c35f3d27abd8b43c9c5e02a`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x175058c`  `602e0039`  `strb w0, [x19, #0xb]`
- **关键** `0x1750590`  `000a80d2`  `mov x0, #0x50`
- 上下文 `0x1750594`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- **关键** `0x1750598`  `2836a497`  `bl #0x5de38`
- 上下文 `0x175059c`  `605200b9`  `str w0, [x19, #0x50]`

### A04 · VERIFIED · SNAPSHOT OSD1 0xff9a0000+0x1d8..0x1ec
- 外部 CITED：`0x1750690 (+0x1d8..0x1ec)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：bank1 OSD1 读；OSD1 组基 +0x1e4/+0x1e0
- 本地：`OS` 流，窗口 `0x1750680..0x17506c0`（64 B），切片 SHA256 `02510a93aa0350ee7ebeaf0273e29ca3c2585429726a0e8c2db588038f274f66`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x175068c`  `608600b9`  `str w0, [x19, #0x84]`
- **关键** `0x1750690`  `003b80d2`  `mov x0, #0x1d8`
- 上下文 `0x1750694`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- **关键** `0x1750698`  `e835a497`  `bl #0x5de38`
- 上下文 `0x175069c`  `60da01b9`  `str w0, [x19, #0x1d8]`

### A05 · VERIFIED · bank 选择 cbz w28 -> bank0
- 外部 CITED：`0x1757d0c (w28)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：FLUSH bank 选择；w28 语义 CITED
- 本地：`OS` 流，窗口 `0x1757cf0..0x1757d30`（64 B），切片 SHA256 `22cbe3e8767ee1e75f180937135da3ed8699c380d4b8de375e268f00fdc397aa`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x1757d08`  `21781f12`  `and w1, w1, #0xfffffffe`
- **关键** `0x1757d0c`  `bc9d0034`  `cbz w28, #0x17590c0`
- 上下文 `0x1757d10`  `000180d2`  `mov x0, #8`

### A06 · VERIFIED · bank1 enable +0x08 store via bl 0x5de10
- 外部 CITED：`0x1757d10 (+0x08 bit20/bit16)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：bank1 OSD enable 寄存器写
- 本地：`OS` 流，窗口 `0x1757d10..0x1757d30`（32 B），切片 SHA256 `c98321abb9b7279d59cc50b5eea62abca6bd4d4afdf420b71d1311931f3010cc`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x1757d10`  `000180d2`  `mov x0, #8`
- 上下文 `0x1757d14`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- **关键** `0x1757d18`  `3e18a497`  `bl #0x5de10`
- 上下文 `0x1757d1c`  `815240b9`  `ldr w1, [x20, #0x50]`

### A07 · VERIFIED · bank1 OSD0 FLUSH +0x50.. via bl 0x5de10
- 外部 CITED：`0x1757d20 (+0x50..)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：bank1 OSD0 FLUSH 起点
- 本地：`OS` 流，窗口 `0x1757d20..0x1757d60`（64 B），切片 SHA256 `62c81809f4db9e7f476a4516be2385d8c14554ae8834399b4912c8727a95374d`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x1757d20`  `000a80d2`  `mov x0, #0x50`
- 上下文 `0x1757d24`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- **关键** `0x1757d28`  `3a18a497`  `bl #0x5de10`
- 上下文 `0x1757d2c`  `815640b9`  `ldr w1, [x20, #0x54]`

### A08 · VERIFIED · bank1 OSD1 FLUSH +0x1e4.. via bl 0x5de10
- 外部 CITED：`0x1757e00 (+0x1e4)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：bank1 OSD1 FLUSH 起点
- 本地：`OS` 流，窗口 `0x1757e00..0x1757e20`（32 B），切片 SHA256 `8211321ccc1394d2c042bfc17cf6cc6994787be987d3b12ad39d13ce43a6df60`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x1757e00`  `803c80d2`  `mov x0, #0x1e4`
- 上下文 `0x1757e04`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- **关键** `0x1757e08`  `0218a497`  `bl #0x5de10`
- 上下文 `0x1757e0c`  `81ea41b9`  `ldr w1, [x20, #0x1e8]`

### A09 · VERIFIED · bank1 COMMIT picture +0x380..0x5e4
- 外部 CITED：`0x1757f00 (COMMIT picture)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：bank1 picture +0x380..0x5e4
- 本地：`OS` 流，窗口 `0x1757f00..0x1757f20`（32 B），切片 SHA256 `c4ab504ee1ab0f70cff39d84955f0fd01b218d60d9fe306e973bc079a98e1174`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x1757f00`  `807080d2`  `mov x0, #0x384`
- 上下文 `0x1757f04`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- **关键** `0x1757f08`  `c217a497`  `bl #0x5de10`
- 上下文 `0x1757f0c`  `818643b9`  `ldr w1, [x20, #0x384]`

### A10 · VERIFIED · bank0 COMMIT picture 0xff990000+0x380..
- 外部 CITED：`0x1759300 (bank0 COMMIT)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：bank0 picture +0x380..
- 本地：`OS` 流，窗口 `0x17592c0..0x1759340`（128 B），切片 SHA256 `f43155874ab0c6f323478bc7c9ff7c0476ebac3411c9b9bf9d638a0958c2c667`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x17592c0`  `007080d2`  `mov x0, #0x380`
- 上下文 `0x17592c4`  `20f3bff2`  `movk x0, #0xff99, lsl #16`
- 上下文 `0x17592fc`  `819643b9`  `ldr w1, [x20, #0x394]`
- **关键** `0x1759300`  `807280d2`  `mov x0, #0x394`
- 上下文 `0x1759304`  `20f3bff2`  `movk x0, #0xff99, lsl #16`

### A11 · VERIFIED · bl 0x5de10 目标编码 VERIFIED；helper 本体 UNTESTED
- 外部 CITED：`0x5de10 (MMIO store)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：BL 目标编码 VERIFIED；helper 本体在解码流外
- 本地：`OS` 流，窗口 `0x1757d10..0x1758110`（1024 B），切片 SHA256 `10a132c61552b97141b465f88383f2534b2f4e60343b9341b17e994997acf359`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x1757d14`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- **关键** `0x1757d18`  `3e18a497`  `bl #0x5de10`
- 上下文 `0x1757d1c`  `815240b9`  `ldr w1, [x20, #0x50]`

### A12 · VERIFIED · bl 0x5de38 目标编码 VERIFIED；helper 本体 UNTESTED
- 外部 CITED：`0x5de38 (MMIO load)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：BL 目标编码 VERIFIED；helper 本体在解码流外
- 本地：`OS` 流，窗口 `0x1750560..0x1750960`（1024 B），切片 SHA256 `8b085e032725915e44c59c335f227ca82b9b0d06c0fa6015b343c0bd4fd7b7b8`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x1750574`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- **关键** `0x1750578`  `3036a497`  `bl #0x5de38`
- 上下文 `0x175057c`  `b3a22391`  `add x19, x21, #0x8e8`

### A13 · UNTESTED · commit 无 bl xref / category2 每帧回调：本轮不做全镜像 xref 扫描
- 外部 CITED：`0x1757f00 无 bl xref / category2`（RE_FALSE_COLOR · 7.30 · L1/L4）；语义边界：外部 full-scan 结论；本轮不做全镜像 xref 复扫
- 本地：`OS` 流，窗口 `0x1757f00..0x1758000`（256 B），切片 SHA256 `8359a79045e16efd24804dfcfa0e46ed7a04d56b3a128f69012fba9b993fc05a`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x1757f00`  `807080d2`  `mov x0, #0x384`
- 上下文 `0x1757f04`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`

### A14 · VERIFIED · UI_SETP_MOVIE_ZEBRA_SETTING 编码 VERIFIED；业务名 CITED/INFERENCE
- 外部 CITED：`0x147656c (UI_SETP_MOVIE_ZEBRA_SETTING)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：仅编码 VERIFIED；业务名 CITED/INFERENCE
- 本地：`OS` 流，窗口 `0x1476560..0x14765a0`（64 B），切片 SHA256 `dfb29a9f6107ee2729d7d6eb57d26e92d2f546061414da3a7a9aecc11c04620f`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x1476568`  `32efff17`  `b #0x1472230`
- **关键** `0x147656c`  `60280090`  `adrp x0, #0x1982000`
- 上下文 `0x1476570`  `00e03e91`  `add x0, x0, #0xfb8`

### A15 · VERIFIED · +level 同模式 adrp/add/b #0x1472230
- 外部 CITED：`0x1476578 (+level)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：同上；+level 语义 CITED
- 本地：`OS` 流，窗口 `0x1476570..0x14765b0`（64 B），切片 SHA256 `adfcdb907068fc7607983dc0177f53c46e69e436df46d05639a86c8d91275a23`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x1476574`  `2fefff17`  `b #0x1472230`
- **关键** `0x1476578`  `60280090`  `adrp x0, #0x1982000`
- 上下文 `0x147657c`  `00603f91`  `add x0, x0, #0xfd8`

### A16 · VERIFIED · 通用 setter 尾 thunk: ret；语义 UNTESTED
- 外部 CITED：`0x1472230 (通用 setter)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：ret 尾 thunk；通用 setter 语义 UNTESTED
- 本地：`OS` 流，窗口 `0x1472230..0x1472250`（32 B），切片 SHA256 `b04ad01d3aa85b3be8f7d87b4b576ec803705c93bbc39825122a8ff7de456e40`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x1472230`  `c0035fd6`  `ret`
- 上下文 `0x1472234`  `20280090`  `adrp x0, #0x1976000`

### A17 · VERIFIED · ASCII prop 串 eModeZebra %s->%s
- 外部 CITED：`0x1bddf00 (eModeZebra)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：属性字符串 VERIFIED，非代码
- 本地：`OS` 流，窗口 `0x1bddf00..0x1bddf20`（32 B），切片 SHA256 `18f0b2252dd4733a233d7bc0e01249a5f7d8189f726ae0ff05b31c6acffab02f`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x1bddf00`  `654d6f64655a656272612025732d3e25730d0a00000000000924494e50555420`  `ASCII b'eModeZebra %s->%s\r\n\x00\x00\x00\x00\x00\t$INPUT '`

### A18 · VERIFIED · ASCII prop 串 uwModeZebraLevel %d->%d
- 外部 CITED：`0x1bddf20 (uwModeZebraLevel)`（RE_FALSE_COLOR · 7.30 · L1）；语义边界：属性字符串 VERIFIED，非代码
- 本地：`OS` 流，窗口 `0x1bddf20..0x1bddf40`（32 B），切片 SHA256 `c3a630630cb18139903d1876b8b3a05d8266cd35db498e0e931e058f5fc0b29d`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x1bddf20`  `75774d6f64655a656272614c6576656c2025642d3e25640d0a00000000000000`  `ASCII b'uwModeZebraLevel %d->%d\r\n'`

### A19 · UNTESTED · HDMI 0xffd22000 外部基址：有界窗口无等价立即数/字面量，仅 bank0/1 已证
- 外部 CITED：`0xffd22000 (HDMI 发射器)`（RE_FALSE_COLOR · 7.30 · L3）；语义边界：外部自承不在显示寄存器模型；源码级 CITED
- 本地：`OS` 流，窗口 `0x1757c00..0x1758000`（1024 B），切片 SHA256 `1109e61f24fb85846f7f985b736a2d484d28fb6a6b49a2ba52e3f7695a0abf07`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x1757d10`  `000180d2`  `mov x0, #8`
- **关键** `0x1757d14`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`
- 上下文 `0x1757d18`  `3e18a497`  `bl #0x5de10`

### A20 · UNTESTED · false-color ABGR8888 1024 项 luma 色 LUT 填充：窗口无对应编码
- 外部 CITED：`~0x1757c00-0x1757f00 false-color LUT`（RE_FALSE_COLOR · 7.30 · L4）；语义边界：外部标候选未验证；1024 项色 LUT 属 host 资产
- 本地：`OS` 流，窗口 `0x1757d00..0x1758100`（1024 B），切片 SHA256 `d9df7d67dec2c003725ff87a2e68d5d6091dcd08d794731dfcdcf46ff8c12460`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 上下文 `0x1757efc`  `818243b9`  `ldr w1, [x20, #0x380]`
- **关键** `0x1757f00`  `807080d2`  `mov x0, #0x384`
- 上下文 `0x1757f04`  `40f3bff2`  `movk x0, #0xff9a, lsl #16`

### A21 · CONFLICT · getter 0x3180244 实为链表清除分支，无 0x7fd00000 即刻值
- 外部 CITED：`0x3180244 (work-area getter)`（COLOR_CHROME_VIDEO · 7.31 · L2）；语义边界：跨版本 CITED，禁止平移至 7.30 业务名
- 本地：`APP` 流，窗口 `0x3180240..0x3180280`（64 B），切片 SHA256 `c0e15c21271598f593e35985f30851a99a248d5214e3409851664bfde79371ae`；流 SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- 上下文 `0x3180240`  `220000f9`  `str x2, [x1]`
- **关键** `0x3180244`  `0c000014`  `b #0x3180274`
- 上下文 `0x3180248`  `c01f8012`  `mov w0, #-0xff`

### A22 · VERIFIED · ASCII 函数名串 recmvGet3DLUTParamWorkArea（仅字符串）
- 外部 CITED：`0x373be60 (函数名串)`（COLOR_CHROME_VIDEO · 7.31 · L2）；语义边界：外部已订正为仅函数名字符串
- 本地：`APP` 流，窗口 `0x373be60..0x373bea0`（64 B），切片 SHA256 `9a847667b044e76e6309931f270e57e1a4fb50dc991341882229e8cb99f75aa0`；流 SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- **关键** `0x373be60`  `7265636d7647657433444c5554506172616d576f726b417265610000000000000000000000000000`  `ASCII b'recmvGet3DLUTParamWorkArea'`

### A23 · VERIFIED · movie LUT builder 循环 cmp w20,#4 + bl 0x169b750
- 外部 CITED：`0x3240988 (movie LUT builder)`（COLOR_CHROME_VIDEO · 7.31 · L2 / RE_FILMSIM · CITED）；语义边界：仅局部 4 次循环与调用编码 VERIFIED
- 本地：`APP` 流，窗口 `0x3240a10..0x3240a50`（64 B），切片 SHA256 `19bcaf26cd86707597edfdaffe5448462c72816966717b17a10dfd36a6f87d85`；流 SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- 上下文 `0x3240a28`  `94060011`  `add w20, w20, #1`
- **关键** `0x3240a2c`  `9f120071`  `cmp w20, #4`
- 上下文 `0x3240a30`  `20fcff54`  `b.eq #0x32409b4`
- 上下文 `0x3240a3c`  `e0a30291`  `add x0, sp, #0xa8`
- **关键** `0x3240a40`  `446b9197`  `bl #0x169b750`
- 上下文 `0x3240a44`  `00fbff34`  `cbz w0, #0x32409a4`

### A24 · VERIFIED · 第二次 bl 0x169b750 + bl 0x169b78c；与照片库共享 chokepoint
- 外部 CITED：`0x169b750 共享 chokepoint`（COLOR_CHROME_VIDEO · 7.31 · L2）；语义边界：编码等价 VERIFIED；业务名 INFERENCE
- 本地：`APP` 流，窗口 `0x3240bd0..0x3240c10`（64 B），切片 SHA256 `4133fd9fc82c764cd392f9a42d48a2141227dbbe1a562d12aca772d43a432980`；流 SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- 上下文 `0x3240be0`  `32fdff97`  `bl #0x32400a8`
- **关键** `0x3240be4`  `ea6a9197`  `bl #0x169b78c`
- 上下文 `0x3240be8`  `e26f4239`  `ldrb w2, [sp, #0x9b]`
- 上下文 `0x3240c00`  `e0430291`  `add x0, sp, #0x90`
- **关键** `0x3240c04`  `d36a9197`  `bl #0x169b750`
- 上下文 `0x3240c08`  `a0080034`  `cbz w0, #0x3240d1c`

### A25 · VERIFIED · chokepoint 编码: count [0x1f6c3a8], base 0x1f3eaa8, stride 0xb640
- 外部 CITED：`0x169b750 / [0x1f6c3a8] / 0x1f3eaa8`（COLOR_CHROME_VIDEO · 7.31 · L2）；语义边界：照片侧由 r22-photo-lut-anchor 并行核验；此处仅记共享引用
- 本地：`OS` 流，窗口 `0x169b750..0x169b790`（64 B），切片 SHA256 `79d2deac9b45a4c419d17b289eadeda8b4a557e7f9a13916f42ecf531615b9bf`；流 SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- **关键** `0x169b750`  `824600b0`  `adrp x2, #0x1f6c000`
- 上下文 `0x169b754`  `42a843b9`  `ldr w2, [x2, #0x3a8]`
- 上下文 `0x169b768`  `03c896d2`  `mov x3, #0xb640`
- **关键** `0x169b76c`  `024500f0`  `adrp x2, #0x1f3e000`
- 上下文 `0x169b770`  `42a02a91`  `add x2, x2, #0xaa8`
- **关键** `0x169b774`  `2108039b`  `madd x1, x1, x3, x2`
- 上下文 `0x169b778`  `010000f9`  `str x1, [x0]`

### A26 · UNTESTED · 0x7fd00000 work-area 常量本轮有界窗口未证；7.31 归属禁平移
- 外部 CITED：`0x7fd00000 (movie 3D LUT work-area)`（COLOR_CHROME_VIDEO · 7.31 · L2）；语义边界：7.31 归属；7.30 有界窗口无该常量编码
- 本地：`APP` 流，窗口 `0x31801c0..0x31805c0`（1024 B），切片 SHA256 `01be44d60f365a5bb2a5107ac54743f403d0911095a28eeb85a5bdf771dce79b`；流 SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- 上下文 `0x31801c8`  `01008052`  `mov w1, #0`
- **关键** `0x31801cc`  `c02d00f0`  `adrp x0, #0x373b000`
- 上下文 `0x31801d0`  `00803991`  `add x0, x0, #0xe60`
- 上下文 `0x3180240`  `220000f9`  `str x2, [x1]`
- **关键** `0x3180244`  `0c000014`  `b #0x3180274`
- 上下文 `0x3180248`  `c01f8012`  `mov w0, #-0xff`

### A27 · CONFLICT · 0x318e338 为 ret（前邻 str w1,[x0,#0x4fc]），非 bl 0x30faf58 后候选
- 外部 CITED：`0x318e338 (post-flush 候选)`（COLOR_CHROME_VIDEO · 7.31 · L2/L4）；语义边界：CC 视频边界线索，非 LUT 监看主体
- 本地：`APP` 流，窗口 `0x318e320..0x318e360`（64 B），切片 SHA256 `1260d7cc36130678a76f0779ed9e1383b67943485db13afcebddd675defc72e9`；流 SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- 上下文 `0x318e334`  `01fc04b9`  `str w1, [x0, #0x4fc]`
- **关键** `0x318e338`  `c0035fd6`  `ret`
- 上下文 `0x318e33c`  `41008052`  `mov w1, #2`

## 4. 显示路径 vs 照片 LUT/FilmSim 库；共享 chokepoint 证据

### 4.1 两条路径分离
- **LUT 监看显示路径（本任务主体）**：位于 OS 流 `0x1421000` 基址段，以 `0xff990000`（bank0 内部面板）与 `0xff9a0000`（bank1 内部面板 / 后置 LCD 900×600）为显示合成器寄存器库，经 RAM 镜像 `0x29b9320+bank*0x10f0`（A01）、SNAPSHOT（A02–A04）、FLUSH/COMMIT（A05–A10）与 MMIO helper（A11–A12）落地。CPU 侧 zebra 参数 plumbing 为 `0x147656c`/`0x1476578`→`0x1472230` 与属性串 `0x1bddf00`/`0x1bddf20`（A14–A18）。**HDMI 为独立发射器 `0xffd22000`（A19，UNTESTED），不属于 bank0/bank1 显示寄存器模型**。
- **照片 LUT/FilmSim 库（并行 `r22-photo-lut-anchor` 范围，本轮不重复核验）**：`0x1f3eaa8` 与 `0x169b750` 及其 C1–C7/无独立 LUT 结论由该并行任务负责；本轮只在 movie 3D LUT 路径中记录对 `0x169b750` 的调用编码证据，不对照片侧表项内容、ID 映射或业务命名下结论，避免重复或冲突。

### 4.2 共享 chokepoint：仅记录证据，不推断业务名
- A25（OS `0x169b750`）：`adrp x2,#0x1f6c000; ldr w2,[x2,#0x3a8]` → count `[0x1f6c3a8]`；`mov x3,#0xb640; adrp x2,#0x1f3e000; add x2,x2,#0xaa8; madd x1,x1,x3,x2; str x1,[x0]` → base `0x1f3eaa8`、stride `0xb640`。编码与 7.31 CITED 描述等价，但业务命名沿用 7.31 仍属 **INFERENCE**。
- A23（APP `0x3240a10..0x3240a50`）：`0x3240a2c cmp w20,#4` 四循环内 `0x3240a40 446b9197 bl #0x169b750`；A24（APP `0x3240bd0..0x3240c10`）：`0x3240be4 bl #0x169b78c` 与 `0x3240c04 d36a9197 bl #0x169b750`。即 **APP 侧 movie 3D LUT 生成路径与 OS 侧照片 LUT 库共享同一读取 chokepoint `0x169b750`（VERIFIED 编码等价）**。
- 结论边界：共享的是 4 项 × `0xb640` 的查表读取编码；是否构成同一业务「LUT 库」、7.30 是否具备同名电影 LUT 监看功能，均不作推断，**仅记录证据**。

## 5. 结论、门禁状态与唯一下一步

1. **VERIFIED（21 条）**：A01–A12、A14–A18、A22–A25。涵盖 bank0/bank1 显示寄存器编码、镜像 getter、SNAPSHOT/FLUSH/COMMIT、MMIO helper 的 BL 目标编码、zebra plumbing/属性串、`recmvGet3DLUTParamWorkArea` 函数名串、movie 3D LUT builder 四循环与共享 chokepoint `0x169b750` 的全部局部字节/反汇编。
2. **CONFLICT（2 条）**：
   - A21 `0x3180244`（APP）：局部为 `0x3180240 str x2,[x1]; 0x3180244 0c000014 b #0x3180274; 0x3180248 mov w0,#-0xff` 的链表清除/错误返回分支，并非外部 7.31 所称直接返回 work-area 的 getter；A26 在 `0x31801c0..0x31805c0`（0x400 B）内也未见 `0x7fd00000` 立即数或字面量。**不得平移**。
   - A27 `0x318e338`（APP）：局部为 `0x318e334 str w1,[x0,#0x4fc]; 0x318e338 c0035fd6 ret`，与外部 7.31「`bl 0x30faf58` 之后」的 post-flush 注入候选局部编码不符；且属 CC 视频边界，非 LUT 监看主体。
3. **UNTESTED（4 条）**：A13（commit 无 `bl` xref/每帧 category2 回调：外部 full-scan 结论，本轮未做全镜像 xref 复扫）；A19（HDMI `0xffd22000`：有界窗口无等价编码，外部自承不在显示寄存器模型）；A20（false-color ABGR8888 1024 项 luma→色 LUT 填充：窗口无对应编码，外部自承候选）；A26（`0x7fd00000` work-area 常量：7.31 归属，7.30 有界窗口未证）。另有外部 source-repo 常量 `0xffd02000`（develop params）、`0xffd08100..0x081a4`（selective_colour）与通用 `0x1ef1aa8` Setp 表基址：本轮无可定位的 7.30 代码编码锚点，列为 UNTESTED 边界线索，不进入显示路径结论。
4. **可平移性**：v7.30 L1 显示路径锚点经本地编码等价核验（A01–A12、A14–A18），仍仅作 CITED 线索、不平移到其它版本或机型；v7.31 L2 电影 3D LUT 锚点（A21–A27）**禁止跨版本平移业务命名与行为**，仅 A22–A25 的局部编码形式在 7.30 存在等价；`0x5de10`/`0x5de38` helper 本体位于本轮 APP/OS 解码流之外（VA < OS base `0x1421000`），仅 BL 调用编码 VERIFIED。
5. **门禁**：本轮为静态编码对账，**不进入 G1 补丁/打包流程，不提出补丁字节，不给出真机步骤**。业务命名与「在 X-H2S v7.30 上实现 LUT 监看的可行性」保持 **INFERENCE / UNTESTED**；G2–G4 状态未变（真机 NOT TESTED）。
6. **唯一下一步**：将本表作为 CITED 编码线索交回主代理，与并行 `r22-photo-lut-anchor` 的 `0x169b750`/`0x1f3eaa8` 照片侧结论做一次共享 chokepoint 边界合并（仅合并证据、不提补丁、不启动 G2/G3/G4）。
