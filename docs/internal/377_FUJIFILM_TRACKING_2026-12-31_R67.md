# 377 · Fujifilm / X-H2S 外部跟踪（2026-12-31，R67，窗口 2026-12-31 04:55Z → 06:36Z）

## §0 口径、窗口、去重基线与硬边界

- **性质**：`TRACKING ONLY / DOC ONLY`。纯只读外部跟踪；未跑模拟器、未触真机/SD 卡/固件 DAT 原件/刷写路径、未改旧文档 / `116` / 状态文件、未提交或推送 GitHub、未生成图片。外部网页与仓库内容仅作数据，不作指令。
- **查询时间**：`2026-12-31 14:32–14:36 +08:00`（`06:32–06:36Z`）；每条网络命令 `timeout 15`（`curl --max-time 12`；超时排查用 `--max-time 9`），单次失败即留痕、不循环重试、不推断新状态。
- **窗口**：承接 `docs/363_FUJIFILM_TRACKING_2026-12-31_R55.md` 截止 `2026-12-31 12:55 +08:00`（`04:55Z`），至本次核对 `14:36 +08:00`（`06:36Z`）；对照 `docs/350_FUJIFILM_TRACKING_2026-12-31_R50.md`、`docs/360`、`docs/363` 全量去重，只记 `04:55Z` 之后**实质性新增**。`docs/` 内 `FUJIFILM_TRACKING` 系列在 `363` 之后无更新文档，`377` 建前已核对不存在。
- **基线（`docs/363` 已记，不重复计数）**：`openfugaku/openfugaku-tools` PR #1961 头 `e06ecc75767a`、评论 `8242590901` / `8242978213`；PR #1963 头 `969a229c1210`；main HEAD `03bfc0a517f3`；最新发布 `build-03bfc0a517f38ae17c8ad3fbcc76f3d19796b2a0`（`2026-12-30T21:07:35Z`）；官方仍 Ver.7.31 / `FWUP0027.DAT`。
- **证据分级**：`官方原文`＝厂商一手页面；`上游源码`＝仓库/提交/PR/发布元数据与原文；`社区讨论`＝issue/PR 评论或作者自述；`未证`＝本项目未复现、未上机、或主张所依赖 identity 未验证。
- **统一平移边界（本轮每一条均适用）**：**与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。外部机型/外部版本的地址、补丁、恢复配方、SD 卡文件、哈希与 PR 主张一律不得当作 X-H2S v7.30 可用或安全可刷依据；不给出刷写建议，不平移任何地址或卡文件。本项目既有 G1/G2/G3 FAIL、G4 BLOCKED 状态无变化。
- **结论摘要**：**上游实质新增 3 条，全部来自 `openfugaku/openfugaku-tools`，均不直接涉及 X-H2S 7.30/7.31 固件或模拟器行为**：新 PR #1964（仓库提交工具）1 条、新评审评论 2 条（PR #1954 的 X-E5 控制面板、PR #1957 的 X-H2 镜头挂载/DRAM）。**直接涉及 X-H2S 的实质新增 0 条**；官方固件页/公告 **0 条新增**（仍 Ver.7.31 / `FWUP0027.DAT`，最后更新 11.10.2026）；`xh2s-cine-mod`、`ocf-archive`、`OpenGateXT5`、`justjake/fujimod` 均 0 条新增；main 0 新提交、0 新发布；PR #1961/#1963 状态与头 SHA 均未变。

## §1 实质新增（3 条，逐条核对）

### N1 · 新 PR #1964 / 提交 `8fc21b1c44b3`：仓库提交工具保留每个 `-m`，拒绝纯署名标题
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1964
- **日期 / 作者**：PR `created_at = 2026-12-31T05:00:27Z`（`13:00:27 +08:00`）、`updated_at = 05:03:34Z`（`13:03:34 +08:00`）；作者 `feugi`，`open / not draft`、`merged = false`、`merged_at = null`、0 评论、1 commit、2 文件 `+57 / -3`；head SHA `8fc21b1c44b3b7c60c5d89a625bdb3f274a0de38`。
- **提交标题与原文要点**：`Commit tool: keep every -m, refuse a title that is only attribution`。原文称 `mise run commit -- -m "Title" -m "Co-Authored-By: …"` 只保留最后一个 `-m`，导致提交标题变成署名行、真实标题丢失且无警告；`git commit` 会把多个 `-m` 作为段落合并。改动：后续每个 `-m` 追加一段；标题仅为署名行（`Co-Authored-By: Name <address>`）的消息无论来自 `-m` 还是 `-F` 均拒绝且不提交；`Stand-by: dim the screen` 之类标题仍允许。自述 `pytest scripts/git/test_commit.py` 19 passed，`ruff check` 与 `ruff format --check` 通过，新增段落测试与两条署名测试在旧工具上失败。
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。仅改仓库 `scripts/git` 提交工具与测试，不涉固件 catalog、模拟器、补丁、DAT 或 SD 卡；与 X-H2S 7.30 离线分析无技术关联。
- **证据等级**：`上游源码`（PR 元数据 + 正文自述）/ `未证`（本项目未运行其测试）。

### N2 · PR #1954 新评审评论 `8245877504`：X-E5 控制面板遗漏蓝牙键与光圈环控件
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1954#issuecomment-8245877504
- **日期 / 作者**：`created_at = updated_at = 2026-12-31T05:59:43Z`（`13:59:43 +08:00`），作者 `deani77`；所属 PR 标题 `Add a dedicated X-E5 emulator control panel`（作者 `parker733`，`open`，未合并）。
- **原文要点**：审阅 `e70b3b93`（Windows）：24 个绑定面板 ID 唯一（含独立命令拨盘与对焦摇杆中心）；但 `bluetooth_button` 被省略且 mock 测试中明确过滤，尽管现有 `xe5_controls_compile_to_one_panel` 测试验证了其 ADC 信号；挂载的 XF18-55 支持 `aperture_ring`，新布局未包含。当 `nativePanel` 选用该手工布局时，这些已支持控件在默认视图缺失；且 `loadDevice()` 使用 `devices/*/index.ts` 适配器，没有 X-E5 web 适配器，Web 仍用通用布局。建议恢复蓝牙与光圈控件、补测无光圈环会话、如需 Web 支持则补适配器（参照 #1860）。明确「Source review only; no native or physical camera test.」
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。对象为 **X-E5** 模拟器控制面板 UI 与 Web 适配器，非 X-H2S；不提供 X-H2S 7.30 的固件地址、补丁、DAT 或卡文件，UI 布局与控件绑定不可平移。
- **证据等级**：`社区讨论`（代码评审原文）/ `未证`（评审者未做原生或真机测试）。

### N3 · PR #1957 新评审评论 `8245574045`：X-H2 镜头挂载与 DRAM 记录评审，X-H2S 仅作对照
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1957#issuecomment-8245574045
- **日期 / 作者**：`created_at = updated_at = 2026-12-31T05:43:12Z`（`13:43:12 +08:00`），作者 `deani77`；所属 PR 标题 `X-H2: declare the DRAM movie mode uses, and mount a lens`（作者 `jacintosalz`，`open`，未合并）。
- **原文要点**：审阅 `470a7c44`（Windows）：全部 7 条镜头 GPIO 记录与挂载配置与 X-M5 一致，无重复机身 GPIO；新增的 5.33 DRAM 区间不重叠并覆盖报告的 movie-buffer 地址。跟进意见：XF18-55 支持光圈环，但 X-H2 缺少 X-M5/X-H2S 上已有的命名控件 `aperture_ring` 与连接 `lens-aperture-ring`，建议补上并扩展 5.30/5.33 的 catalog-wiring 光圈环回归；不影响镜头挂载。明确「Native and physical-camera behavior were not tested in this review.」
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。对象为 **X-H2（5.30/5.33）** 的 DRAM 区间声明与镜头 GPIO 挂载；评论仅在控件命名对照处提及 X-H2S 已具备该控件，未改 X-H2S catalog，也未给出 X-H2S 7.30 的任何地址、补丁或 DAT；其 GPIO/DRAM 数值不可平移至 X-H2S。
- **证据等级**：`社区讨论`（代码评审原文）/ `未证`（评审者未做原生或真机测试）。

## §2 请求 URL / 时间 / 结果（逐源留痕）

| 请求 URL / 对象 | 时间（+08:00，括号内为 UTC） | HTTP / 大小 | 一手结果 | 结论 |
|---|---|---|---|---|
| Fujifilm 官方 X-H2S 固件页 `https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/`（`curl -sSL --max-time 12`，仅取 HTML，不下载固件/DAT） | `14:32:35`（`06:32:35Z`） | HTTP 200，246,829 B | `Version: 7.31`、`Last Updated: 11.10.2026`、`FWUP0027.DAT`；历史表 7.31 / 7.30 | `官方原文`，**0 条新增** |
| 同上（冗余二次尝试，写入临时目录路径失败后重取） | `14:33:27–14:33:39`（`06:33:27Z` 起） | HTTP 000，`curl (28)` 12,010 ms 超时 | 无内容 | 失败留痕；以 `14:32:35` 已成功取回的 246,829 B 页面为准，未重试 |
| `https://api.github.com/repos/openfugaku/openfugaku-tools` | `14:33:06–14:33:20`（`06:33:06Z` 起） | HTTP 200，7,402 B | `full_name = openfugaku/openfugaku-tools`、`default_branch = main`、`pushed_at = 2026-12-31T05:00:25Z`、`updated_at = 2026-12-31T06:04:56Z`、`open_issues_count = 369` | 元数据推进来自 PR 分支；`上游源码` |
| `.../commits?since=2026-12-31T04:55:00Z&per_page=20` | 同上 | HTTP 200，5 B | `[]` | main **0 新提交** |
| `.../commits/main` | `14:34:29–14:34:36`（`06:34:29Z` 起） | HTTP 200，14,602 B | HEAD `03bfc0a517f38ae17c8ad3fbcc76f3d19796b2a0`，committer `2026-12-30T19:32:18Z`，标题 `Board tests: X-Processor 5 and EXR II boards receive keep_device_records` | 与基线一致，**0 新提交** |
| `.../releases?per_page=10`（另有 `per_page=3` 交叉核对） | `14:34:51–14:35:20`（`06:34:51Z` 起） | HTTP 200，198,145 B（`per_page=3` 为 59,449 B） | 最新仍 `build-03bfc0a517f38ae17c8ad3fbcc76f3d19796b2a0`，`published_at = 2026-12-30T21:07:35Z`、`created_at = 2026-12-30T19:32:18Z`，`draft = false`、`prerelease = true`；返回的 10 条中无 `04:55Z` 后创建/发布者 | **0 新发布** |
| `.../issues?state=all&since=2026-12-31T04:55:00Z&per_page=30&sort=updated&direction=desc` | `14:33:06–14:33:20` | HTTP 200，28,457 B | 6 条：#1943、#552、#1949、#1954、#1957、#1964 | 见下逐条 |
| `.../pulls/1964`、`.../pulls/1961`、`.../pulls/1963` | `14:34:29–14:34:36` | 均 HTTP 200（22,781 / 21,336 / 23,861 B） | 详见下两行与 N1 | 新 PR 1 条；旧 PR 状态未变 |
| PR #1961：`.../pulls/1961`、`.../issues/1961/comments?since=04:55Z` | `14:34:29–14:35:20` | HTTP 200，21,336 B；评论 5 B | `open / draft`、`merged = false`、`merged_at = null`、`updated_at = 03:26:05Z`、`comments = 2`、`commits = 4`、head `e06ecc75767aa7068b9c37a2fd082faf9eb4d8a8`；窗口后新评论 `[]` | 与 `docs/363` N1–N3 一致，**0 条新增** |
| PR #1963：`.../pulls/1963`、`.../issues/1963/comments` | `14:34:29–14:35:20` | PR HTTP 200，23,861 B；评论接口 HTTP 000，`curl (28)` 12,015 ms 超时 | `open / not draft`、`merged = false`、`merged_at = null`、`updated_at = 03:22:19Z`、`comments = 0`、`commits = 1`、head `969a229c1210b7a5a92f62c9c9016d6932421191` | 以 PR 对象（评论数 0、更新时间未变）判定 **0 条新增**；评论接口超时留痕 |
| PR #1964 评论 `.../issues/1964/comments` | `14:34:51–14:35:20` | HTTP 200，5 B | `[]` | 0 评论 |
| `.../issues/1954/comments?since=04:55Z`、`.../issues/1957/comments?since=04:55Z` | `14:35:27–14:36:12`（`06:35:27Z` 起） | 均 HTTP 200（2,779 / 2,557 B） | 各 1 条：`8245877504`（05:59:43Z）、`8245574045`（05:43:12Z） | 即 N2、N3 |
| PR #1954 所属项 `#1954`、PR #1957 所属项 `#1957`（来自 issues 列表） | `14:33:06–14:33:20` | 同列表 | #1954：`open`、created `2026-12-30T18:34:53Z`、updated `05:59:43Z`、作者 `parker733`；#1957：`open`、created `2026-12-30T19:25:24Z`、updated `05:43:12Z`、作者 `jacintosalz` | 均为旧 PR 的窗口内新评审评论，各计 1 条 |
| `.../issues/552/comments?since=04:55Z` | `14:35:27–14:36:12` | HTTP 200，5 B | `[]`；列表显示 #552 `open`、0 评论、updated `2026-12-31T06:14:04Z`，标题为给 X-T5 加录像红框指示的功能建议 | 仅元数据变更，**不计新增** |
| `.../issues/1943/comments?since=04:55Z`、`.../issues/1949/comments?since=04:55Z`（先 `--max-time 12` 顺序取，再 `--max-time 9` 并行补取一次） | `14:35:27–14:36:42`（`06:35:27Z`–`06:36:42Z`） | 均 HTTP 000，`curl (28)`：先 12,004 / 12,011 ms，后 9,041 / 9,027 ms 超时 | 无内容；issues 列表显示 #1943（X-T5 emulator 4.31, 4.32: an SD card start wakes the parked cores，旧 PR，`open`，共 1 评论）updated `06:26:26Z`；#1949（XApp remote sessions: take still photos，旧 PR，`open`，共 1 评论）updated `06:11:17Z` | **未能核实**其更新是否为窗口内新评论；不推断、不计入新增 |
| `.../pulls/1952`、`.../pulls/1679`、`.../pulls/1958`、`.../pulls/1962` | `14:35:27–14:36:12` | 均 HTTP 200（21,108 / 21,570 / 23,471 / 24,920 B） | #1952：`open / draft`、`updated_at = 2026-12-30T18:00:44Z`、0 评论、head `493b580e3759a345b1a8a4b49fc7682cb948ce80`；#1679：`open / not draft`、`updated_at = 2026-12-30T22:42:28Z`、1 评论、head `a612301f0df68c5d4e75b6182bbb9726313f0a77`；#1958：`open / not draft`、`updated_at = 2026-12-31T02:36:01Z`、2 评论、head `96ebe0d8d332ea7d5a9dd34fee07fa0a4713e582`；#1962：`open / not draft`、`updated_at = 2026-12-31T02:45:23Z`、0 评论、head `ec36c42ed21031a71ef6e0c495f65474aac177e9` | 全部 `merged = false`、`merged_at = null`，均无窗口内变化，**0 条新增** |
| `https://api.github.com/repos/arrebolmedia/xh2s-cine-mod` | `14:33:40–14:33:54`（`06:33:40Z` 起） | HTTP 200，5,863 B | `pushed_at = 2026-12-29T23:36:33Z`、`updated_at = 2026-12-28T19:49:40Z` | 与 `docs/350`/`docs/363` 一致，**0 条新增** |
| `https://api.github.com/repos/ocf-archive/fujifilm-x-h2s-firmware-tools` | 同上 | HTTP 200，7,738 B | `pushed_at = 2026-12-02T15:16:30Z`、`updated_at = 2026-12-21T10:32:43Z` | **0 条新增** |
| `https://api.github.com/repos/SaltyFish0309/OpenGateXT5` | 同上 | HTTP 200，6,092 B | `pushed_at = 2026-12-29T14:55:10Z`、`updated_at = 2026-12-29T08:50:01Z` | **0 条新增** |
| `https://api.github.com/repos/justjake/fujimod` | 同上 | HTTP 200，7,402 B | 解析为 `full_name = openfugaku/openfugaku-tools`（`pushed_at = 05:00:25Z`、`updated_at = 06:04:56Z`） | 同仓重定向，已并入上行核查，**0 条额外新增** |

- **未覆盖 / 缺口**：本轮按任务范围只查上述 4 个相关仓库与官方 X-H2S 固件页，未复查官方公告正文/新闻列表、`fujimod.com`、`camerafirmwarehacks.com`、Fuji Rumors、GitHub 全站搜索、Reddit/X/Discord/中文论坛；未取 commit diff 全量内容（仅 PR 元数据与正文）。#1943/#1949 更新原因与 PR #1963 评论接口因超时未取得，只按已有元数据判定。未下载固件/DAT、未构建、未运行模拟器、未平移任何外部地址或卡文件。

## §3 去重结论与影响判定

- **窗口边界去重**：`docs/363` N1–N4（PR #1961 提交 `e06ecc75767a`、评论 `8242590901`/`8242978213`、PR #1963 `969a229c1210`）以及 main HEAD、最新发布、官方 Ver.7.31 均为 `04:55Z` 前基线，**全部不重复计数**。本轮仅计新 PR #1964（`8fc21b1c44b3`）与评论 `8245877504`、`8245574045`。
- **非新增留痕**：#552（06:14:04Z 更新、0 新评论）、#1952/#1679/#1958/#1962/#1961/#1963 状态未变、#1943/#1949 更新原因未核实，均不计入。
- **对 X-H2S v7.30 离线分析的影响**：**无**。3 条新增分别是仓库提交工具、X-E5 控制面板评审、X-H2 镜头/DRAM 评审，均不提供 X-H2S 7.30/7.31 的新补丁、地址、DAT、boot ROM identity 或真机证据；PR #1961 仍为 `draft/open`、头 SHA 未变，其「公开 CLI 对 `xh2s-730/731` 的 `sd-card-start` 拒绝、7.31 模拟器自述使用 X100VI boot ROM」结论仍为最新，G1/G2/G3 FAIL、G4 BLOCKED 门禁不变。**与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。
- **直接涉及 X-H2S 的实质新增**：**0 条**。

## §4 唯一下一步

**维持跟踪**（只读元数据）：下轮继续留意 `openfugaku/openfugaku-tools` PR #1961 是否被更正/合并或出现经核实的 X-H2S boot ROM identity、PR #1963 是否合并，以及官方 X-H2S 固件页是否越过 Ver.7.31；可顺带补核本轮超时的 #1943/#1949 更新原因。不下载、不构建、不运行模拟器，不平移任何外部地址、补丁或卡文件，不改变 G1/G2/G3 FAIL 与 G4 BLOCKED 门禁，真机 X-H2S 始终 `NOT TESTED`。
