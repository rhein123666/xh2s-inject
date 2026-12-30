# 282 · X-H2S v7.30 S-curve 对焦速度 / 虚拟稳定器外部锚点与本地有界线索核验（第22轮）

> **性质与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`。仅只读有界字节切片、Capstone 5.0.7 线性反汇编与本地字符串池有界检索；未跑模拟器、未补丁、未打包、未写 SD、未触真机 / 真实 SD 卡 / 固件 DAT 原件 / 刷写路径、未提交或推送 GitHub、未改 `116/CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / `docs/116_*`。按 `docs/266` §L4 与 `docs/274` §3 执行：**外部地址一律 `CITED`、禁止平移到 7.30 或真机**；业务命名、AF 改善可行性保持 `INFERENCE` / `UNTESTED`；本文**不输出补丁地址、不给真机动作**，G3 FAIL / G4 BLOCKED 不变。

## 1. 外部两项功能的锚点归属与证据等级（CITED，不平移）

主来源：`arrebolmedia/xh2s-cine-mod` HEAD `991dd91ce08d5f95e9ea1bf78f513ea847676ee2`（<https://github.com/arrebolmedia/xh2s-cine-mod>，2026-12-30 读取），本地只读文本副本 `E:/AIWorkspace/GPT/Temp/xh2s_ext/` 与 `E:/AIWorkspace/cache/tmp/research_external_20261229/arrebolmedia/`；汇总口径见 `docs/274` §1.7 / §1.8。

| 项 | 外部锚点 / 自述 | 机型·版本归属 | 外部证据等级 | 本地可平移性 |
|---|---|---|---|---|
| ⑦ S-curve 对焦速度 | `tools/scurve_model.py`（`v_cmd = v_max·min(r/d_brake,1)^p`，`v_max=4.0, d_brake=0.45, p=0.7, a_max=40.0, fps=24.0`，65 点归一化 `table_r_vnorm`）；`docs/DEV_BOARD.md` §7「DISEÑO LISTO, parche pendiente de RE」；行为来自 edvardrants 视频，外部自标 `DATO no verificación`；脚本自述「NO toca firmware；注入 drive 需另做 RE/desensamblado」 | 模型纯 host，无机型/版本；预期载荷为 SD-boot RAM 注入 7.30 DAT，但**未给任何固件 VA / 表 / 写者** | `CITED` + `INFERENCE`（真实行为收益与注入点均未证） | **无外部固件地址可平移**；仅控制律思路可作为纯 host 原型参考（`docs/274` §3.2） |
| ⑧ 虚拟稳定器（pro-shake / operador virtual） | `docs/DEV_BOARD.md` §8「IDEA NUEVA, sin RE aún」；候选 (a) 反用 DIS/EIS 逐帧 crop 偏移（软件优先）、(b) IBIS sensor-shift（机械高风险）；候选方向 `recmvrReccRoute 0x3185f4c` / `RESZ` / `CREATE_VDC` | §8 末尾明写「Anclar a 7.31」；`0x3185f4c` 属同仓旧 `DEV_BOARD.md` 锚点，已被 `COLOR_CHROME_VIDEO.md` 订正为 `0x3185fec`（另有 `0x318a3c8`→`0x318a468`）；`RE_RECORDING_MODES.md` 的 `0x37806b0` / `0x3aee0f8` / `0x1f3f0b0` 亦为外部候选 | `CITED`（概念草稿）+ `INFERENCE` + `UNTESTED`；外部自承无 RE、无逐帧 crop 注入器 VA | **全部 `CITED`，禁止平移**；本地仅核对这些 VA 在 7.30 镜像中「有什么字节」，不赋业务名、不作注入点 |

> 外部仓库内部一致性提示（沿用 `docs/274` §0）：`DEV_BOARD.md` 旧锚点 `0x3185f4c` 与同仓订正版 `0x3185fec` 并存；本文两者分别登记为 E8-1 / E8-2，均仅作只读字节核对。

## 2. 本地 7.30 有界核对口径（VERIFIED）

| 项 | 值 |
|---|---|
| APP（stream_01） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`（与 `E:/AIWorkspace/cache/xh2s_fwup0027_unpacked/stream_01_0x840274.bin` 同源），14,843,904 B，base `0x2CCA000`，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` |
| OS（stream_00） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，12,015,376 B，base `0x1421000`，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` |
| 工具链 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone `5.0.7`（AArch64 小端线性反汇编，`detail` 仅用于共存检查） |
| 窗口与上限 | **每条证据入口切片 ≤0x400 B**（实际 8–384 B），逐条给 VA、file_off、原始字节、切片 SHA256；字符串池预筛窗口 APP `[0x3400000,0x3800000)`（4 MiB）、OS `[0x1800000,0x1e00000)`（6 MiB），沿用 `docs/279` §4 口径，正则命中上限 60/窗；浮点常数预筛仅 APP `[0x3447000,0x344b000)`（16 KiB，4 字节对齐 u32，6 个外部 float 常数） |
| 排除条件 | ① 不建全局 CFG、不做全镜像无界扫描；② 字符串仅取可打印 ASCII ≥6，排除 `INTERVAL_STABILIZATION` / `DOTLCD_POWOFF_STABILIZATION`（定时拍摄/休眠稳定，非影像 IS，见 E8-12）与 `RELEASE` 等噪声；③ `0` 命中只代表该有界窗口/编码口径负结果，**不等于全镜像不存在**；④ 不重扫 `0x4940588` 写者，仅读取 0x10 B 检查是否落盘；⑤ 外部 VA 仅作「本地 7.30 同地址字节是什么」的核对，不构成平移或业务认证 |

## 3. 逐条锚点字节核对（17 条，每入口 ≤0x400 B）

判定口径：`VERIFIED` = 仅指本地字节/反汇编/字符串存在性或算术归属；`CONFLICT` = 外部归属/语义与本地字节或映射冲突；`UNTESTED` = 无固件锚点或需运行期/真机。所有业务命名与注入可行性均为 `INFERENCE` / `UNTESTED`。

### 3.1 ⑦ S-curve 对焦速度（5 条）

| ID | 来源 / 锚点 | 窗口（VA，file_off，字节） | 原始字节 / 反汇编要点 | 切片 SHA256 | 判定 |
|---|---|---|---|---|---|
| E7-1 | 外部 `scurve_model.py` / `DEV_BOARD.md` §7（CITED，无 VA） | 预筛 APP `[0x3447000,0x344b000)`（16 KiB）；证据切片 APP `0x3447c48..0x3447d20`（off `0x77dc48`，216 B） | 6 个外部 float 常数 `4.0/0.45/0.7/40.0/24.0/1/24` 对应 u32 `0x40800000/0x3ee66666/0x3f333333/0x42200000/0x41c00000/0x3d2aaaab` 在预筛窗口 **0 命中**；切片首字节 `fd 7b b5 a9 fd 03 00 91`（`af_task_main` 序言）；`0x3447d10 14608052 5480a072` = `mov w20,#0x300; movk w20,#0x402,lsl#16` ⇒ `0x4020300`，与 6 常数均不符 | 预筛 `647b299b0e07bb344d83987ded1f8f690a08a31791370ceae2e35d42a9018e01`；切片 `760229d07b35c66ba4b1e9f638e6b9203a87238dce7aec93fda719c92d0920a9` | **UNTESTED**（无固件 VA；局部 float 0 命中为 VERIFIED 有界负结果，不排除整数/定点实现） |
| E7-2 | 本地 7.30 官方对焦速度枚举串 | OS `0x196fb00..0x196fc80`（off `0x54eb00`，384 B） | `0x196fb20 4d 4f 44 45 5f 41 46 5f 45 58 5f 41 46 53 50 45 45 44 5f 50 34` = `MODE_AF_EX_AFSPEED_P4`；同簇 `MODE_AF_EX_AFSPEED_MIN/M5/M4/M3/M2/M1/0/P1/P2/P3/P5/MAX`（`0x196fb38`–`0x196fc40`，末串 `4d 4f 44 45 5f 41 46 5f 45 58 5f 41 46 53 50 45 45 44 5f 4d 41 58`） | `f5146bde2e6f1f92a1614353c83bd1428baca6b2e307d409bf377f49ed4231cd` | **VERIFIED**（枚举串存在；「对应 S-curve 速度表」为 INFERENCE/UNTESTED） |
| E7-3 | 本地 7.30 AF-C 加减速菜单串 | OS `0x19ebf00..0x19ebf80`（off `0x57df00`，128 B） | `0x19ebf48 4d 53 47 5f 49 54 45 4d 5f 41 46 43 43 55 53 5f 41 43 43 45 4c 44 45 43 45 4c` = `MSG_ITEM_AFCCUS_ACCELDECEL`；`0x19ebf68 MSG_TITLE_ACCELDECEL`；同簇 `MSG_OTHER_ACCELDECEL_HI/LOW`（见 `r22_a2_strings.out.txt`） | `3102a03b0dca6947f3b5deb2820b0691f1e60d86cbd0be152d6ec5b057b18c8b` | **VERIFIED**（加减速菜单标识存在；与 S-curve 控制律关系 INFERENCE/UNTESTED） |
| E7-4 | 本地 7.30 性能模式 AF 提速串 | APP `0x34d29c0..0x34d2a40`（off `0x77a9c0`，128 B） | `0x34d2a00 55 49 5f 50 45 52 46 4f 52 4d 41 4e 43 45 5f 41 46 5f 53 50 45 45 44 5f 55 50` = `UI_PERFORMANCE_AF_SPEED_UP`；OS 镜像同义 `PF_AF_SPEED_UP` @`0x196f633` | `fd40e84d4395aef3673dba8df0ce1c65d68bcc26f1329f95178d8a4dfcfc40af` | **VERIFIED**（字符串存在；速度语义/实现未证） |
| E7-5 | 本地 7.30 任务名池 | OS `0x19d3300..0x19d3380`（off `0x572300`，128 B） | `0x19d3358 54 53 4b 5f 4d 4f 56 45 49 53` = `TSK_MOVEIS`；同簇 `TSK_MOVDC`/`TSK_MOVRSZ`/`TSK_LENSDC`/`TSK_ZOOM`/`TSK_FOCUS` | `fcbbe83dca8bf5966264bb0130b7319f3b32c5cbee7c911c41584a5004d7f758` | **VERIFIED**（任务名标签存在；无速度查找表或 tick 写者） |

### 3.2 ⑧ 虚拟稳定器（12 条）

| ID | 来源 / 锚点 | 窗口（VA，file_off，字节） | 原始字节 / 反汇编要点 | 切片 SHA256 | 判定 |
|---|---|---|---|---|---|
| E8-1 | 外部 `DEV_BOARD.md` §8 `recmvrReccRoute 0x3185f4c`（CITED 旧锚点，7.31 口径） | APP `0x3185f00..0x3185f80`（off `0x4bbf00`，128 B） | `0x3185f4c fd 7b bc a9 fd 03 00 91` = `stp x29,x30,[sp,#-0x40]!; mov x29,sp`（函数序言）；窗口内 BL 目标 `0x30e7a6c`/`0x30e793c`/`0x316cf68`；AF 链目标直接引用 **0** | `686ef662bbc4d596aaf32ef2fd5ab6f96f1aad0a630cb0b2a186b8d8af1cfe0f` | **VERIFIED**（函数序言字节存在）/ DIS-EIS crop 注入器语义 **UNTESTED**，禁止平移 |
| E8-2 | 外部 `COLOR_CHROME_VIDEO.md` 订正 `0x3185fec`（CITED） | APP `0x3185fc0..0x3186040`（off `0x4bbfc0`，128 B） | `0x3185fec e2 03 17 aa 21 00 80 52 e0 03 13 aa f9 f4 ff 97` = `mov x2,x23; mov w1,#1; mov x0,x19; bl #0x31833dc`；与 E8-1 同函数体；AF 链直接引用 **0** | `beb1a58c05fa78ccee8574d3766e3c0eb50735e9bf41b7529d99960fa7f0b451` | **VERIFIED**（字节存在）/ 稳定器语义 **UNTESTED**，禁止平移 |
| E8-3 | 外部 `COLOR_CHROME_VIDEO.md` 订正 `0x318a468`（CITED） | APP `0x318a420..0x318a4a0`（off `0x4c0420`，128 B） | `0x318a468 ff 1b 00 f9 22 0c 40 a9 e2 8f 03 a9` = `str xzr,[sp,#0x30]; ldp x2,x3,[x1]; stp x2,x3,[sp,#0x38]`；wrapper 序列 `mov w1,#0x1298; mov w0,#0x18; bl #0x318a24c`；AF 链直接引用 **0** | `e5604cf99b52cd881528be5e643c3888b5788c3e1c9463fa0905e47febddfa48` | **VERIFIED**（字节存在）/ 稳定器语义 **UNTESTED**，禁止平移 |
| E8-4 | 外部 `RE_RECORDING_MODES.md` 窗口表 `0x37806b0`（CITED） | APP `0x3780660..0x37806e0`（off `0xab6660`，128 B） | `0x37806b0 9c 18 d4 10 24 00 08 00 90 18 cc 10 00 00 08 00 9c 18 cc 10 24 00 84 00 78 18 50 10 30 00 8c 00`（重复 8 B 几何对组 `u16,u16,u16,u16` 样式）；浮点常数 0 命中 | `d157d1b736d1ad7252b5bd6fb81cec0290e9bdb76dd0dc816de4024f57f3a4a6` | **VERIFIED**（有界表字节存在；表名与 crop 余量 INFERENCE/UNTESTED） |
| E8-5 | 外部 `RE_RECORDING_MODES.md` 4K 输出缓冲 `0x3aee0f8`（CITED） | APP `0x3aee0c0..0x3aee140`（off `0xe240c0`，128 B） | `0x3aee0f8 00 0f 00 00 70 08 00 00` = `u32(3840, 2160)`；`0x3aee11c` 再现 `00 0f 00 00`，`0x3aee120 70 08 00 00 40 00 00 00 40 00 00 00`；前 6 个 u64 为 `0x3a48xxxx` APP VA 指针样式 | `61568959455b5523c03d78f7ba87e32ee47c8454b4afcd13585a999e0a89ebad` | **VERIFIED**（3840×2160 字节对与指针样式存在；「4K 输出缓冲」业务名 INFERENCE） |
| E8-6 | 外部 `RE_RECORDING_MODES.md` 缩放器容量表 `0x1f3f0b0`（CITED） | OS `0x1f3f080..0x1f3f100`（off `0xb1e080`，128 B） | `0x1f3f0b0 00 0d 00 0a 00 00 00 00 00 0e 00 0a 00 00 00 00` = `u16(3328),u16(10),u32(0)` 与 `u16(3584),u16(10),u32(0)`；该 VA 小于 APP 基址 `0x2cca000`，实际属 OS stream_00，非 APP | `4bc572f5a3e0c900b7f14a695a18bcd5c36099d6560c663f67dd4daed552bdc4` | **CONFLICT**（与「APP stream_01 缩放器容量表」的流归属冲突；同 `docs/279` §2.1 映射订正，禁止平移） |
| E8-7 | 本地 7.30 DIS 模式串 | OS `0x1970f00..0x1970f80`（off `0x54ef00`，128 B） | `0x1970f20 4d 4f 44 45 5f 41 44 56 5f 44 49 53 5f 4f 46 46` = `MODE_ADV_DIS_OFF`；`0x1970f38 4d 4f 44 45 5f 41 44 56 5f 44 49 53 5f 4f 4e` = `MODE_ADV_DIS_ON` | `5e7a8023df2be70383bee6cab1cadfb267e20b15c2caee5d8b80c9a5adf21694` | **VERIFIED**（DIS on/off 模式标识存在；注入器与余量 UNTESTED） |
| E8-8 | 本地 7.30 机械 EIS 模糊校正串 | OS `0x1970480..0x1970520`（off `0x54e480`，160 B） | `0x19704f8 4d 4f 44 45 5f 42 4c 55 52 52 49 4e 47 5f 4d 45 43 48 41 5f 45 49 53` = `MODE_BLURRING_MECHA_EIS`；同簇 `MODE_BLURRING_CORRECT_OCCASION/MOVIE/STANDBY` | `17fd7e641fc4ba09a2b1f70290614c237033c4ca640a9480174f74d13cea2946` | **VERIFIED**（EIS 相关模式标识存在；与 pro-shake 无已证链路） |
| E8-9 | 本地 7.30 RESZ / EIS 流程标签簇 A | APP `0x3518e80..0x3518f00`（off `0x84ec80`，128 B） | `0x3518ec0 50 52 4f 43 5f 52 45 43 43 5f 52 45 53 5a 5f 50 41 52 41 4d` = `PROC_RECC_RESZ_PARAM`；`0x3518ee8 50 52 4f 43 5f 45 58 50 41 4e 44 5f 45 49 53 5f 50 41 52 41 4d` = `PROC_EXPAND_EIS_PARAM` | `26e72228625044f60fa8621841f77128983d808f5c9252e3136f039e7a2d4c9f` | **VERIFIED**（流程名字符串存在；非代码 VA 或逐帧偏移器） |
| E8-10 | 本地 7.30 CREATE_VDC 流程标签簇 B | APP `0x3518f80..0x3519000`（off `0x84ed80`，128 B） | `0x3518fe0 50 52 4f 43 5f 43 52 45 41 54 45 5f 56 44 43 5f 49 4e 5f 52 41 57` = `PROC_CREATE_VDC_IN_RAW`；同窗 `PROC_YC_RESIZE` / `PROC_RAW_META_PARAM` | `28158a83f690e6797c37e43564cd039e02c3a438a9997ae5f96fe3c6d4e1d493` | **VERIFIED**（流程名字符串存在；非注入点） |
| E8-11 | 本地 7.30 CREATE_VDC 表标签簇 C | APP `0x3519480..0x3519500`（off `0x84f480`，128 B） | `0x35194c8 4c 49 53 54 5f 43 52 45 41 54 45 5f 56 44 43 5f 49 4e 5f 52 41 57` = `LIST_CREATE_VDC_IN_RAW`；同窗 `LIST_RAW_META_PARAM` / `MCVIR_S` / `MCVIR_E` | `a6a1a6ab9c280ff520b7946d72b085ebca2c1b018703b9ebc4f91c92553bf60c` | **VERIFIED**（表/标记名字符串存在；表索引键值 UNTESTED） |
| E8-12 | 易混线索排除（INTERVAL / DOTLCD 稳定） | APP `0x34c5a80..0x34c5b00`（off `0x77ba80`，128 B） | `0x34c5a81 55 49 5f 4d 45 4e 55 43 4f 4d 5f 49 54 45 4d 5f 49 4e 54 45 52 56 41 4c 5f 53 54 41 42` = `UI_MENUCOM_ITEM_INTERVAL_STABILIZATION`；另 `UI_SETP_INTERVAL_STABILIZATION` @`0x35036a9`、`UI_SETP_DOTLCD_POWOFF_STABILIZATION` @`0x350cc76`、OS `BKUP_DOTLCD_POWOFF_STABILIZATION_*` @`0x19a734b` | `41cdb179ba5d9d659fe2bf182f676ecfec81c490d5b8a62de2f9be1665551d8e` | **CONFLICT**（若当作影像稳定器线索则语义冲突；为定时拍摄/休眠稳定，已排除） |

**分布汇总（17 条锚点）**：`VERIFIED` **14**（全部仅为字节/字符串/映射存在性）、`CONFLICT` **2**（E8-6、E8-12）、`UNTESTED` **1**（E7-1）。**0 条 VERIFIED 固件注入点**；14 条 VERIFIED 的业务命名、速度曲线归属、DIS/EIS crop 注入可行性一律 `INFERENCE` / `UNTESTED`。

## 4. 与既有 AF 证据链的本地共存性核对（不重扫 `0x4940588` 写者）

仅做本地字节/立即数共现核对，沿用 `docs/257` / `259` / `273` / `275` 已 VERIFIED 链：`0x4940588` 门控 `cmp w1,#2` / `cmp w0,#4`、`0x344835c`、`0x3327828`、`0x3447c48 af_task_main`、事件 `0x17d1` / `0x17dd`。

| 有界窗口（APP，均 ≤0x400 B） | 字节 / 反汇编要点 | 切片 SHA256 | 与外部锚点共享？ |
|---|---|---|---|
| `0x3448320..0x34483f8`（216 B，`0x17dd` handler） | `0x344835c 3f080071 cmp w1,#2`、`0x3448360 e0000054 b.eq #0x344837c`、`0x3448358 21a069b9 ldr w1,[x1,#0x29a0]`；无 FP/S-curve 指令，无 `0x3185xxxx`/`0x37806b0` 引用 | `c31eeac4c19a83ccf344c21ca76de739dd1fc17cbb19b5a452c86625a0adddfe` | 否（0 直接引用） |
| `0x3447c48..0x3447d20`（216 B，`af_task_main`） | `0x3447c60 73b60090 adrp x19,#0x4b13000` + `add #0x620`；`0x3447cd0 mov w1,#0x17d1`；`0x3447d10 14608052 5480a072`（w20=`0x4020300`）；无外部锚点引用 | `760229d07b35c66ba4b1e9f638e6b9203a87238dce7aec93fda719c92d0920a9` | 否（0 直接引用） |
| `0x3327818..0x3327848`（48 B，caller2 读 `0x4940588`） | `0x3327824 60524091 add x0,x19,#0x14,lsl#12`；`0x3327828 00c86db9 ldr w0,[x0,#0x2dc8]`；`0x332782c 1f100071 cmp w0,#4` | `3d6ee61aa160421fd2204393b1e5a6d624bba03902914c77db3b3f2e53cd37f2` | 否（0 直接引用） |
| `0x3448350..0x344837c`（44 B，Fix1 gate） | `60365af9 / 01504091 / 21a069b9 / 3f080071 / e0000054` | `283b24402197c6ea27c4070b200329c5705d92135cfdb8f635511d9a9ab5d7aa` | 否 |
| `0x3447aa8..0x3447af4`（76 B，ctx P 指针形成） | `0x3447ab0 ldr x0,[x20,#0x3468]` + `0x3447ab4/#0x3447ab8` ⇒ `P+0x169a0`；事件 `0x17e6` 包装 | `437c9c5263b77e59ca4d22e8520ed39e4787c86119d8ba16002e2ff86d44a286` | 否 |
| `0x4940580..0x4940590`（16 B，目标全局字） | **OUT OF APP FILE**：`0x4940588 - 0x2cca000 = 0x1c76588 > 0xe28000(initializedSize)`，零初始化/未落盘区，无可读初始化字节（与 `docs/259` §4 一致）；未重扫写者 | — | 无可共享落盘表 |

**共存性结论（VERIFIED 有界负结果）**：外部 ⑦/⑧ 候选代码窗 `0x3185f00..0x3185f80`、`0x3185fc0..0x3186040`、`0x318a420..0x318a4a0` 对 9 个 AF 链目标（`0x3447c48`/`0x3448324`/`0x344835c`/`0x33275b8`/`0x3327828`/`0x4940588`/`0x4b13620`/`0x3447aa8`/`0x34498b0`）的线性解码直接引用均为 **0**；反向 3 个 AF 窗口对 6 个外部候选目标的直接引用亦为 **0**。因此**未发现与外部锚点共享的函数或表**；两者仅同属 APP stream_01 镜像这一容器事实。注意「0 命中 ≠ 不存在」，跨函数/间接调用与运行期指针别名仍 `UNTESTED`，且不得据此臆造 AF 业务归属。

## 5. 结论：是否具备可开展的静态入口

1. **具备的有界静态入口（仅作线索验证，非注入）**：⑦ 官方 AF 速度枚举 `MODE_AF_EX_AFSPEED_*`、AF-C 加减速菜单 `MSG_*_ACCELDECEL`、性能 AF 提速 `UI_PERFORMANCE_AF_SPEED_UP`；⑧ DIS 模式 `MODE_ADV_DIS_ON/OFF`、`MODE_BLURRING_MECHA_EIS` 与 RESZ/EIS/CREATE_VDC 流程标签 `PROC_EXPAND_EIS_PARAM` / `PROC_RECC_RESZ_PARAM` / `PROC_CREATE_VDC_IN_RAW` / `LIST_CREATE_VDC_IN_RAW`。这些入口支持「7.30 存在官方 AF 速度/加减速设置与 DIS/EIS/RESZ 命名流程」的**只读陈述**，不支持任何补丁或功能承诺。
2. **不具备可开展的固件注入静态入口**：⑦ 外部 S-curve 模型明言「NO toca firmware / parche pendiente de RE」，无任何固件 VA/表，本地 AF 代码页 float 预筛 0 命中；⑧ 外部自承「sin RE aún」「Anclar a 7.31」，本地 `0x3185f4c` / `0x3185fec` / `0x318a468` 仅为 CITED 可读指令字节，未证逐帧 crop 偏移注入器；外部地址全部禁止平移。与 AF 链无共享函数/表，AF 语义、`0x4940588` 写者与 2/3/5/4 业务归属继续 `INFERENCE` / `UNTESTED`，AF 补丁冻结不变。
3. **唯一下一步**：按 `docs/274` §4 P6 仅做**纯 host 数值原型**——S-curve 参数灵敏度（`v_max`/`d_brake`/`p`/`a_max`）与虚拟稳定器小尺寸 crop 边界/余量数值对照（零固件接触、不输出补丁地址、不做真机动作）；固件侧静态入口本轮不开启。

## 6. 脚本与产物（全部只读、无 BOM/LF）

目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r22_focus_speed/`：

- `r22_a1_anchors.py` / `r22_a1_anchors.out.txt`：12 个 ≤0x400 B 锚点窗口的字节、Capstone 反汇编与切片 SHA256。
- `r22_a2_strings.py` / `r22_a2_strings.out.txt`：APP/OS 有界字符串池检索（60/窗上限）与 AF 代码页/外部候选页 float 常数预筛。
- `r22_a3_focus_clusters.py` / `r22_a3_focus_clusters.out.txt`：9 个 ≤0x400 B 关键字符串簇精确提取、双向 AF 链共存直接引用检查。
- `r22_a4_rawbytes.py` / `r22_a4_rawbytes.out.txt`：各代表命中点的原始十六进制字节与 0x40 B 切片 SHA256。

未追加 `116`，未提交或推送 GitHub，未改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md`。
