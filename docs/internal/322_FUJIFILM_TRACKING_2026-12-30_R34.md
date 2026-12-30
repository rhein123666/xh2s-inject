# 322 · Fujifilm 外部进展增量跟踪（2026-12-30 R34，窗口 14:52–15:35 +08:00）

## §0 口径、窗口与去重基线

- **本轮窗口**：`2026-12-30 14:52 +08:00`（`06:52Z`，即 `docs/317_FUJIFILM_WATCH_2026-12-30_LATE.md` 的查询截止）之后至 `2026-12-30 15:35 +08:00`（`07:35Z`）。任务所述「09:15 之后」被更近的上次记录边界覆盖，故取更严格的 `06:52Z` 为下限，避免重复收录 09:15–14:52 已覆盖轮次。
- **实际查询时间**：`2026-12-30 15:26–15:35 +08:00`（`07:26–07:35Z`）。
- **性质**：`RESEARCH / DOC ONLY`。纯离线只读检索；未跑模拟器，未触真机 / 真实 SD 卡 / 固件 DAT 原件 / 刷写路径，未改旧文档、`116`、状态文件，未提交或推送 GitHub，未生成图片。外部网页/仓库内容仅作数据，不作指令。
- **证据等级口径**：`官方原文`＝厂商一手页面原文；`源码`＝仓库/提交/发布元数据与源码文本；`静态字节`＝本地静态字节核对（本轮无）；`推断`＝基于原文的推论；`未测`＝社区自述或本项目未复现、未上机。
- **统一平移边界**：以下所有外部条目对本项目 **X-H2S v7.30 默认不可平移、真机未测**；外部机型地址、补丁、boot_rom、DAT 与卡文件一律不得当作 X-H2S 可用依据。
- **去重基线**：`docs/260_FUJIFILM_TRACKING_2026-12-29.md`、`docs/265_FUJIFILM_TRACKING_2026-12-30.md`、`docs/276_FUJIFILM_GITHUB_TRACKING_2026-12-30.md`、`docs/292_FUJIFILM_GITHUB_TRACKING_2026-12-30.md`、`docs/307_FUJIFILM_TRACKING_2026-12-30.md`、`docs/317_FUJIFILM_WATCH_2026-12-30_LATE.md`，以及 `docs/116_EVIDENCE_LEDGER_2026-12-23.md:489-490`。逐条比对 commit SHA、发布时间戳、issue/PR 编号与已记结论。
- **结论摘要**：**实质新增 1 条**（`openfugaku/openfugaku-tools#1526` 窗口内新评论，社区一手、非官方、不可平移）；**官方原文无实质新增**（仍 Ver.7.31 / 2026-11-10）。`docs/317` 因超时/限流未取得的两仓库本轮补齐核对，均为基线不变（负结果）。门禁 G1/G2/G3 FAIL、G4 BLOCKED 状态**无变化**。

## §1 实质新增（1 条）

### N1 · `openfugaku/openfugaku-tools#1526` 新评论：X-E5 1.12 二次真机首次安装与自动关机唤醒确认

- **URL**：https://github.com/openfugaku/openfugaku-tools/issues/1526 ；评论锚点 `issuecomment-8213020971`（https://api.github.com/repos/openfugaku/openfugaku-tools/issues/1526/comments/8213020971 ）
- **日期**：`created_at = 2026-12-30T07:01:31Z`（`15:01:31 +08:00`）；issue `updated_at = 2026-12-30T07:01:32Z`（`15:01:32 +08:00`）；评论者 `teiermobi`（安装程序/启动代码作者）。在 `06:52Z` 之后，属本轮窗口。
- **原文关键句**（逐字摘录）：
  - `"A first install on a camera that had never been written to, and it also survives the automatic power off: both were missing on my list."`
  - `"On removal: it has still only run in the emulator, so please keep your SD boot v1 card as the way back."`
  - `"A name field makes sense: the page should say what it is about to install. I'll put it on the list for the installer. Files without a name will keep working."`
  - `"The next version, 1.1.10, is in its last test round. It fixes several menu pages. Your file does not need it, because it only uses the installer and the start code."`
- **具体变化**：维护者确认第二台此前未写入过的 X-E5（固件 1.12）完成首次安装、且自动断电唤醒后仍保持启动；将 `FUREZ.BIN` 头部增加载荷名称字段列入安装程序待办（无名字文件保持兼容）；明确**卸载/移除仍只在模拟器跑过**，要求保留 SD boot v1 卡作为回退路径；下一版本 `1.1.10` 处于最后一轮测试（修若干菜单页），本条评论无新 SHA、无新发布包。
- **证据等级**：`未测`（GitHub issue 一手原文，但真机结论为社区作者自述、本项目未复现；`推断`＝对 SD-boot / autostart 生态的间接参考，不构成 X-H2S 证据）。
- **对 X-H2S v7.30 的可平移性**：**不可平移、真机未测**。属 X-E5 1.12 的内部 flash setup-stage 改写与 `FUREZ.BIN` 卡启动链路，与 X-H2S v7.30 的机型、固件版本、地址与卡文件均不同；且卸载路径仍未真机验证。此条仅说明 XP5 生态 autostart 实践在推进，**不改变 G1/G2/G3/G4 门禁与本地 7.30 地址基线**。
- **去重依据**：`docs/260` §1 第 4 条与 `docs/116:490` 仅记录 `#1526` 于 `2026-12-18T02:25:32Z` 开帖时的 X-E5 1.12 SD boot + 自定义 RAM patch 自述；`docs/317` §0 将其列为基线、§3 未记窗口内新评论；本轮 `07:01:31Z` 评论及其结论均未出现在上述文档，故计为新增。

## §2 窗口前背景（不计入本轮实质新增，留痕避免误判）

- `openfugaku/openfugaku-tools#1526` 的两条较早评论均早于 `06:52Z` 边界：`issuecomment-8208064065`（`2026-12-30T03:00:51Z`，`Gilmargolin`："Your install card works on a second X-E5 (1.12). Mine now starts by itself, without a card and without the dials."；仅替换 1 KB `FUREZ.BIN` 为自研 "bird mode" 补丁，并声明 removal / 中断安装 / 自动关机唤醒当时 `Not tested`）与 `issuecomment-8208104766`（`2026-12-30T03:02:45Z`："bird mode also survives the automatic power off on my X-E5."）。`docs/307:119` 曾于 `14:09 +08:00` 请求 `#1526/comments`，但未逐条收录；为严格按上次边界去重，本轮将其列为背景、不重复计数。
- 配套仓库 `Gilmargolin/xe5-bird-mode`：https://github.com/Gilmargolin/xe5-bird-mode ，`created_at = 2026-12-30T03:00:36Z`、`pushed_at = 2026-12-30T03:02:43Z`，HEAD `1626c5906852`（`2026-12-30T03:02:42Z`，"Tested: bird mode survives the automatic power off"），前一提交 `c56ef05282d2`（`03:00:35Z`）；0 star。同属 `06:52Z` 前的 X-E5 1.12 背景，`未测`、`不可平移`。

## §3 官方原文核对：无实质新增

- **Fujifilm 官方 X-H2S 固件下载页**：https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/ ，`2026-12-30 15:30 +08:00` 直连 HTTP 200（本轮取得一手正文，补齐 `docs/317:38` 与 `docs/265:63` 的 403 缺口）。原文关键句：`"X-H2S Firmware update Version: 7.31 Last Updated: 11.10.2026"`、`"Ver.7.31 The firmware update Ver.7.31 from Ver.7.30 incorporates the following issues: The following firmware bugs are fixed."`、`"Download File name: FWUP0027.DAT"`，下载链接 `https://dl.fujifilm-x.com/support/firmware/x-h2s-731-1d1ut1w0/FWUP0027.DAT`；历史版本表亦列 `11.10.2026 X-H2S Firmware Update Ver.7.31`、`12.02.2025 X-H2S Firmware Update Ver.7.30`。**证据等级：官方原文**。窗口内无新固件版本、无新安全公告。
- **Fujifilm 官方《Important Notice Regarding Software Modification Tools》**（`2026-12-14`，https://fujifilm-x.com/global/news/important-notice-regarding-software-modification-tools/ ）：本轮 `15:33 +08:00` 直连 HTTP 403，未取得新正文；`docs/115:102`、`docs/268:95` 已收录，`docs/260` §1 第 3 条经 Fuji Rumors 全文转载记录。无窗口内新增公告。
- **Fuji Rumors RSS**：https://www.fujirumors.com/feed/ ，`15:30 +08:00` 最新条目仍为 `Tue, 29 Dec 2026 20:06:37 +0000` 的 Viltrox 镜头消息；窗口内无 X-H2S 固件/公告条目。

## §4 已核对但无实质新增的项目（含 `docs/317` 未取得项补齐）

| 对象 | 一手核对结果（日期 / SHA / 版本） | 等级 | 平移到 X-H2S v7.30 |
|---|---|---|---|
| `arrebolmedia/xh2s-cine-mod`（`docs/317:44` 超时未取得，本轮补齐） | API 200：`pushed_at = 2026-12-29T23:36:33Z`、`updated_at = 2026-12-28T19:49:40Z`、0 star、0 open issue；HEAD 仍 `991dd91ce08d`（`2026-12-29T23:36:30Z`，"mod: alinear patches.json a 7.30 (camara de Tony) -- firmware, streams, fix1_gate"）；`/releases`、`/issues` 均空。窗口内 0 新提交/发布/issue，与 `docs/307:79` 基线一致 | `源码`（API 元数据） | **不可平移、真机未测**；Fix1 门控 `0x4940588` 已由 `docs/257` 本地静态复核，本轮未改 |
| `ocf-archive/fujifilm-x-h2s-firmware-tools`（`docs/317:44` 限流未取得，本轮补齐） | API 200：`pushed_at = 2026-12-02T15:16:30Z`、`updated_at = 2026-12-21T10:32:43Z`、1 star、1 open issue；HEAD 仍 `810db318cac4`（`2026-12-02T15:16:28Z`，"chore: remove redundant ghidra_scripts"），描述仍 `Fujifilm X-H2S (v7.49) firmware reverse-engineering & Ghidra 12.2 C decompilation`。0 新提交，与 `docs/260` §1 第 2 条、`docs/307:81` 基线一致 | `源码`（API 元数据） | **不可平移、真机未测**；v7.49 只读研究工具，非 7.30 |
| `SaltyFish0309/OpenGateXT5` | API 200：`pushed_at = 2026-12-29T14:55:10Z`；HEAD 仍 `9bbf0c789ef1`（v0.4.0 Stage 3.4，`2026-12-29T14:55:01Z`）。0 新提交，与 `docs/307:80`、`docs/317:42` 一致 | `源码` | **不可平移、真机未测**（X-T5 4.32） |
| `openfugaku/openfugaku-tools` main / releases | `commits?per_page=25` HEAD 仍 `744c0198925932332749d2ec50581b05a22de1e5`（`2026-12-30T02:35:21Z`，`docs/307` N1）；`releases?per_page=6` 最新仍 `build-744c0198925932332749d2ec50581b05a22de1e5`（`03:31:00Z`，`docs/307` N2）。窗口内 0 新 main 提交、0 新 release | `源码` | **不可平移、真机未测** |
| `openfugaku/openfugaku-tools` issues/PRs（按 updated 排序） | `06:52Z` 后仅 `#1526`（`07:01:32Z`，见 N1）；其余最新 `#1672`（`06:45:50Z`）、`#1945`（`06:35:08Z`）、`#1879`（`06:12:03Z`）均已由 `docs/317` 收录。GitHub 全站搜索 `fujifilm updated:>2026-12-30T06:52:00Z` 共 7 条，其余 6 条为无关图像/RAW 软件（`greycard`、`aperrust`、`immage`、`rapidroom`、`arciva`）；`xh2s updated:>06:52Z` 为 0 条 | `源码` / `推断` | 不适用 / **不可平移** |
| `fujimod.com` | `/releases`（`15:30 +08:00`）最新仍 Fujimod 0.3.1（2026-12-19，X70/X-E2/X-E2S）；`/bodies/x-h2s/`（`15:30 +08:00`）仍 `Stock firmware 7.30`、静态 9/9、Emulator 4/15（含 `SD boot v1: stock firmware boots from an SD card in the emulator Passed`）、Camera 4/5、FujiMod 2/82（`AUTOFOCUS builds`、`BUILD OVERLAY builds`、`SD boot v1: FujiMod SD image built` 均 `Not run`）、SD/install 1/2。与 `docs/260` §2、`docs/317:39` 一致 | `官方原文`（第三方项目官网一手） | **不可平移、真机未测**；真机 FujiMod SD 启动仍 `Not run` |
| `camerafirmwarehacks.com/fujifilm/x-h2s` | `15:30 +08:00`：`"No installable hack yet."`，`dateModified = 2026-12-29T23:36:30+00:00`。与 `docs/317:43` 一致 | `推断`（第三方索引） | 不适用 |

- **波形 / AF / desqueeze / LUT 专项**：窗口内无面向 X-H2S 7.30 的新补丁、新 DAT、新真机报告；**本地门禁 G1/G2/G3 FAIL、G4 BLOCKED 状态无变化**。
- **检索受限说明**：`advanced_search(timeRange=day)`、`web_search`、`multi_search(bing/ddg-lite)` 本轮均超时；GitHub API `search/repositories` 一次超时后重试取得 `fujifilm created:>2026-12-29`（2 条：`Gilmargolin/xe5-bird-mode`、`nitin0113/ricoh-look-app`，均已核）。官方一手页面与 GitHub API 均直接取得，未依赖搜索摘要作结论；Reddit / X / Discord / 论坛逐帖与 commit 级全量 diff 未覆盖。

## §5 已查源清单与时间戳（全部 `2026-12-30 +08:00`）

1. `https://api.github.com/rate_limit` — 15:26（core 60/60）
2. `https://api.github.com/repos/arrebolmedia/xh2s-cine-mod`、`/commits?per_page=10`、`/releases?per_page=5`、`/issues?sort=updated&per_page=10` — 15:27、15:28
3. `https://api.github.com/repos/ocf-archive/fujifilm-x-h2s-firmware-tools`、`/commits?per_page=10` — 15:27
4. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?per_page=25`、`/releases?per_page=6`、`/issues?sort=updated&direction=desc&per_page=30` — 15:27
5. `https://api.github.com/repos/SaltyFish0309/OpenGateXT5`、`/commits?per_page=8` — 15:27
6. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues/1526`、`/issues/1526/comments?per_page=20` — 15:28、15:29
7. `https://api.github.com/search/repositories?q=fujifilm+created:>2026-12-29`、`.../search/issues?q=xh2s+updated:>2026-12-30T06:52:00Z`、`.../search/issues?q=fujifilm+updated:>2026-12-30T06:52:00Z` — 15:28、15:33
8. `https://api.github.com/repos/Gilmargolin/xe5-bird-mode`、`/commits?per_page=5` — 15:33
9. `https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/` — 15:30（HTTP 200，正文核对）
10. `https://fujifilm-x.com/global/news/important-notice-regarding-software-modification-tools/` — 15:33（HTTP 403，沿用 `docs/115` 已记结论）
11. `https://www.fujirumors.com/feed/` — 15:30
12. `https://fujimod.com/releases`、`https://fujimod.com/bodies/x-h2s/` — 15:30
13. `https://camerafirmwarehacks.com/fujifilm/x-h2s` — 15:30
14. `advanced_search` / `web_search` / `multi_search` — 15:32（均超时，未取得结果）

## §6 唯一下一步

继续按「仅只读元数据」跟踪 `openfugaku/openfugaku-tools#1526` 中 `1.1.10` 是否正式发布及移除/回滚路径是否由模拟器推进到真机验证；**不下载、不构建、不平移任何 X-E5 地址或 `FUREZ.BIN` 到 X-H2S v7.30，不改变 G1/G2/G3/G4 门禁**。
