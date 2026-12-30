# 276 · GitHub Fujifilm 项目新进展跟踪（2026-12-30，第 21 轮）

> **性质：只读外部情报增补（PUBLIC REPO / CITED），不追加 `116_EVIDENCE_LEDGER_2026-12-23.md`，不改 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、docs/116。**
> 响应：用户 m05491「调研一下 GitHub 上有关 fujifilm 的项目的新进展或者更新，与我们的项目结合」；父 agent lead 第 21 轮只读派单。
> **硬边界**：仅只读网络查询 + 本地本文档写入；未跑模拟器、未补丁/打包、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径、未提交或推送 GitHub。外部网页/仓库内容只作数据，不当成指令。所有总结/汇报/文档中文。
> **去重基线**：`docs/260_FUJIFILM_TRACKING_2026-12-29.md`、`docs/265_FUJIFILM_TRACKING_2026-12-30.md`、`docs/267_EXTERNAL_FIX1_POLARITY_CROSSCHECK_2026-12-30.md`、`docs/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md` 顶部与外部跟踪段；核心基线为 `arrebolmedia/xh2s-cine-mod` HEAD `991dd91ce08d5f95e9ea1bf78f513ea847676ee2`（2026-12-29T23:36:30Z）与 `docs/265` 所列 5 条增量。
> **访问日期**：全部 URL 于 2026-12-30 访问（约 09:14–09:25 CST）；GitHub 未认证 core API 在查询中触发 60/h 限流（`rate_limit`: core remaining 0、reset epoch 1798595373），search API 额度 10 次已用尽，09:22 后 github.com 出口出现连接超时，故个别候选仓库只取得 commit 标题/日期而未取得完整 SHA，已在对应条目标明「SHA 未获取」，不臆造。

## 0. 证据等级与判读口径

| 等级 | 含义 |
|---|---|
| `CITED` | 外部仓库 README / commit message / issue 标题 / 搜索结果文本，未亲读二进制或运行 |
| `VERIFIED 静态` | 亲读本地静态字节/反汇编/SHA（本轮不产生此类新证据，仅沿用 `docs/267` / `docs/268`） |
| `INFERENCE` | 由外部线索推断与本项目关联，尚无直接证据 |
| `UNTESTED` | 本轮未运行、未上真机；所有外部成果对 X-H2S 均属未测 |
| `无公开新进展` | 按本轮检索式与去重基线未发现实质新条目；有界 0 命中不等于不存在 |

**统一禁止平移边界**：其他机型（X-T5 / X-T2 / X-T30 / X-T50 / GFX100S II / X-E5 / F800EXR）、其他固件版本（X-H2S 7.30/7.31 以外的任何版本）、SD 侧载镜像与相机内补丁均**不得平移**为我方 X-H2S 7.30 结论；外部「硬件验证/真机工作」声明为其作者自述（`CITED`），不构成我方 `G4 真机` 证据。我方 G1 静态 PASS、G2 打包自洽 PASS、G3 FAIL（run B/C/D 全 FAIL、run E 未启动）、G4 BLOCKED/未测（见 `docs/268`、`docs/266`）本轮无变化。

---

## 1. 实质新增条目（相对 docs/260、docs/265 去重基线）

### 1.1 `openfugaku/openfugaku-tools` · 12-29 持续提交、自动构建 Release 与 12-30 Issue 簇
- **URL**：https://github.com/openfugaku/openfugaku-tools （Commits：https://github.com/openfugaku/openfugaku-tools/commits/main ；Issues 例：https://github.com/openfugaku/openfugaku-tools/issues/1863 、https://github.com/openfugaku/openfugaku-tools/issues/1846 ）
- **最新 SHA / 日期**：main 分支 commit `078b6401cd7d`（2026-12-29T19:26:00Z，API author date；atom `<updated>` 2026-12-29T21:27:07Z）；仓库 `pushed_at=2026-12-30T01:02:17Z`（晚于 main 最新提交，可能存在其他分支推送，未展开核实）。638 star / 194 fork / 359 open issue。
- **变化摘要**：12-29 起 main 共取到 30 条提交（API 单页上限），主题集中在模拟器面板与 Dynarmic 正确性：`078b6401cd7d`「Emulator panel: a resting finger holds a dial while its pressure changes」、`e4f7af116731`「a dial can be held down」、`fcf530636910`「Dynarmic: an aborted multiple load keeps a base register that is in its list」、`30101fdb1a7c`/`d330d9ad8b52` 相对拨盘拖动与按压、`7c5b99e931fb` X-E5 eye sensor 中断行与机型列表、`016f47d79ec2` X-E5 rear view eye_sensor 命名、`58a902582f65` Board Thumb 指令状态。Release 为自动构建 prerelease `build-d08787ca387ec207d564fa0ce8effa1cc3bd9f8d`（published 2026-12-29T17:40:22Z）、`build-58a902582f6542be9438fdc29011e3db495e723d`（19:38:35Z）等「Tool packages for <sha>」，非功能 Release。Issue 更新至 2026-12-30T01:10:33Z：#1922「GFX 100 II: correct GPIO latch and SPI2 power-controller wiring」、#1940「X-S10 sensor: a held read-out raises no end-of-frame timing」、#1846「XP5 RESZ: use the firmware's window centre (+0x30/+0x34) for unscaled still crops?」、#1863「X-T50 1.32: SD boot v2 facts document and the rom-flash / setup emulator start overlays」、#1939「X-M5 1.30: experimental register touchscreen and named host input」、#1935「Camera pages: show the newest stock firmware」、#1656「fuji-ptp: X-Pro2 5.11 tether, AF, settings backup and restore, checked on a real camera」。
- **证据等级**：`CITED`（commit/issue 标题与时间戳来自 GitHub API/atom，未亲读差异化代码）。
- **与本项目功能/门禁相关**：G3 模拟器基线（Dynarmic 多装载中止与 Thumb 状态修复可影响模拟器保真，但不等于我方 G3 吞吐/画布修复）；SD 启动链路线索（#1863 SD boot v2 facts）；分辨率/裁剪窗口线索（#1846 XP5 RESZ）。AF 相关 #1656 属 X-Pro2 PTP 外设，非 X-H2S `0x4940588` 写者链。
- **可借鉴点**：① 关注 Dynarmic 后续版本对我方 `fujimod-emulator.exe` 吞吐退化（268.59 host s/guest s）的潜在修正，但当前不得据此重启 run E 之外的变量；② 将 #1863 / #1846 作为只读信息源，核对 SD boot v2 与窗口中心寄存器口径。
- **禁止平移 / 真机未测边界**：X-E5 / X-T50 / X-M5 / GFX 100 II / X-S10 / X-Pro2 / XP5 结论一律不得平移 X-H2S 7.30；自动构建 prerelease 不是固件包；所有条目对 X-H2S 真机 `UNTESTED`。

### 1.2 `evan2882/gfx100s2-enhanced` · 新仓库：GFX100S II 1.20 UHD 4K 50p SD boot pair 与 Open Gate/8K 技术笔记
- **URL**：https://github.com/evan2882/gfx100s2-enhanced
- **最新 SHA / 日期**：`242e9cf0aac1b7a646e5eed7e8b1c2d7d3b37a9c`（2026-12-29T05:41:57Z，atom 首条）；同日 05:17–05:39 还有「Publish UHD50 1.0 feature source and hardware validation」「Warn about limited camera testing and clarify build output」「Build the UHD50 SD boot pair from a local 1.20 updater」「Document Open Gate and 8K research in the README」等 5 条提交；created 2026-12-29（search API）。
- **变化摘要**：面向 Fujifilm GFX100S II 固件 1.20 的 UHD 4K 50p 特性源（feature source）与「SD boot pair」构建，附 Open Gate / 8K 研究说明、硬件验证说明，并明确警示「limited camera testing」。
- **证据等级**：`CITED`（commit 标题 + search API 描述，未亲读 README/二进制）。
- **与本项目功能/门禁相关**：SD 启动链路与 G2/G4 表述边界（其「从本地 1.20 updater 构建 SD boot pair」与「有限真机测试」声明可对照我方 `docs/268` 的 SD 启动链路硬阻塞与「G2 打包自洽不证明 loader/MMU/启动」口径）；Open Gate 分辨率路线与 `OpenGateXT5` 属同类外部参照。
- **可借鉴点**：借鉴其「feature source + 有限真机验证」的分层披露方式，强化我方文档对 SD 侧载与真机验证的边界措辞；仅作方法论参照，不引入其构建产物。
- **禁止平移 / 真机未测边界**：GFX100S II 1.20 与 X-H2S 7.30 硬件/固件不同，UHD50 SD boot pair 不可平移；作者自述 hardware validation 属 `CITED`，我方 `UNTESTED`。

### 1.3 `henrikx/fujifilm-x-t2-cfw`（Xt2+）· 斑马纹机内工作与测试边界说明
- **URL**：https://github.com/henrikx/fujifilm-x-t2-cfw
- **最新 SHA / 日期**：main 最新提交 2026-12-29T19:45:50Z「README: how well it is tested, and what is still an experiment」（SHA 未获取，09:22 后 github.com 出口超时）；同日 19:23:06Z「The zebra stripes work on the camera: no blinking in between any more」、18:49/18:40/18:37 README 与命名更新、12:50:45Z「test_all: a mod with its memory in the file is refused by its own check」；★4。
- **变化摘要**：X-T2 自定义固件 Xt2+ 宣称斑马纹（zebra stripes）在相机上工作且不再闪烁，并补充「已测到什么 / 仍是实验」的 README 说明与自检对内存型 mod 的拒绝规则。
- **证据等级**：`CITED`（atom commit 标题，未亲读代码/真机录像）。
- **与本项目功能/门禁相关**：监看叠加层（我方波形 OSD / IRE 面板）与 G4 真机可见性 SOP 的边界表述参照；与反挤压/LUT 监看无直接代码重叠。
- **可借鉴点**：把「机内叠加层真机可见」与「自测范围/实验项」分开披露的文档结构，可用于我方 `docs/115` SOP 与波形 G4 前置清单措辞。
- **禁止平移 / 真机未测边界**：X-T2 CFW 与 X-H2S 7.30 注入路径、OSD 平面完全不同，禁止移植或引用为其真机证明；我方真机波形仍 `UNTESTED`。

### 1.4 `DecayedEarth/camera-firmware-modernization` · SD 侧载静态分析工具与现代化升级目录
- **URL**：https://github.com/DecayedEarth/camera-firmware-modernization
- **最新 SHA / 日期**：`5a7379efca3d`（2026-12-29T06:58:28Z）；同日 `51cb0c98fffa`（04:25:19Z）、`f44ddaec506d`（04:11:45Z）；created 2026-12-29。
- **变化摘要**：Phase 0 / 0.5 F800EXR 静态固件分析工具与报告；Phase 0.6 升级路线图、113 项 `usbcont` 映射与 XPAN aspect=3；Phase 0.7 24 项二进制验证升级目录；仓库描述为「Safety-first camera firmware modernization & SD side-load research (starting with Fujifilm Fine…）」。
- **证据等级**：`CITED`（atom 标题 + search API 描述）。
- **与本项目功能/门禁相关**：SD 侧载安全研究方法与「二进制验证升级目录」的审计格式；与 G1 静态审计、G2 打包声明的条目化表述可对照。
- **可借鉴点**：参考其「安全优先 + 目录逐项二进制验证」的记录粒度，用于我方 SD 启动链路阻塞项的清单化跟踪。
- **禁止平移 / 真机未测边界**：起始机型为 FinePix/F800EXR 系列，非 X-H2S；无 SD 侧载真机结论，禁止平移。

### 1.5 `akadaag/keystone-xt30-web` · Keystone 1.0 RC1 卡文件生成器与 SD 卡校验
- **URL**：https://github.com/akadaag/keystone-xt30-web
- **最新 SHA / 日期**：main 最新提交 2026-12-29T20:46:00Z「Check the zip before and after saving, clearer SD card instructions」（SHA 未获取，出口超时）；前一条 2026-12-28T23:13:37Z「Keystone 1.0 RC1 generator page」；created 2026-12-28。
- **变化摘要**：浏览器端生成 Fujifilm X-T30 固件 2.01 的 Keystone 1.0 RC1 卡文件，新增 zip 保存前后校验和更清晰的 SD 卡操作说明。
- **证据等级**：`CITED`（atom 标题）。
- **与本项目功能/门禁相关**：G2 打包完整性与「不触真实 SD 卡」的交付说明模板；与 X-H2S 7.30 卡包 +52,322,352 B 卡接受/回滚问题无直接代码关系。
- **可借鉴点**： zip 保存前后校验的交付侧自检思路（仅用于离线文档化核对，不生成/写入任何 SD 卡包）。
- **禁止平移 / 真机未测边界**：X-T30 2.01 的 Keystone 卡文件机制与 X-H2S 7.30 注入/SD 启动链路不同，禁止平移或运行。

### 1.6 识别并排除：本项目自身文档镜像 `rhein123666/xh2s-inject`
- **URL**：https://github.com/rhein123666/xh2s-inject
- **最新 SHA / 日期**：search API `pushed_at=2026-12-30T01:11:14Z`，★1；atom 标题「docs: sync round19 batch2 (263/268/269, G3 checker, README pointer fix)」「docs: sync round 19 batch 1 (264-267) throughput diag, Fujifilm track…」「docs: sync 261 event 0x17e6 downstream static and 262 G3 host readine…」「docs: sync 259 AF gate field writers static and 260 Fujifilm tracking…」（SHA 未获取，出口超时）。
- **判定**：该仓库同步的正是本项目 `docs/260`、`docs/263–269` 等内部文档，属**我方自身镜像而非外部新进展**；从「实质新增」中剔除，避免自证循环。证据等级 `CITED`；与本项目功能/门禁无新增外部信息；禁止把镜像提交当作第三方独立佐证。

### 1.7 明确剔除的低相关条目（不列为新增）
- 纯后期/RAW 软件与 LUT 消费端：`yash-garg/filmbox`（Fujifilm 风格 3D LUT 离线 macOS 编辑器）、`KN-develop/kadr-raw`、`BugKillR/gallery-plus`、`BugKillR/fuji-desktop`、`storytold/lightcraft`、`greycard`、`arciva`、`RapidRAW`（仅 RAW 模拟/照片 LUT，非机内监看或固件）。
- 相机周边/遥控器/图传：`teiermobi/furez`（X-E5 胶片配方 Mac 应用）、`robuly123-lgtm/Fujilink`（X-T5 Android USB-C live view）、`kelashry/fujifilm-mac-camera-control`、`heilingbrunner/futschi`、`irg1008/shutterdock`、`BugKillR/gallery-plus`。
- 同名误命中与非富士：`nimaishinb/ffBoot`（2025-12 旧）、`FREITAS1978/FFBootStrap`、`KaylaSmart/ffbooth`、`anhquan7826/initramfs-marble`（最后提交 2026-12-24T06:07:33Z「USB switch hook」，本次窗口无新增）、`QHXWL/zf-mods`（Nikon Zf）、`rileydeacon/s5-unlocker`（Lumix S5）、`Synonym6/FramePilot`（Sony ZV-E10）。
- `X-H2S` 宽泛搜索（in:name,description,readme，1809 条）中大量为 Bambu Lab H2S 3D 打印、文本/AI 仓库噪声，非相机固件。

---

## 2. 用户 m05461 功能集专题结论

| 功能方向 | 本轮检索与结论 | 证据等级 |
|---|---|---|
| **反挤压（anamorphic de-squeeze）** | GitHub search `desqueeze OR anamorphic in:name,description,readme` + `fujifilm` 组合与 Bing 站点检索均未发现富士机内反挤压固件新模块/新提交；`docs/58`、`docs/68` 所述我方离线方案仍无外部新参照。**无公开新进展**。 | `CITED`（有界 0 命中） |
| **LUT 监看改善 / 照片 LUT** | 仅见后期软件 3D LUT、胶片模拟配方与 RAW 编辑器（`filmbox`、`furez`、`greycard`、`arciva`）；未发现机内监看 LUT 注入、照片 LUT 写入或 X-H2S 固件 LUT 模块的新公开进展。**无公开新进展**。 | `CITED`（有界 0 命中） |
| **波形图（waveform）** | `openfugaku/openfugaku-tools` 12-29 提交与 12-30 issue 簇中无波形/OSD 绘制相关新条目；外部仅 `henrikx/fujifilm-x-t2-cfw` 斑马纹叠加层可为「机内叠加可见性披露」提供文档模板，无波形代码可借鉴。我方 `wave_core_v5`（`1681869f…c402`）与 G3 FAIL 状态不变。**无公开新进展**。 | `CITED` / `无公开新进展` |
| **AF / 追焦** | `openfugaku-tools#1656`（X-Pro2 5.11 fuji-ptp tether AF）、#1710（X-T20 exposure/AF emulator）、#1895（X-T10 AE-L/AF-L）均为其他机型或外设；X-H2S `0x4940588` 写者链与 `2/3/5/4` 枚举语义无任何外部新线索。**无公开新进展**。 | `CITED` / `无公开新进展` |
| **SD 启动链路** | **有实质外部线索（§1.1、§1.2、§1.4、§1.5）**：#1863 X-T50 1.32 SD boot v2 facts、`evan2882/gfx100s2-enhanced` GFX100S II 1.20 UHD50 SD boot pair、`keystone-xt30-web` 卡文件校验、`DecayedEarth` SD side-load 研究；`arrebolmedia/xh2s-cine-mod` 的 `38843a8b2642`「SD-boot vehiculo RESUELTO」已记于 `docs/265`，非本轮新增。但均**未解决**我方 `docs/268` 的 X-H2S 7.30 +52,322,352 B 卡接受/回滚与 `PR #1815` DRAM `0x80000000+0x70000000` 映射冲突。 | `CITED` + `INFERENCE`；X-H2S `UNTESTED` |

---

## 3. 已跟踪但本次无新增（去重核对）

| 项目 / 来源 | 基线核对结果 | 判定 |
|---|---|---|
| `arrebolmedia/xh2s-cine-mod` | HEAD 仍为 `991dd91ce08d5f95e9ea1bf78f513ea847676ee2`（2026-12-29T23:36:30Z），`pushed_at=2026-12-29T23:36:33Z`；12-29 起 6 个提交全部已在 `docs/265` 记录；releases=[]、issues=[]；0 star/0 fork。 | **无新增** |
| `SaltyFish0309/OpenGateXT5` | HEAD `9bbf0c789ef1`（2026-12-29T14:55:01Z，Merge PR #3），v0.4.0（2026-12-29T14:55:07Z）与 3 条 12-29 提交全部已在 `docs/265` 记录。 | **无新增** |
| `ocf-archive/fujifilm-x-h2s-firmware-tools` | `pushed_at=2026-12-02T15:16:30Z`、`updated_at=2026-12-21T10:32:43Z`，与 `docs/260` 完全一致；12-29 起 0 commit / 0 release / 0 issue。 | **无新增** |
| `justjake/fujimod` | API 重定向至 `openfugaku/openfugaku-tools`（同 repo id 1421031133），非独立仓库；新提交已并入 §1.1。 | **无独立新增** |
| `fujimod.com`（`bodies/x-h2s/`、`releases`） | `releases` 最新 0.3.1（December 19, 2026，X70/X-E2/X-E2S）；X-H2S 页 Static 9/9、Emulator 4/15、Camera 4/5、FujiMod 2/82、AUTOFOCUS Not run 同 `docs/265`。 | **无新增** |
| Fujifilm 官方固件与 2026-12-14 修改固件警告 | 无 7.31 之后新固件或新警告；均已记于 `docs/260`/`docs/265`。 | **无新增** |
| `anhquan7826/initramfs-marble` | 最新提交 2026-12-24T06:07:33Z「USB switch hook」，早于本轮窗口。 | **无新增** |

---

## 4. 建议吸收借鉴的下一批动作（只读优先，不越界）

1. **P0 · 主线不换**：外部反挤压/LUT 监看/照片 LUT/波形/AF 均无公开新进展；继续按 `docs/266` S1 与 `docs/268` 唯一主下一步——隔离宿主 CPU 后运行 `run_g3_v5core_e`（≥8 guest s，≥8→目标 G3.1 画布 SHA `1758d7ab…dc694`），本轮调研不改变该优先级。
2. **P1 · SD 启动链路对照**：把 `evan2882/gfx100s2-enhanced` 的「UHD50 SD boot pair + limited camera testing」与 #1863「X-T50 1.32 SD boot v2 facts」作为 `CITED` 清单项，用来校核我方 `docs/268` 的「G2 打包自洽 ≠ 启动证明」与 `PR #1815` DRAM 映射冲突表述；不下载、不构建、不写卡。
3. **P2 · 真机可见性披露模板**：参考 `henrikx/fujifilm-x-t2-cfw` 的「已测 / 仍是实验」README 结构，完善我方波形 G4 前置 SOP 与反挤压/LUT 未来立项的门禁措辞；不移植其 X-T2 代码。
4. **P3 · 持续观察清单**：下轮只需查 `openfugaku/openfugaku-tools` main 与 #1863/#1846、#1922（GFX 100 II GPIO/SPI2）、`arrebolmedia/xh2s-cine-mod`、`evan2882/gfx100s2-enhanced` 是否有 X-H2S 7.30/7.31 或波形/LUT/反挤压实质提交；其余摄影/后期/周边仓库默认跳过。
5. **数据获取限制改进**：本轮 GitHub 未认证 core API 60/h 与 search 10 次额度耗尽；下轮优先使用 `commits/<branch>.atom` + 个别 README/issue 页面，并把单次请求超时控制在 8–12 s，避免把时间耗在已耗尽的 API 上。

---

## 5. 来源索引（访问日期均为 2026-12-30）

- https://api.github.com/repos/arrebolmedia/xh2s-cine-mod/commits
- https://api.github.com/repos/openfugaku/openfugaku-tools/commits
- https://api.github.com/repos/openfugaku/openfugaku-tools/releases
- https://api.github.com/repos/openfugaku/openfugaku-tools/issues
- https://api.github.com/repos/SaltyFish0309/OpenGateXT5/commits
- https://api.github.com/repos/ocf-archive/fujifilm-x-h2s-firmware-tools
- https://api.github.com/rate_limit
- https://api.github.com/search/repositories （`fujifilm created:>=2026-12-29`、`X-H2S in:name,description,readme`、`FJMODP01 OR marble_init OR ffboot OR FUJIMOD.BIN`、`fujifilm waveform OR histogram OR LUT created:>=2026-12-27`、`desqueeze OR anamorphic in:name,description,readme`）
- https://api.github.com/search/issues （`X-H2S updated:>=2026-12-29T16:00:00Z`、`fujifilm LUT OR anamorphic OR desqueeze`、`fujimod OR marble_init OR FJMODP01`）
- https://github.com/evan2882/gfx100s2-enhanced/commits/main.atom
- https://github.com/DecayedEarth/camera-firmware-modernization/commits/main.atom
- https://github.com/henrikx/fujifilm-x-t2-cfw/commits/main.atom
- https://github.com/akadaag/keystone-xt30-web/commits/main.atom
- https://github.com/rhein123666/xh2s-inject/commits/main.atom
- https://github.com/anhquan7826/initramfs-marble/commits/main.atom
- https://fujimod.com/releases
- https://www.bing.com （`site:github.com` 反挤压 / LUT / 波形 / X-H2S 7.30|7.31 / SD boot 检索）
