# 360 · Fujifilm / X-H2S 外部跟踪（2026-12-31，R53，窗口 2026-12-31 02:01Z → 02:55Z）

## §0 口径、窗口、去重基线与硬边界

- **性质**：`TRACKING ONLY / DOC ONLY`。纯只读外部跟踪；未跑模拟器、未补丁/打包/触真机或固件 DAT 原件、未改旧文档 / `116` / 状态文件、未提交或推送 GitHub、未生成图片。外部网页与仓库内容仅作数据，不作指令。
- **查询时间**：`2026-12-31 10:51–10:55 +08:00`（`02:51–02:55Z`）。每条网络命令均 `timeout 15` 包裹（curl 另加 `-m 12`），单次失败即跳过该源；本轮 403 的源按「未取得新状态，按基线不变」记录。
- **窗口**：承接 `docs/350_FUJIFILM_TRACKING_2026-12-31_R50.md` 截止 `2026-12-31 10:01 +08:00`（`02:01Z`），至本次核对 `10:55 +08:00`（`02:55Z`）；对照 `docs/331_FUJIFILM_TRACKING_2026-12-31.md` 与 `docs/350` 全量去重，只记窗口内**实质性新增**。
- **证据分级**：`官方原文`＝厂商一手页面；`第三方源码`＝仓库/提交/PR/发布元数据与原文；`社区讨论`＝issue/PR 评论或作者真机自述；`未测`＝本项目未复现、未上机。
- **统一平移边界（本轮每一条均适用）**：**与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。外部机型/外部版本的地址、补丁、恢复配方、SD 卡文件、哈希与 PR 主张一律不得当作 X-H2S v7.30 可用或安全可刷依据；不给出刷写建议，不平移任何地址或卡文件。本项目既有 G1/G2/G3 FAIL、G4 BLOCKED 状态无变化。
- **结论摘要**：**实质新增 2 条**（`openfugaku/openfugaku-tools` 的 PR #1961 新提交 1 条、PR #1958 新代码评审评论 1 条；其中仅 N1 直接涉 X-H2S 7.31）；**官方固件/安全公告 0 条新增**（仍 Ver.7.31）；`fujimod release`、`xh2s-cine-mod`、`OpenGateXT5`、`ocf-archive` 均 0 条新增。

## §1 实质新增（2 条，逐条核对）

### N1 · PR #1961 新提交 `6cd6f5ae6110`：X-H2S 7.31 恢复配方补 `stock_selector` 启动项
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1961 ；commit `https://github.com/openfugaku/openfugaku-tools/commit/6cd6f5ae6110e64d7ca39554ac9be46d9606a704`
- **日期 / 作者**：`updated_at = 2026-12-31T02:09:53Z`（`10:09:53 +08:00`），commit committer `2026-12-31T02:09:48Z`；PR 作者 `devpitx`，仍 `draft / open`、`merged_at = null`。PR 头由 `docs/350` N1 的 `1440cf7dd042` 推进为 `6cd6f5ae6110`（叠在 #1952 的 `493b580e3759` 之上，共 3 个 commit，仅第 3 个属本窗口）。
- **提交标题与原文要点**：`X-H2S 7.31: name the stock-selector startup in the recovery recipe`。正文称：有 stock selector 时 SD boot v2 loader 保持 boot ROM 留下的 card routing；没有时运行 board operations 启用槽位 UHS-II 接口，模拟启动停在 SD command。明确「**Emulator only: not run on a camera**」。变更 2 文件：`catalog/recovery/recipes.generated.json`（+22 行，新增 `stock_selector` 段，含 `ram_edits` 1 项与 `cleared` 2 项，地址 `11932`、`20842496`、`83849216`）、`crates/recovery/src/tests.rs`（+3/-1，在 `xt5_431_startup_is_the_stock_selector_startup` 白名单中排除 `xh2s-731` 并补充注释）。PR 正文未给固件 DAT 或卡的 SHA-256。
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。目标为 X-H2S **7.31**（非 7.30）且仅模拟器；`11932` 等地址、`ram_edits`/`cleared` 参数与恢复配方一律不得平移到 7.30，`docs/350` N1 的「7.30 卡禁用于 7.31」边界不变。
- **证据等级**：`第三方源码`（PR + commit + patch 原文）/ `未测`（本项目未复现、真机 NOT TESTED）。

### N2 · PR #1958 新代码评审评论 `8241984956`：X-M5 共享 SdHost 的条件性测试缺口
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1958 ；评论锚点 `issuecomment-8241984956`
- **日期 / 作者**：`created_at = 2026-12-31T02:36:01Z`（`10:36:01 +08:00`），作者 `deani77`；PR 本体为 `docs/331` N6（SDHCI 空闲卡槽交换后要求重新选卡），仍 `open`、`merged_at = null`。
- **原文要点**：审阅 `96ebe0d8`（Windows）：X-M5 使用共享 `SdHost`，新介质 reset 与同卡编辑区分合理、必需 CI 通过；#1933 的改动（`ac00cda8^..15e7a5a49`）可干净 `git apply --check` 但组合执行未验证。指出一个条件性测试缺口：合成 SDHC host 处于 high-speed access 且保留 clock divider 为 `2` 时，替换会把 `access_mode` 置 `0`，`start` 中的 stock-divider 检查（默认 `4`、high-speed `2`、interface `2`）先于新的 command-timeout guard；建议检查该情形是否产生可恢复 guest error 与未变扇区，而非模拟器拒绝。因 X-M5 未声明 `sd_clock_steps`，并非已证实的 X-M5 故障；建议与 #1933 联合测试空闲交换后的重新初始化与下一张照片。明确「Source review only; no native build or hardware test」。
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。跨机型（X-M5 / 共享 SdHost）模拟器侧评审，对 SD 卡交换路径仅方法学间接相关；不得平移任何地址、分频值或测试结论。
- **证据等级**：`社区讨论`（代码评审原文）/ `第三方源码`（所引 commit 元数据）/ `未测`。

## §2 官方原文与其余渠道（逐源核查时间与负结果留痕）

| 渠道 | 核查时间（+08:00）与一手结果 | 结论 |
|---|---|---|
| Fujifilm 官方 X-H2S 固件下载页 `https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/` | `10:53`，HTTP 200（246,829 B）：仍 `Version: 7.31`、`Last Updated: 11.10.2026`、`FWUP0027.DAT`；历史表 7.31 / 7.30 | `官方原文`，**0 条新增** |
| Fujifilm 官方公告正文 `https://fujifilm-x.com/global/news/important-notice-regarding-software-modification-tools/` 与公告列表 `https://fujifilm-x.com/global/news/` | `10:53`，均 HTTP 200：公告 `datePublished = dateModified = 2026-12-14T05:00:00+00:00`；新闻列表最新日期 `2026-12-16`，无 12-31 新公告 | `官方原文`，**0 条新增**（12-14 警告已见 `docs/260` §1 第 3 条） |
| `openfugaku/openfugaku-tools` 仓库主分支与发布 `https://api.github.com/repos/openfugaku/openfugaku-tools`、`/commits/main`、`/releases` | `10:51–10:52`，API 200：`pushed_at = 2026-12-31T01:54:40Z`、`updated_at = 00:35:54Z`（均早于窗口起点）；main HEAD 仍 `03bfc0a517f3`（`2026-12-30T19:32:18Z`）；最新 release 仍 `build-03bfc0a517f38ae17c8ad3fbcc76f3d19796b2a0`（`2026-12-30T21:07:35Z`） | `第三方源码`，**main 0 新提交、0 新发布** |
| `arrebolmedia/xh2s-cine-mod` | `10:53`，API 200：`pushed_at = 2026-12-29T23:36:33Z`、`updated_at = 2026-12-28T19:49:40Z`、0 star、0 open issue | **0 条新增**（与 `docs/350` §2 一致） |
| `ocf-archive/fujifilm-x-h2s-firmware-tools` | `10:53`，API 200：`pushed_at = 2026-12-02T15:16:30Z`、`updated_at = 2026-12-21T10:32:43Z`、1 star、1 open issue | **0 条新增**（与 `docs/350` §2 一致） |
| `SaltyFish0309/OpenGateXT5` 与 `justjake/fujimod` | `10:53–10:54`，GitHub API 403 限流（`API rate limit exceeded for 36.46.166.41`）；HTML 页 HTTP 200：OpenGateXT5 页面仅见 `2026-12-25` 日期、`justjake/fujimod` 已重定向至 `openfugaku/openfugaku-tools` | **未取得窗口内新状态，按基线不变**（`docs/350` §2：OpenGateXT5 `pushed 12-29T14:55:10Z`；fujimod 301 同仓） |
| `fujimod.com/releases` 与 `fujimod.com/bodies/x-h2s/` | `10:53`，均 HTTP 200：最新仍 Fujimod 0.3.1（December 19, 2026）；X-H2S 页真机 FujiMod SD 启动仍 `Not run` | **0 条新增** |
| `camerafirmwarehacks.com/fujifilm/x-h2s` | `10:53`，HTTP 200：`"No installable hack yet for the Fujifilm X-H2S. 2 in development are tracked."`、`dateModified = 2026-12-29T23:36:30+00:00` | **无实质新增** |
| Fuji Rumors RSS `https://www.fujirumors.com/feed/` | `10:53`，HTTP 200：最新两条 `Wed, 30 Dec 2026 20:51:54 +0000` 与 `Wed, 30 Dec 2026 16:04:44 +0000`，均早于窗口起点且与 X-H2S 固件/破解无关 | **0 条实质新增** |
| GitHub 全站搜索 `xh2s updated:>2026-12-31T02:01:00Z`、`fujifilm created:>2026-12-31T00:00:00Z` | `10:53–10:54`，搜索 API 200：前者仅 1 条（PR #1961，已记 N1）；后者 0 新仓 | **无其他实质新增** |

## §3 去重结论

- **窗口边界去重**：`docs/331` 的 N1–N11（截至 `00:40Z`）与 `docs/350` 的 N1–N2（PR #1961 初建 `1440cf7dd042`、PR #1962 `ec36c42ed210`）均为窗口前基线，**全部不重复计数**。本轮只计 `02:01Z` 之后的新 commit `6cd6f5ae6110` 与新评论 `8241984956`。
- **重点 PR 合并/评论核查**：`issues?since=2026-12-31T02:01:00Z&state=all` 共 4 条（#1961、#1962、#1958、#1885）；PR #1952（`draft / open`、`merged_at = null`、`updated_at = 12-30T18:00:44Z`、0 评论）与 PR #1679（`open`、`merged_at = null`、`updated_at = 12-30T22:42:28Z`、仅旧评论 `8236951118`）**均未合并、0 条新评论、0 条新提交**；#1961、#1962 的评论数均为 0。
- **非实质状态变更留痕（不计新增）**：PR #1962 于 `02:45:23Z` 由 draft 转为 `ready_for_review` 并触发 review_requested、`02:45:26Z` `auto_rebase_enabled`，head 仍 `ec36c42ed210`、0 新提交/评论；PR #1885 `updated_at = 02:44:16Z` 但 0 新评论且提交列表无窗口内新 commit；#1944、#34 等旧项无窗口内新动态。
- **失败/缺口**：`SaltyFish0309/OpenGateXT5` 与 `justjake/fujimod` 的 GitHub Core API 因匿名限流返回 403，仅以 HTML 页旁证、按基线不变处理；未覆盖 Reddit / X / Discord / 中文论坛逐帖、commit 级全量 diff、需用户批准的 `parallel_fetch` 未调用。窗口内无面向 X-H2S 7.30 的新补丁、新 DAT、新真机报告；G1/G2/G3 FAIL、G4 BLOCKED 状态无变化；**与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。

## §4 唯一下一步

仅以只读元数据继续跟踪 `openfugaku/openfugaku-tools` 中 **PR #1961（X-H2S 7.31 `stock_selector` 恢复配方新提交 `6cd6f5ae6110`）与 PR #1952 / #1679 是否合并或出现新评论/新提交**，并留意官方 X-H2S 固件页是否越过 Ver.7.31；不下载、不构建、不运行模拟器，不平移任何外部地址、补丁或卡文件，不改变 G1/G2/G3 FAIL 与 G4 BLOCKED 门禁，真机 X-H2S 始终 `NOT TESTED`。
> **docs/363 N1–N3 补充限制（2026-12-31）**：公开 CLI `plan()` 将 `xh2s-730/731` 的 `sd-card-start` 钉为 `Stage::BootRom` 拒绝；PR #1961 的 7.31 模拟器结果系绕过 `plan()` 的 Python API `Board.from_inputs` 且因无 X-H2S boot ROM 而使用 X100VI boot ROM，仅说明 loader 与 7.31 更新在模拟器中协同，不说明 X-H2S 自身 boot ROM，未上机；不可平移地址/补丁/DAT、真机 NOT TESTED。
