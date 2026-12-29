# 260 · Fujifilm 破解网络情报增量跟踪（2026-12-29）

> 检索日期：2026-12-29（约 17:48–17:50 +08:00）。范围：2026-12 月，重点近 7–14 天；有界增量检索，对照 `CONTINUOUS_TASKS.md` 尾部、`docs/116_EVIDENCE_LEDGER_2026-12-23.md` 尾部与 `docs/244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md` 去重。
> 性质：**纯离线只读情报**，未触碰真机/真实 SD 卡/固件 DAT 原件/刷写路径，未启动模拟器，未提交或推送 GitHub，未改 `CONTINUOUS_TASKS.md` 与 `PROJECT_STATE.md`。
> 证据等级：`OFFICIAL`（厂商一手）/ `PUBLIC REPO`（公开仓库一手元数据与自述）/ `FORUM`（媒体、论坛或二手转述）/ `INFERENCE`（本项目推断）。
> **统一边界：以下所有外部成果对本项目的 X-H2S 均为「真机未测 / 不可直接平移」；外部机型地址、外部未验证补丁与 SD 卡文件不得当作 X-H2S 可用依据。**

## 0. 结论

发现 **4 条实质性新增**（均未在 `docs/244` 与 `docs/116` 尾部记录）：
1. `SaltyFish0309/OpenGateXT5` v0.3.0（X-T5 Ver.4.32，RAM-only Open Gate 矩阵 + Touch-AF 修复，SD Boot v1 路径，2026-12-25 发布 / 12-28 推送）——与 SD 卡注入路径和 AF 观察点有**方法学关联**，但机型/固件不同，不可平移。
2. `ocf-archive/fujifilm-x-h2s-firmware-tools`（原 `iampaulc`，X-H2S v7.49 Ghidra 12.2 反编译研究工具，2026-12-01 建 / 12-02 推送 / 12-21 更新）——同机型但**不同固件版本**，仅研究工具、明确不可安装。
3. Fujifilm 官方《Important Notice Regarding Software Modification Tools》（2026-12-14，经 Fuji Rumors 全文转载）——官方明确警告修改固件的风险与保修失效，属 `OFFICIAL` 文本经 `FORUM` 转载。
4. `openfugaku/openfugaku-tools#1526`（X-E5 1.12 SD boot + 自定义 RAM patch 真机确认，2026-12-18）——跨机型 SD boot 实践线索，不构成本项目证据。

## 1. 新增条目逐条记录

| # | URL | 日期 | 项目 / 结论 | 证据等级 | 与 X-H2S 波形/AF 主线相关性 |
|---|---|---|---|---|---|
| 1 | [SaltyFish0309/OpenGateXT5](https://github.com/SaltyFish0309/OpenGateXT5) · [v0.3.0 release](https://github.com/SaltyFish0309/OpenGateXT5/releases/tag/v0.3.0) · [PR #2](https://github.com/SaltyFish0309/OpenGateXT5/pull/2) | repo created `2026-12-25T07:53:04Z`；v0.3.0 published `2026-12-25T16:05:26Z`；pushed `2026-12-28T05:26:23Z`；updated `2026-12-29T08:50:01Z` | X-T5 官方固件 **Ver. 4.32** 上的 RAM-only 全传感器 3:2 Open Gate 矩阵（6.2K 3:2 `6240x4160`、4K 3:2 `3840x2560` 超采样；23.98/24/25/29.97p，H.265 10-bit 4:2:2/4:2:0，Long GOP 50/100/200/360 Mbps，4K 3:2 All-Intra 360 Mbps）；新称 Touch-AF 修复（AF 搜寻时实时取景不再放大）、C1–C7 安全、重启回 16:9；SD Boot v1 与 USB 诊断工具来自 `justjake/fujimod`。仅源码无 Fujifilm 固件，需自备官方 Ver.4.32；给出 `marble_init.bin` SHA `1bac663a94bcca12c6b18ca417bb0df4a6369ede0842d516e18163913a3a1dc8`、`ffboot.bin` SHA `53b38f9c056752fead1e116149d0890ac11c7f49c23c8c623c3589fb0e07b550`；GPL-3.0、2 star、0 fork、0 open issue；自述最长测试片段 76 s、部分组合仅模拟检查 | `PUBLIC REPO`（GitHub API 元数据 + release 原文；硬件效果自述未经本项目复现） | **方法学间接相关**：SD Boot v1 + RAM-only 卡片启动链路与本项目 SD 卡注入路线同族；Touch-AF 修复属 AF 类观察点。**不可直接平移**：X-T5/4.32 ≠ X-H2S/7.30，其卡文件 SHA、地址与预设 `--preset 3.3` 均不得用于 X-H2S；对本项目 X-H2S 波形/AF **真机未测** |
| 2 | [ocf-archive/fujifilm-x-h2s-firmware-tools](https://github.com/ocf-archive/fujifilm-x-h2s-firmware-tools) · [Camera Firmware Hacks 条目](https://camerafirmwarehacks.com/projects/fujifilm-x-h2s-firmware-tools) · [X-H2S 索引](https://camerafirmwarehacks.com/fujifilm/x-h2s) | repo created `2026-12-01T21:07:34Z`；pushed `2026-12-02T15:16:30Z`；updated `2026-12-21T10:32:43Z`（原 owner `iampaulc`，已转移至 `ocf-archive`） | 描述为「Fujifilm X-H2S (v7.49) firmware reverse-engineering & Ghidra 12.2 C decompilation」，语言 C；1 star、0 fork、1 open issue、无 license；第三方站点写明「Nothing here is ready to install on a camera」「研究工具，含两段代码反编译供阅读」 | `PUBLIC REPO`（API 元数据）+ `FORUM`（第三方站点转述） | **同机型但版本不同**：X-H2S v7.49 ≠ 本项目 7.30；仅静态研究工具、无波形/AF 补丁与验证报告，对 X-H2S 7.30 波形/AF 主线**无直接可用成果，真机未测**；后续可低优先级关注其反编译产物是否含 AF 状态语义 |
| 3 | [Fuji Rumors: Fujifilm Warns Against Modified Firmware – Permanent Damage Possible](https://www.fujirumors.com/fujifilm-warns-against-modified-firmware-permanent-damage-possible/) | `2026-12-14` | 全文转载 Fujifilm 官方《Important Notice Regarding Software Modification Tools》：不验证第三方修改工具的内容/操作/安全；安装非正版软件可能导致无法启动、图像/视频损坏、意外故障、永久损坏及官方固件无法再正常安装/更新；保修不适用或失效；强烈建议只用官网正版固件。相关二次评论：[jmplisson Substack 2026-12-25](https://jmplisson.substack.com/p/fujifilm-x-series-firmware-avoid-modified-versions) | `OFFICIAL`（公告正文，经 `FORUM` 转载；未直接定位到 Fujifilm 官网原始公告 URL） | **风险/门禁相关，非技术补丁**：与本项目的 G1/G2/G4 证据门与「不自动上机」政策一致；不构成波形或 AF 实现依据，反而强化不得刷写/不得把外部未验证成果当可用的边界 |
| 4 | [openfugaku/openfugaku-tools#1526](https://github.com/openfugaku/openfugaku-tools/issues/1526) | `2026-12-18T02:25:32Z` | X-E5 固件 1.12 的 SD boot + 自定义 RAM patch 已在真机确认，讨论 autostart 所需条件；同类 SD 卡引导讨论见 [justjake/fujimod#1163](https://github.com/justjake/fujimod/issues/1163)（X100 fw 2.11）与 [#818](https://github.com/justjake/fujimod/issues/818)（X-T30 fw 2.01） | `FORUM`（GitHub issue 一手讨论，真机结论为作者自述） | **弱相关**：仅佐证 SD-boot + RAM patch 跨机型生态活跃，不能推及 X-H2S 启动链或波形/AF；X-H2S 真机未测、不可直接平移 |

## 2. 已核对但未记为本轮「新增」的来源

- `docs/244` 已记录：[arrebolmedia/xh2s-cine-mod](https://github.com/arrebolmedia/xh2s-cine-mod)（created 2026-12-28，Fix1/Fix2 自述）、Fuji Rumors 2026-12-22/27、Fstoppers、DigitalCameraWorld；`docs/257` 已独立静态复核 Fix1 门控字段 `0x4940588`，故不重复收录。
- `docs/73`/`docs/74`/`docs/186` 等已记录 FujiMod 生态：[fujimod.com](https://fujimod.com/) 2026-12-19 的 0.3.1、[justjake/fujimod](https://github.com/justjake/fujimod) 与 X-H2S 机身页；本轮复核 [fujimod.com/bodies/x-h2s/](https://fujimod.com/bodies/x-h2s/)：静态分析 9/9、Emulator 4/15（含 `SD boot v1: stock firmware ... Passed`）、Camera 4/5、FujiMod 2/82（AUTOFOCUS/BUILD OVERLAY/FRAMING GUIDELINE 等均 `Not run`、SD boot v1 FujiMod 卡 `Not run`）、SD card and install 1/2（Boot ROM 读卡 `Passed`、真机 FujiMod SD 启动 `Not run`）。该页无新可安装 X-H2S 波形/AF 成果，仅作为「真机未测」的交叉印证。
- 2026-12-23 视频转述（如 `zolotube.com/watch?v=vPjUygPOLQ4`）与 12-22/27 报道同属 Edvard / 5 代机 AF 话题，数字源自 X-S20 社区，已由 `docs/244` 标注不可搬到 X-H2S。
- 官方站点 `fujifilm-x.com`、`fujifilm.com.cn` 检索未见 2026-12 月新增 X-H2S 固件/AF 修复公告。

## 3. 检索范围与未覆盖

- 已检索：Bing/Exa/Keenable 多引擎组合查询（X-H2S / X-T5 / X-H2、hidden menu、SD card injection、firmware reverse engineering、GitHub 2026-12 新仓与 release、Fuji Rumors 12 月）；并直接读取 GitHub API 仓库/release 元数据、Fuji Rumors 与 Fujimod 一手页面。
- 未覆盖：Reddit / X / Discord / 中文论坛逐帖深挖、GitHub 全量代码搜索与 commit 级 diff、Bilibili/YouTube 视频全文转录、Fujifilm 官网公告原 URL 定位。因 17:52:30 硬截止，按已有结果交付。

## 4. 后续跟进建议（仅只读，均不进入真机/SD 写路径）

1. **值得低优先级跟进**：`OpenGateXT5` 的 SD Boot v1 构建组织与 `analysis/STAGE3_HARDWARE_REPORT.md` 中硬件/模拟检查分级方法，可借鉴其证据标注口径；其 X-T5 4.32 产物与地址不得用于 X-H2S。
2. **低优先级关注**：`ocf-archive/fujifilm-x-h2s-firmware-tools` 后续是否补入 v7.30 或 AF 状态机语义；当前 v7.49 工具与本项目 7.30 主线不直接兼容。
3. **风险记录**：将 Fujifilm 2026-12-14 官方修改固件警告纳入后续真机门禁讨论的背景（与 G1/G2/G4 一致），本轮不改任何门禁文档。
4. **AF 主线唯一继续方向不变**：仍为本地静态追 `0x4940588` 写者/状态枚举（`docs/257` §6）；外部新条目未提供 X-H2S 7.30 可用的 AF 补丁或波形成果。
