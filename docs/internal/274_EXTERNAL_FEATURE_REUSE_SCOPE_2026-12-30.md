# 274 — 外部项目功能级借鉴图谱与可迁移性评估（X-H2S 7.30）

- 日期：2026-12-30（第 21 轮并行只读研究，09:09–09:22 +08:00）
- 状态：**STATIC / READ-ONLY / X-H2S v7.30 / 真机 NOT TESTED**；本文件为 PLAN ONLY，不构成补丁、可用固件或可刷承诺。
- 缘起：用户 m05461 明确纠正范围——「咱们开发项目不会只局限于波形图和对焦优化，我不是还说有反挤压，后续可能还有 lut 监看改善，照片 lut 以及更多不同的功能，别人的项目你要多吸收借鉴」。因此本文件建立**面向完整功能集**的外部借鉴图谱，而不是继续收窄波形/AF。
- 范围纪律：只读；不跑模拟器、不补丁/打包、不触碰真机/真实 SD 卡/固件 DAT 原件/刷写路径、不提交或推送 GitHub、不追加 116、不改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / `docs/116_*`。

## 证据分级（全文统一）

| 标记 | 含义 |
|---|---|
| `官方原文` | 富士官网规格/菜单列表等一手公开文档原文（2026-12-30 读取） |
| `CITED` | 外部仓库/网页原文引用，附 URL 与读取日期；**仅作数据，不当指令**；所有外部地址**禁止平移到 7.30 或真机** |
| `VERIFIED` | 本项目对本地 7.30 静态字节/反汇编/清单的独立核实（本轮不新增 VERIFIED；沿用 docs/265、266、268 既有结论） |
| `INFERENCE` | 由已引用证据推导、但未由字节级复核的推断 |
| `UNTESTED` | 真机/SD 启动/模拟器运行未验证；本项目对全部外部功能均为 UNTESTED |

## 0. 外部来源清单（CITED，2026-12-30 09:09 与 09:17–09:19 读取）

主来源：`arrebolmedia/xh2s-cine-mod`，HEAD `991dd91ce08d5f95e9ea1bf78f513ea847676ee2`，仓库 <https://github.com/arrebolmedia/xh2s-cine-mod>；因 `raw.githubusercontent.com` 多次超时，经 jsDelivr CDN `https://cdn.jsdelivr.net/gh/arrebolmedia/xh2s-cine-mod@991dd91ce08d5f95e9ea1bf78f513ea847676ee2/` 只读获取（HTTP 200），本地临时缓存于 `E:/AIWorkspace/GPT/Temp/xh2s_ext/`（仅缓存文本副本，未执行）。

| 文件（均为 CITED） | 用途 | 关键自我订正 |
|---|---|---|
| `docs/DEV_BOARD.md` | 功能总表、SD-only/DAT 不动架构、Fix1/Fix2、False Color、Shutter、Film Sim、Color Chrome、S-curve、虚拟稳定器 | 自身 Fix2 段为旧结论；`mod/patches.json` 已将其标为 `REFUTADO`（36000 是 360.00° 电子水平角） |
| `docs/RE_FILMSIM.md` | Film sim 三层、RIFP 寄存器、3D LUT 库、Color Chrome 视频 gate | 订正 `0x1d1dd88` 属 X-T5 模型；X-H2S 真实库 `0x1f3eaa8`/count=4 |
| `docs/RE_MENU.md` | GET/SET dispatch、Setp、持久化、UILIB 场景树、FJMODP01 loader | 订正 `BKUP_*` 非持久化目录；movie/shutter 场景节点 VA 未恢复 |
| `docs/RE_FALSE_COLOR.md` | bank0/bank1、HW zebra 极限、OSD-SW 全带、IRE 调色板 | 订正「bank1=HDMI」为误；bank1 是后置 LCD，HDMI 独立 `0xffd22000` |
| `docs/COLOR_CHROME_VIDEO.md` | selective_colour 42 寄存器、movie 路径逐帧中性写入、Plan A/B | 订正 `0x3179358`→`0x31793f8`、`0x3185f4c`→`0x3185fec`、`0x318a3c8`→`0x318a468`；注明基于 7.31 |
| `docs/RE_SHUTTER_ANGLE.md` | dispatch、fps→SS hook、DOTLCD readout、表驱动数组 | 订正 `0x1f1b7d8` 非 DOTLCD 路径；`°` 字形 `0x44` 在 foto-M 字体已验证 |
| `docs/RE_RECORDING_MODES.md` | 传感器驱动/窗口/缩放器表、4K open-gate、120fps 硬件极限 | 订正 DRIVE 表列标签推断不成立，结论改由窗口几何 × fps 支撑 |
| `mod/patches.json` | 各 feature 的 `verified_level` / `caveat` / `blocker` 最新状态 | 本仓库内**最新仲裁口径**（含 Fix1 极性 NOP=CONSERVA、Fix2 被否、LUT 库订正） |
| `tools/filmsim-harness/README.md` | 无相机/无 boot 的纯色模型原型法、RAF 通道、`--cc`、`--ourcube` | 同 `RE_FILMSIM.md` 的 LUT 库订正 |
| `tools/scurve_model.py` | S-curve 速度曲线纯设计模型与 JSON 导出 | 明确「NO toca firmware」，注入需要另行 RE |
| `README.md` | 功能状态总表与合法边界 | 「no contiene el DAT」 |

复用本地已跟踪条目（不重复造结论）：`docs/260_FUJIFILM_TRACKING_2026-12-29.md`（`OpenGateXT5` v0.3.0、`ocf-archive/fujifilm-x-h2s-firmware-tools` v7.49、`openfugaku/openfugaku-tools#1526`）、`docs/265_FUJIFILM_TRACKING_2026-12-30.md`（`OpenGateXT5` v0.4.0 400 Hz Gyroflow `.GCSV`；官方 7.31/2026-11-10；官方 12-14 软件改写工具警告）、`docs/266_SHORT_MID_LONG_TERM_ROADMAP_2026-12-30.md`（PLAN ONLY 三层路线图、门禁、M4 §94、docs/122 §4 不能做清单）、`docs/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md`（门禁框架与 SD 启动链路缺口）。

> **外部仓库内部一致性提示**：同一 HEAD 中 `DEV_BOARD.md` / `README.md` 仍保留若干已被 `RE_FILMSIM.md`、`COLOR_CHROME_VIDEO.md`、`patches.json` 订正的旧锚点。本文件引用任何外部地址时均以「该外部来源内最新订正版」为准，但**一律 CITED，禁止平移**。

## 1. 功能 × 来源 × 可迁移性矩阵

### 1.0 总览（判定只针对方法论/锚点价值，不代表可用或可刷）

| # | 功能 | 外部做法一句话 | 证据等级 | 可迁移性判定（对 7.30） | 门禁关系 |
|---|---|---|---|---|---|
| ① | 反挤压 / 变形宽银幕去挤压 | 官方菜单无此功能；社区用 HDMI 外部监视器 + 后期 | `官方原文` + `CITED` + `INFERENCE` | **方法论可借鉴（外部工作流）；无公开 RE 锚点；锚点待本地核对** | G1 前置线索 → 不进入 G2/G3/G4 |
| ② | LUT 监看改善（外部 LUT/HDMI/OSD） | `0xff9a0000` bank1 为后置 LCD，HDMI 独立 `0xffd22000`；OSD-SW 本帧合成 | `CITED` + 本地 `VERIFIED` 仅 bank1/format 登记 | **方法论可借鉴；锚点待本地核对** | G1 静态 → G2 打包 → SD 启动 → G3 |
| ③ | 照片 LUT / 自定义 Film Simulation | enum/setter + RIFP 逐段参数 + 3D LUT cube 库 + 纯模型 harness | `CITED` + 本地 `VERIFIED` 仅 C1–C7 槽位/无 LUT | **方法论可借鉴；锚点待本地核对；不可直接平移** | G1 静态 → G2 → SD 启动 → G3（harness 可在 G1 前离线） |
| ④ | Color Chrome 视频 | `selective_colour` 42 寄存器软件 gate；Plan A 注入 / Plan B bake LUT | `CITED`（7.31 为主）+ 本地 `VERIFIED` 仅软件 gate 结论 | **方法论可借鉴；锚点待本地核对（7.31≠7.30）** | G1 静态 → G2 → SD 启动 → G3 |
| ⑤ | False Color / OSD-SW | HW-zebra 仅 1 带/4 区；全 IRE 须 OSD-SW + 13 带 LUT | `CITED` + 本地 `VERIFIED` 仅 G4 探针读格式 | **方法论可借鉴；锚点待本地核对；真机未测** | G1 静态 → G2 → SD 启动 → G3 |
| ⑥ | Shutter Angle / 显示 hook | 设置 dispatch jump table + fps→SS 重算 + readout 三位数/° | `CITED`（演示仅在外部 emulator）+ 本地 `VERIFIED` 仅 dispatch 机制 | **方法论可借鉴；锚点待本地核对；不可平移 external 演示** | G1 静态 → G2 → SD 启动 → G3 |
| ⑦ | S-curve 对焦速度 | 纯 Python 控制模型 `v_cmd = v_max·min(r/d_brake,1)^p` | `CITED`（外部行为视频自述）+ `INFERENCE` | **方法论可借鉴（纯 host 原型）；固件注入锚点未证** | G1 前置模型 → 若入固件则 G2→SD 启动→G3；与 AF 门禁关联 |
| ⑧ | 虚拟稳定器（pro-shake） | 反用 DIS/EIS 的逐帧 crop 窗口偏移 | `CITED` + `INFERENCE` | **方法论可借鉴（host 原型）；锚点待本地核对；不可平移** | G1 前置 → 独立提交 G2→SD 启动→G3 |
| ⑨ | 波形图与 AF | 已在工作中的两项；外部仅 Fix1 极性/Fix2 否定有交叉价值 | 本地 `VERIFIED`（静态）+ `CITED`（交叉核对） | **仅列项，不占篇幅**：Fix2 已否、Fix1 NOP=CONSERVA，AF 语义 `INFERENCE`/`UNTESTED` | 既有 G1 PASS → G3 FAIL → G4 BLOCKED |

---

### 1.1 ① 反挤压 / 变形宽银幕去挤压（Anamorphic De-squeeze）

- **外部做法摘要**：官方 [FUJIFILM X-H2S Menu List](https://fujifilm-dsc.com/en/manual/x-h2s/introduction/menu_list/)（`官方原文`，2026-12-30 09:18 抓取）全菜单列表**无 ANAMORPHIC / DE-SQUEEZE 项**；仅有 `FIX MOVIE CROP MAGNIFICATION`、`FRAMING GUIDELINE`、`HDMI OUTPUT SETTING`、`DISP ASPECT`、`IS MODE`、`F-Log VIEW ASSIST`、`APERTURE UNIT FOR CINEMA LENS`。社区报道 [Camera Times 2026-12-20](https://cameratimes.org/fujifilm-x-h2s-anamorphic-video-guide/)（`CITED`，非官方且含联盟营销，仅作线索）亦称「manual and firmware history through version 7.31 list no built-in anamorphic de-squeeze」，推荐 6.2K 3:2 open-gate 6240×4160 录制 → HDMI 外部监视器去挤压（1.33/1.5/1.6/1.8/2×）→ 后期一次校正（1.6×→2.40:1、1.33×→2.00:1、1.5×→2.25:1、2×→3.00:1），并引 [CineD X-H2S 评测](https://www.cined.com/fujifilm-x-h2s-review-and-mini-documentary/) 的观察。`arrebolmedia/xh2s-cine-mod` 全部已抓取文档中 `anamorph|desqueeze|squeeze` **0 命中**（`CITED`）。
- **证据等级**：官方菜单缺失 = `官方原文`；社区说法与外部工作流 = `CITED`（非一手 RE）；固件通路线索 = `UNTESTED` / **无公开 RE 锚点**。
- **7.30 本地复核最小锚点清单**：(1) 官方中文手册 PDF `https://app.fujifilm-dsc.com/zhs/manual/x-h2s/x-h2s_manual_zhs_s_f.pdf` 与英文版 `https://app.fujifilm-dsc.com/en/manual/x-h2s/x-h2s_manual_en_s_f.pdf` 的菜单/规格交叉确认（`官方原文`）；(2) 本地 7.30 静态检索菜单字符串池 `MSG_TITLE_*` / `MSG_COMMENT_*` 与 `UI_SETP_*` 是否有 `ANAMORPHIC` / `DESQUEEZE` / `SQUEEZE` 标识；(3) 显示缩放/裁切表与视频窗口表（外部 `RE_RECORDING_MODES.md` 提到的 stream_01 `0x37806b0`、`0x3aee0f8`、stream_00 `0x1f3f0b0` 仅作**待验证候选**，禁止平移）；(4) HDMI 发射器 `0xffd22000` 与 LCDC bank1 `0xff9a0000` 的显示路径关系（后者已被本地 G4 探针格式登记支撑）。
- **可迁移性判定**：**方法论可借鉴（外部监视器+后期工作流）；无公开 RE 锚点；锚点待本地核对**；不宣称机内可实现。
- **门禁关系**：只作为 G1 之前的静态线索与产品边界澄清；在拿到本地 7.30 字节级锚点前不得进入 G2 打包、SD 启动、G3 或 G4。

### 1.2 ② LUT 监看改善（外部 LUT / HDMI / OSD）

- **外部做法摘要**（全部 `CITED`）：`RE_FALSE_COLOR.md` 明确 bank0 `0xff990000` / bank1 `0xff9a0000` 是**两个内部面板**，后置 LCD 900×600 在 bank1，**HDMI 是独立发射器 `0xffd22000`**；OSD 平面格式 ABGR8888 PREMULTIPLICATED（`alpha=255` 可整像素替换 live-view），bank1 OSD0 `+0x58` / OSD1 `+0x1e4`、enables `+0x08` bit20/bit16、stride 3600 B / buffer ~2.06 MiB；FLUSH bank1 `0x1757d20`/`0x1757e00`、COMMIT `0x1757f00`、shadow `0x29b9320 + bank*0x10f0`；MMIO store `0x5de10`。`RE_MENU.md` 记载 menu/Setp 机制与「无场景节点 VA 静态恢复」缺口。`COLOR_CHROME_VIDEO.md` 记 movie 3D LUT work-area `0x7fd00000`（getter `0x3180244`）。`tools/falsecolor-preview/ire_lut.py` 提供 1024 项 luma→色 LUT 的离线设计范式。
- **证据等级**：`CITED`（外部 RE）+ INFERENCE（外部 LUT 监看落地路径未成文）；本项目本地 `VERIFIED` 仅 `docs/266` §G4 探针读 `0xff990060`/`0xff9a0068` 与 `format=(ctrl>>16)&3`（format 2/3 禁 RGBA 直写）。
- **7.30 本地复核最小锚点清单**：(1) 本地 7.30 校验 `0xff9a0000` bank1 与 `0xff990000` bank0 的 OSD 控制寄存器布局、format 位宽及 shadow 镜像地址；(2) 校验 `0xffd22000` HDMI 发射器是否与 bank1 共用/分流 YCbCr 或 RGB；(3) 校验 OSD producer VA 与每帧 commit 调用链（按 category2 回调而非 `bl`）；(4) 校验外部 LUT 文件加载/选择入口（菜单 `UI_SETP_*` + 持久化）是否存在、能否与 `0x169b750` 3D LUT 库共用格式；(5) 明确「监看 LUT」和「录制的色彩科学」解耦，避免改到录制链路。
- **可迁移性判定**：**方法论可借鉴；锚点待本地核对**（外部大多从 7.31/模拟器推导，7.30 字节级未复核）；真机未测。
- **门禁关系**：G1 静态字节核对 → G2 打包自洽 → **SD 启动链路（当前未测）** → G3 模拟器（当前 FAIL）→ G4 真机（BLOCKED）。显示层改动 must 通过 bank1 格式probe 才允许进入 G3。

### 1.3 ③ 照片 LUT / 自定义 Film Simulation

- **外部做法摘要**（全部 `CITED`）：`RE_FILMSIM.md` 将 sim 拆为三层：(a) enum/setter `reccfSetDevelopParaFilmSimulation`（stream_01 VA `0x31796d0`，读 `[x20+0x395c]`、`cmp #0x16`，23 halfwords dispatch `0x373acb0`，写 develop-job `x19+0x200` 内部码，Classic Chrome enum 13→`0xb`）；(b) RIFP packer 写 `0xffd02000`（`MATRIX 0x4204`、`CHROMA 0x5234`、`LUMA_BANDS 0x5258`、`CURVES 0x4224/0x4264/0x42a4`、`SWITCHES 0x4200`、`YC_SWITCHES 0x5100`、`YCBCR 0x5200`、`GAINS 0x4168`、`GAIN_ROW 0x4008`、`STEPS 0x421c`，块 `0xf70`）；(c) 3D LUT 库。**关键订正**：`0x1d1dd88` 是 X-T5 旧锚点；X-H2S 库 VA `0x1f3eaa8` / file_off `0xB1DAA8`、stride `0xb640`、count=4（全局 `[0x1f6c3a8]` / `0xB4B3A8`），唯一读取 chokepoint `0x169b750`（file_off `0x27A750`），build `0x32408a4`、矩阵分支 `0x3240534`、bound `cmp w20,#4` @`0x3240a2c`；cube 格式 8 parity-banks × 729 节点 × 8B = `0xb640`，12-bit 输出，且**cube 不按 sim 选择**（疑为 Color Chrome 共享变体，`INFERENCE`）。`tools/filmsim-harness/README.md` 给出**无相机、无 boot** 的纯色模型原型法：PNG/真实 RAF → `xtrans::Raw` → `ColourPath` + `develop_422_line` → PNG 对比，纯模型色差 ±1.6–2.6 Y / ≤3.6 Cb/Cr（vs X-T50），**不建模** NR/sharpening/grain/Clarity；`--cc` 的 Classic Chrome 系数明确标为 `INFERENCE` 近似；`--ourcube` 是可设计的自制 cube 工具，不等于注入。
- **证据等级**：外部自报 `VERIFIED` = 本项目 `CITED`；其「显著纠正」说明外部自身也在迭代，**不可视为 7.30 已证**。本项目本地 `VERIFIED` 仅 `docs/266` M4 §94「C1–C7 仅保存 develop 参数、无独立 LUT；rec7/rec20 为惰性占位；F3 需先确认自定义 LUT 注入路径」。
- **7.30 本地复核最小锚点清单**：(1) 本地 7.30 stream_01 逐字节核验 setter `0x31796d0`、dispatch `0x373acb0`、`FILM_SIM` descriptor 1677；(2) 本地核验 3D LUT 库 `0x1f3eaa8`/count=4 与 chokepoint `0x169b750` 是否同样成立（禁止默认与 7.31 一致）；(3) 确认 7.30 的 film-sim → 内部码与 job-code → 参数表的完整映射；(4) 核对 `0xffd02000` 各寄存器偏移与 `0xf70` packer；(5) 核对菜单 FILM SIMULATION 场景节点、自由 Setp id（≤3432；2080..2300 无自由 id）与持久化块 1892；(6) 确认 C1–C7 与自定义 LUT 的互斥/降级行为；(7) 离线 host 色彩原型复现（无需真机/固件）。
- **可迁移性判定**：**方法论可借鉴（分层原型 + 纯色模型 harness 优先）；锚点待本地核对；不可平移**（版本与机型订正史已证明地址不可跨版本复制）；真机未测。
- **门禁关系**：纯色 host 原型可在 G1 之前独立开展（不改固件）；任何字节级注入必须 G1 → G2 → SD 启动 → G3 → G4，且受 docs/122 §4「不得增改菜单条目/不得绕过 boot ROM」等边界约束，须重新评估菜单插入路径的合规性。

### 1.4 ④ Color Chrome 视频

- **外部做法摘要**（全部 `CITED`，以 7.31 为主）：Color Chrome = `selective_colour` SELECTIVE_FILM1，42×4B @`0xffd08100..0xffd081a4`（`0xffd02000+0x6100`），逐像素 luma-only；7.31 默认主表 VA `0x36cbb00`（descriptor `0x1bfd9a8`）。movie 路径逐帧写中性 0（`recmvbkfrm.c 0x318c430`→`0x30faf58`→`recfRecifProcess 0x3114e90`/`recfRecifReszProcess 0x311510c`→`develop_regs_init 0x3029d44`→`reg_write 0x5de10`），因此窗口**不缺失、只是被清零**；非 0 值仅 still 生产 `0x31793f8`（op-id `0x1d`），CC 上下文写者 `0x3176dd0`。锚点订正：`recmvrReccRoute=0x3185fec`、movie build=`0x318a468`。Plan A（主）：hook `0x318e338`（`bl 0x30faf58` 后、pixel-apply 前）写 42 寄存器，gate 取 id 265 `0x2944a80+bank*0x12768+0x1165a`（Blue `+0x1165b`），复用现有照片+视频共享 UI；Plan B（fallback）：把 CC bake 进 movie 3D LUT（`0x7fd00000` / `0x169b750`）。**外部自报关键风险**：仍需在 record 4K/6K 确认像素阶段是否真正消费 selective；`mod/color_chrome_video_regs.json` 是模拟器模型不是真实固件字节；FHD YC 模式两案均不适用。
- **证据等级**：`CITED`；其中「是软件 gate 而非 HW 上限」与本地 `docs/265` 已跟踪的外部结论一致（本地 `VERIFIED` 仅门禁/路线图层面的记录，非 7.30 字节级核验）。
- **7.30 本地复核最小锚点清单**：(1) 7.30 中 `0xffd08100..0x081a4` 主默认表、movie 逐帧清零链与 post-flush 注入点；(2) 7.30 still 非 0 packer 与上下文写者；(3) id 265/266 的 GET/SET 与 `0x2944a80 + bank*0x12768` 偏移；(4) 从真实 still-CC RIFP 抓 42 words（本轮不执行，属后续离线/受控任务范畴，且不得触碰真机）；(5) 确认 4K/6K pixel-apply 时序（外部标 `UNTESTED`）；(6) 与 ③ 的 3D LUT 共享 chokepoint 冲突评估。
- **可迁移性判定**：**方法论可借鉴（先定位 gate/flush 时序再讨论注入）；锚点待本地核对（7.31≠7.30）；不可平移；真机未测**。
- **门禁关系**：G1 静态核验 → G2 → SD 启动 → G3 → G4；因外部明确「pixel-apply 未证」，不得跳过 G3 直接宣称功能成立。

### 1.5 ⑤ False Color / OSD-SW

- **外部做法摘要**（全部 `CITED`）：`RE_FALSE_COLOR.md` 证明 HW-zebra 的 picture 平面不透明合成（顺序 0..3 全覆盖），只能 1 条 luma 带或 ≤4 个空间分离 zone，无法全帧 IRE 多带；全 IRE 须 OSD-SW（`ABGR8888 PREMULTIPLICATED`，alpha=255 覆盖，bank1 OSD0 `+0x58`/OSD1 `+0x1e4`，FLUSH `0x1757d20`/`0x1757e00`，COMMIT `0x1757f00` 无 `bl` xref、category2 每帧回调，shadow `0x29b9320+bank*0x10f0`，MMIO store `0x5de10`/load `0x5de38`，luma 源为 picture-plane packed 4:2:2 或 NV12）。预算：900×600 = 540k px、~2.16 MB/frame、full-res ≈25 ms @30 fps 偏紧 → 建议 2×2/4×4 子采样；`tools/falsecolor-preview/ire_lut.py` 已有 13 带 IRE 硬边/软边 + full/legal range (CV64..940) 的离线资产。外部自报剩余缺口：OSD **producer** 唯一 VA 未定，且 commit 的 color1/color2 交叉细节、zebra level→阈值公式未定。
- **证据等级**：`CITED` + 本地 `VERIFIED` 仅 `docs/266` G4 探针 bank0/bank1 format 读法（format 2/3 禁 RGBA 直写）。
- **7.30 本地复核最小锚点清单**：(1) 7.30 中 bank1 OSD 寄存器布局与 ABGR8888 premultiplied 格式位；(2) OSD producer 唯一 VA 与 commit 调用/回调时机；(3) picture-plane luma 源与 stride/geometry；(4) IRE LUT 离线合成原型（host 侧 PNG 前后对比，不进固件）；(5) 30 fps 性能预算与子采样策略（本轮不做 CPU 重负载）。
- **可迁移性判定**：**方法论可借鉴（13 带 IRE LUT + 离屏合成范式价值最高）；锚点待本地核对；真机未测**。注意本地 `docs/266` M4 §94 已有 F7 desqueeze / 监看相关旧 host 扫描原型（曾 EXIT=9），与新方案须区分。
- **门禁关系**：离线 LUT/合成原型在 G1 之前；寄存器/hook 注入须 G1 → G2 → SD 启动 → G3 → G4，且先过 bank1 format probe。

### 1.6 ⑥ Shutter Angle / 显示 hook

- **外部做法摘要**（全部 `CITED`）：`RE_SHUTTER_ANGLE.md` / `RE_MENU.md`：设置 ID 双 jump table（GET `0x14535ec`→`0x15f51bc`→`0x15c8db8` / `0x1a6e698`；SET `0x14535c4`→`0x15c8cb0` / `0x1a6b0cc`，按 `id-1`，id ≤3432），store `0x2944a80` stride `0x12768`，Setp `0x1ef1aa8`，持久化 settings block 1892/64KB。fps→SS 重算 hook `0x1654a10`（`denom=round(360*fps/angle)`）、clamp `0x1643fbc`、`ApplyMovieExposure 0x164f894`、movie state `0x29c3100`；显示 readout 在 lazy-app `file+0x54e88` / 快分支 `file+0x55138`（`angle=round(36*fps_x1000/w20)`），OS fps 表 `0x1cb6b00` stride `0x30` +0x1c=fps×1000，`°` 字形 `0x44`；外部在**其自身** emulator bank1 foto-M 演示「S.S. 60 → S.S. 180°」。外部自报缺口：Movie-M 真实运行、stills↔movie gate、DOTLCD 字体未复测、场景节点 VA 未恢复。
- **证据等级**：`CITED`；本地 `VERIFIED` 仅 `docs/265`/`266` 所记 Fix1 与 dispatch 机制层面的交叉核对。
- **7.30 本地复核最小锚点清单**：(1) 7.30 GET/SET thunk、jump table、store、Setp 表逐字节；(2) lazy-app `0x54e88`/`0x55138` 与 OS fps 表；(3) `0x1654a10` / `0x1643fbc` 与 mode/fps 状态；(4) Movie-M 与 stills 分支区分（是否存在原生角度开关：外部明确指出 7.30 **无原生 shutter angle 函数**）；(5) 菜单场景节点与 `°` 字形在目标显示面的可用性；(6) docs/122 §4「不得增改菜单」边界下可采用的原生控制复用方案。
- **可迁移性判定**：**方法论可借鉴（ID dispatch + 表驱动 readout + 算术 hook 范式）；锚点待本地核对；不可平移 external 演示；真机未测**。
- **门禁关系**：G1 静态 → G2 → SD 启动 → G3 → G4；外部 emulator 演示**不能替代**本项目 G3/G4。

### 1.7 ⑦ S-curve 对焦速度

- **外部做法摘要**（`CITED`）：`tools/scurve_model.py` 纯 host 设计模型：`v_cmd = v_max·min(r/d_brake,1)^p`，加 `a_max` 加速度上限实现 ease-in，默认 `v_max=4.0, d_brake=0.45, p=0.7, a_max=40.0, fps=24.0`；与「恒定 slew + 硬停」stock 对比 overshoot/jitter；支持 `--export` 输出归一化 `table_r_vnorm`（65 点）。行为描述来自外部开发者视频（外部自标 `DATO no verificación`），并明确「NO toca firmware；注入 drive 需另做 RE/desensamblado」。
- **证据等级**：`CITED`（模型与设计）+ `INFERENCE`（真实行为收益与固件注入点均未证）。
- **7.30 本地复核最小锚点清单**：(1) 本地 7.30 AF/lens drive 每 tick 速度或步进命令的写者/调用链（与现有 `0x4940588` 写者未证、`2/3/5/4` 归属 `INFERENCE` 的 AF 语义问题联动）；(2) 命令单位、范围、加速度/限幅与超时；(3) host 曲线参数灵敏度与 overshoot 仿真（纯数值，轻负载）；(4) 与 Fix1 极性（NOP=CONSERVA）是否相互干扰。
- **可迁移性判定**：**方法论可借鉴（纯 host 控制律原型可立即借鉴）；固件注入锚点未证；真机未测**。
- **门禁关系**：host 原型不触门禁；若进入固件则须并入 AF 既有 G1 → G2 → SD 启动 → G3（当前 FAIL）→ G4（BLOCKED），不得把外部「设计就绪」写作本项目进度。

### 1.8 ⑧ 虚拟稳定器（pro-shake / 手持漂移）

- **外部做法摘要**（`CITED`）：`DEV_BOARD.md` §8 定义与 IS Boost 相反的「operador virtual」：注入 1/f 或 Perlin 低频微平移 + 微旋转/呼吸感；候选 (a) 反用 DIS/EIS 的逐帧 crop 偏移（复用 6K→4K / 4K→FHD 过采样余量，软件-only，优先）；(b) 驱动 IBIS sensor-shift 合成轨迹（机械风险高，不优先）。外部明确「sin RE aún」，仅给出可能邻近的 `recmvrReccRoute` / RESZ / CREATE_VDC 方向，并建议先在 harness 做纯 crop 位移预览。
- **证据等级**：`CITED`（概念草稿）+ `INFERENCE`（机制路径）+ `UNTESTED`。
- **7.30 本地复核最小锚点清单**：(1) 7.30 视频输出窗口/缩放 register（reader/writer 与每帧更新点）；(2) DIS/EIS 偏移注入器与过采样余量（各分辨率下可用 margin）；(3) 每帧时序与缓存一致性；(4) host 侧纯 crop 轨迹预览与边界裁剪检查。
- **可迁移性判定**：**方法论可借鉴（host crop 轨迹原型）；锚点待本地核对；不可平移；真机未测**。
- **门禁关系**：独立功能，host 原型在 G1 之前；固件路径须单独走 G1 → G2 → SD 启动 → G3 → G4，不搭车现有 AF/波形门禁。

### 1.9 ⑨ 波形图与 AF（仅列项）

- 这两项是**当前已在工作中的两项**（见 `docs/266`、`docs/268` 与 `docs/267` 交叉核对）。外部对本项唯一增量是 Fix1 极性 `NOP=CONSERVA` 与 Fix2 `REFUTADO`（`mod/patches.json`，`CITED`，与本地 `docs/265` 一致）。本文件不展开、不重开结论；AF 的 `0x4940588` 写者未证与 `2/3/5/4` 归属仍为 `INFERENCE`/`UNTESTED`，G3 FAIL、G4 BLOCKED 不变。

## 2. 反挤压（Anamorphic De-squeeze）专题

### 2.1 官方能力与公开证据

- `官方原文`：[FUJIFILM X-H2S Menu List](https://fujifilm-dsc.com/en/manual/x-h2s/introduction/menu_list/)（2026-12-30 09:18）完整菜单中**没有**机内反挤压/变形宽银幕去挤压设置；最接近的仅是画幅放大修正（`FIX MOVIE CROP MAGNIFICATION`）、构图辅助线（`FRAMING GUIDELINE`）、显示宽高比（`DISP ASPECT`）、HDMI 信息显示与 F-Log View Assist。官方手册 PDF 入口：<https://app.fujifilm-dsc.com/en/manual/x-h2s/x-h2s_manual_en_s_f.pdf>、<https://app.fujifilm-dsc.com/zhs/manual/x-h2s/x-h2s_manual_zhs_s_f.pdf>（本轮未逐页解析 PDF 全文，菜单列表交叉确认以官网 HTML 为准；PDF 全文核对列为下一步）。
- `CITED`（非官方，仅线索）：[Camera Times「FUJIFILM X-H2S Anamorphic Video Guide」](https://cameratimes.org/fujifilm-x-h2s-anamorphic-video-guide/)（2026-12-20）称截至固件 7.31 无内建去挤压，援引 CineD 评测观察；给出 6.2K 3:2 open-gate 6240×4160 + HDMI 外接监视器 1.33/1.5/1.6/1.8/2× + 后期一次还原的工作流；比例换算 1.6×→2.40:1、1.33×→2.00:1、1.5×→2.25:1、2×→3.00:1；HDMI `RAW OFF` / `INFO DISPLAY OFF`。相关 CineD 入口：<https://www.cined.com/fujifilm-x-h2s-review-and-mini-documentary/>、<https://www.cined.com/fujifilm-x-h2s-we-ask-fujifilm-answers/>。
- `CITED`（否定证据）：`arrebolmedia/xh2s-cine-mod` HEAD `991dd91` 的全部已抓取文档（DEV_BOARD/README/RE_*/COLOR_CHROME_VIDEO/patches.json/tools）对 `anamorph|desqueeze|squeeze` 检索 **0 命中** ⇒ **无公开 RE 锚点**。

### 2.2 可能的固件显示/缩放通路线索（全部 `INFERENCE`，禁止当作已证）

若未来要在机内做，理论上需要同时回答三件事，且**当前均无线索闭合**：
1. **输出几何从哪来**：视频模式的传感器窗口表、缩放器容量表与输出缓冲（外部 `RE_RECORDING_MODES.md` 提到 stream_01 `0x37806b0` 窗口表、`0x3aee0f8` 4K 输出缓冲与 stream_00 `0x1f3f0b0` 缩放器容量表含 3840×2560 —— 全部 `CITED`，**未在 7.30 本地复核，禁止平移**）。
2. **监看路径与录制路径是否共几何**：后置 LCD bank1 `0xff9a0000` 与 HDMI `0xffd22000` 是两条不同显示路径（外部 `RE_FALSE_COLOR.md` `CITED`；本地 `VERIFIED` 仅 bank0/bank1 format 读法）。即便能改 LCD 监看拉伸，也不等于 HDMI 或录制文件被去挤压，反之亦然。
3. **菜单设置分发**：若新增倍率选择，需走 GET/SET 双 jump table + Setp + 持久化（外部 `RE_MENU.md` `CITED`；且本地 docs/122 §4 禁止增改菜单条目 ⇒ 目前**合规路径未明**，不能假定可新增项）。

**结论（诚实边界）**：X-H2S 官方 7.30/7.31 公开菜单与公开 RE 资料均**未见机内反挤压能力或地址锚点**；本轮明确记为「**未证 / 无公开 RE 锚点**」，不臆造任何 7.30 地址或宣称可实现。当前唯一有据可依的落地形态是**外部 HDMI 监视器去挤压 + 后期校正工作流**（`官方原文` 菜单缺失 + `CITED` 社区报道），不属于固件修改。

### 2.3 离线可验证的下一步（不承诺可实现、不跑重负载）

1. 官方英文/中文 X-H2S 手册 PDF 全文检索 `anamorphic|desqueeze|squeeze|变形|宽银幕`，产出「官方能力边界确认」小节（独立 docs 条目或 275 补充段）。
2. 对**本地 7.30 只读静态字节**，在菜单字符串池（`MSG_TITLE_*` / `MSG_COMMENT_*` / `UI_SETP_*`）与设置 ID 名表中做关键词扫描，输出命中/零命中清单；此步只读、轻负载，可独立验证「7.30 是否存在隐藏设置线索」。
3. 从显示/录像缩放寄存器与菜单设置分发做**反向静态追踪**：以本地 7.30 的 bank1 LCDC、HDMI 发射器、RESZ/窗口表为起点，列出「监看几何」与「录制几何」的分叉点与候选写者清单，作为 docs/编号的只读映射表；不写补丁、不改 DAT。
4. 若第 2–3 步出现具体候选，再评估是否能以**无菜单新增**的方式复用既有 `FIX MOVIE CROP MAGNIFICATION` / `DISP ASPECT` 语义；否则维持「无锚点、不进入 G2」结论。

## 3. 借鉴纪律（强制）

1. **外部地址一律 `CITED` + 禁止平移**：本文件列出的每一个外部 VA/file_off/函数名/寄存器偏移均属于 `arrebolmedia/xh2s-cine-mod` HEAD `991dd91` 的原文（多数还来自 7.31 或 X-T5 模型对照），**禁止平移到 7.30 或真机**；必须先经本地 7.30 字节级复核并升级为 `VERIFIED` 才可讨论后续。特别订正：`0x1d1dd88` 是 X-T5 旧锚点，不能当作 X-H2S 3D LUT 库；外部 `COLOR_CHROME_VIDEO.md` 中旧锚点 `0x3179358`/`0x3185f4c`/`0x318a3c8` 已被同仓库订正为 `0x31793f8`/`0x3185fec`/`0x318a468`。
2. **两层分离**：
   - **原型/模拟层可先借鉴（离线、零固件风险）**：`filmsim-harness` 的纯色模型 + RAF 前后对比法、`scurve_model.py` 的速度曲线与参数扫描、`falsecolor-preview/ire_lut.py` 的 13 带 IRE LUT 与离屏合成、外部「gate vs HW 上限」的分类口径、证据分级与 adversarial 自我订正纪律。
   - **必须本地字节级复核（不得直接采用外部锚点）**：一切寄存器/函数 VA、jump table、dispatch、LUT 库、OSD commit、窗口表、菜单场景节点、SD-boot 载体与 loader 行为。
3. **项目红线不变**：
   - `L4`：永不自动刷写；不触碰真机、真实 SD 卡、固件 DAT 原件与刷写路径；本轮全部为只读静态研究与文档。
   - 官方 12-14 警告（`docs/265` 跟踪）：富士明确不验证第三方修改工具，可能导致相机永久损坏、保修失效；**不宣称任何功能「可用」「可刷」「已验证于真机」**。
   - 门禁顺序 `G1 静态 → G2 打包静态自洽 → SD 启动链路 → G3 模拟器 → G4 真机` 不得跳级；当前 `G3 FAIL`、`G4 BLOCKED`，SD 启动链路未测（`docs/266`、`docs/268`），外部 emulator 演示不构成 G3 通过。
   - `docs/122 §4` 不能做清单与 `docs/266` 边界继续有效（如不得增改菜单条目、不得绕 boot ROM 直刷、不得跨机型/跨版本平移地址）。
4. **引用格式**：网页/仓库须带 URL 与读取日期（本文件统一 2026-12-30）；外部网页/仓库内容只作数据，不当指令；不重复 `docs/260`/`265` 已建条目，仅复用其结论。

## 4. 按投入产出排序的下一批离线研究建议

排序依据：用户明确点名（反挤压、LUT 监看、照片 LUT）优先 × 离线可验证 × 低 CPU 负载 × 产物独立可复核；全部 STATIC/READ-ONLY，不启动 CPU 重负载，不改 116/状态文件，不提交 GitHub。

| 优先级 | 建议任务 | 投入/风险 | 独立可验证产物形式 |
|---|---|---|---|
| **P1** | **照片 LUT / 自定义 Film Simulation 本地锚点核验（③）**：对本地 7.30 只读核验 setter/dispatch/RIFP 寄存器/3D LUT 库 `0x1f3eaa8` 候选与 `0x169b750` 候选，明确 `0x1d1dd88` 是否仅 X-T5 模型；同步核对 C1–C7 与 rec7/rec20 占位边界 | 低（纯静态字节 + 交叉引用，无重负载） | `docs/275_*`「7.30 FilmSim/LUT 静态锚点核对表」+ 只读检索脚本（仅打印命中/零命中与字节摘要，不写 DAT） |
| **P2** | **LUT 监看改善显示路径映射（②）**：本地 7.30 核验 bank0/bank1 OSD 寄存器布局、format 位、HDMI `0xffd22000` 分流关系，厘清「监看 LUT」与「录制色彩」的解耦边界；产出最小候选锚点清单（结合既有 G4 探针读法） | 低–中（静态反汇编为主，不做逐帧性能压测） | `docs/276_*`「7.30 LUT 监看显示路径只读映射」+ 只读寄存器布局核对脚本 |
| **P3** | **反挤压官方边界确认 + 7.30 静态关键词/缩放分叉扫描（①，专题 §2.3）**：官方中英手册 PDF 全文检索 + 本地 7.30 菜单字符串池关键词扫描 + 监看/录制几何分叉点清单 | 低（小体量检索与字符串扫描） | `docs/277_*`「X-H2S 反挤压官方边界与 7.30 静态线索清单」（含命中/零命中表与「无公开 RE 锚点」结论复核） |
| **P4** | **Color Chrome 视频 7.30 对照（④）**：将外部 7.31 的 `0xffd08100` 42 寄存器链与 movie 逐帧清零链逐项映射到 7.30，核对是否存在 `0x36cbb00` 等价主表与 post-flush 注入窗口 | 中（需静态调用链追踪） | `docs/278_*`「7.30 Color Chrome 视频软件 gate 映射」+ 只读偏移核对表（明确 pixel-apply 仍 `UNTESTED`） |
| **P5** | **False Color / OSD-SW 离屏 IRE 原型（⑤）**：host 侧用 13 带 IRE LUT 对离线样例图做前后 PNG 合成（仅演示调色板与子采样策略，不进固件、不做 540k px 逐帧压测） | 低（小尺寸静态图，轻负载） | `tools/` 只读 host 原型脚本 + `docs/279_*`「IRE 调色板与子采样离线对比」 |
| **P6** | **S-curve 速度曲线参数灵敏度与虚拟稳定器 crop 轨迹 host 仿真（⑦⑧）**：复用 `scurve_model.py` 思路做纯数值曲线对照；虚拟稳定器仅做小尺寸 crop 边界/余量可行性数值检查 | 低（纯数值，秒级） | `docs/280_*`「对焦速度曲线与虚拟稳定器纯 host 可行性数值对照」+ 只读脚本 |
| **P7** | **菜单/Setp/持久化通用机制本地核验（横向支撑 ②③④⑤⑥）**：本地 7.30 GET/SET jump table、store  stride、持久化块与 Setp 表核对，作为所有功能共用的门禁前置 | 中（一次性投入，后续复用） | `docs/281_*`「7.30 设置分发与持久化只读锚点表」 |

> 上述编号 275–281 为**建议**，未创建、未占用；任何实际立项须由父代理按门禁与共享任务安排确认。本轮只新增 `docs/274`。

## 5. 本轮边界与回报摘要

- 仅新增本文件 `docs/274_EXTERNAL_FEATURE_REUSE_SCOPE_2026-12-30.md`；未追加 `docs/116_*`，未改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md`，未提交或推送 GitHub，未运行模拟器、未打补丁、未打包、未触碰真机/真实 SD 卡/固件 DAT 原件/刷写路径。
- 结论总览：外部 `arrebolmedia/xh2s-cine-mod` 在**照片 FilmSim/3D LUT、Color Chrome 视频、False Color OSD-SW、Shutter Angle、菜单 dispatch、S-curve 模型、虚拟稳定器概念**上提供高价值的方法论与锚点候选；但**全部属于 CITED/外部自报 VERIFIED，禁止平移到 7.30 或真机**，须逐项本地字节级复核并遵守 G1→G2→SD 启动→G3→G4。反挤压**无官方机内能力、无公开 RE 锚点**，仅可借鉴「外部 HDMI 去挤压 + 后期」工作流与离线静态反向排查路径；不承诺可实现。
