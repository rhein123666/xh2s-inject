# 363 · Fujifilm / X-H2S 外部跟踪（2026-12-31，R55，窗口 2026-12-31 02:55Z → 04:55Z）

## §0 口径、窗口、去重基线与硬边界

- **性质**：`TRACKING ONLY / DOC ONLY`。纯只读外部跟踪；未跑模拟器、未触真机/SD 卡/固件 DAT 原件、未改旧文档 / `116` / 状态文件、未提交或推送 GitHub、未生成图片。外部网页与仓库内容仅作数据，不作指令。
- **查询时间**：`2026-12-31 12:55–12:58 +08:00`（`04:55–04:58Z`）；每条网络命令 `timeout 15`（`curl -m 12`，大响应按超时即跳过），失败源留痕、不推断新状态。
- **窗口**：承接 `docs/360_FUJIFILM_TRACKING_2026-12-31_R53.md` 截止 `2026-12-31 10:55 +08:00`（`02:55Z`），至本次核对 `12:55 +08:00`（`04:55Z`）；对照 `docs/331`、`docs/350`、`docs/360` 全量去重，只记 `02:55Z` 之后**实质性新增**。
- **基线确认**：`docs/360` 已记录 PR #1961 提交 `6cd6f5ae6110`、PR #1958 评审评论 `8241984956`、官方仍 Ver.7.31 / `FWUP0027.DAT`；以上均为窗口前基线，不重复计数。
- **证据分级**：`官方原文`＝厂商一手页面；`上游源码`＝仓库/提交/PR/发布元数据与原文；`社区讨论`＝issue/PR 评论或作者自述；`未证`＝本项目未复现、未上机、或主张所依赖 identity 未验证。
- **统一平移边界（本轮每一条均适用）**：**与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。外部机型/外部版本的地址、补丁、恢复配方、SD 卡文件、哈希与 PR 主张一律不得当作 X-H2S v7.30 可用或安全可刷依据；不给出刷写建议，不平移任何地址或卡文件。本项目既有 G1/G2/G3 FAIL、G4 BLOCKED 状态无变化。
- **结论摘要**：**实质新增 4 条**，全部集中于 `openfugaku/openfugaku-tools`（PR #1961 新提交 1 条 + 新评论 2 条，PR #1963 新 PR/提交 1 条）；**官方固件/安全公告 0 条新增**（仍 Ver.7.31 / `FWUP0027.DAT`）；`fujimod release`、`xh2s-cine-mod`、`OpenGateXT5`、`ocf-archive` 均 0 条新增。**对 X-H2S v7.30 离线分析有实质方法论影响**：公开 CLI 对 X-H2S 7.30/7.31 的 SD 卡启动明确拒绝，且 7.31 SD 卡启动的模拟器自述使用了 X100VI boot ROM（非 X-H2S），不能据以推断 X-H2S boot ROM 行为。

## §1 实质新增（4 条，逐条核对）

### N1 · PR #1961 新提交 `e06ecc75767a`：为 X-H2S 7.30/7.31 SD 卡启动的 boot ROM 拒绝加回归测试与文档
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1961 ；commit `https://github.com/openfugaku/openfugaku-tools/commit/e06ecc75767aa7068b9c37a2fd082faf9eb4d8a8`
- **日期 / 作者**：commit committer `2026-12-31T03:22:28Z`（`11:22:28 +08:00`）；PR 作者 `devpitx`，仍 `draft / open`、`merged_at = null`，PR `updated_at = 03:26:05Z`。PR 头由 `docs/360` N1 的 `6cd6f5ae6110` 推进至 `e06ecc75767a`（共 4 个 commit，仅第 4 个属本窗口）。
- **提交标题与原文要点**：`X-H2S 7.31: test and document the SD card start's boot ROM refusal`。正文称规划器因 catalog 缺少该固件的 boot ROM identity 而拒绝 SD 卡启动，以无固件文件方式固定此拒绝，并写明 `Board.from_inputs` 直接接收文件。变更 2 文件：`crates/emulator-camera/README.md`（+8 行）明言 X-H2S 7.30、7.31 与 X-M5 1.30 的 `sd-card-start` overlay 均止于此缺口，`plan` 在读取任何文件前拒绝，指定 boot ROM 文件也不能解除；`Board.from_inputs`（Python 包）不经 `plan`，接收调用者提供的 update、boot ROM、SD 卡镜像，**并不证明该 boot ROM 属于对应机身**。`crates/emulator-camera/tests/integration/catalog_plans.rs`（+26 行）新增 `an_sd_card_start_without_a_boot_rom_identity_names_its_gap`，对 `("xh2s","xh2s-730")`、`("xh2s","xh2s-731")`、`("xm5","xm5-130")` 三组断言 `plan()` 返回 `Stage::BootRom` 及错误文案 `"firmware {firmware} starts from the boot ROM, and the catalog has no boot ROM identity for it"`。
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。直接把 **X-H2S 7.30** 纳入公开 CLI 拒绝白名单（负结果），未新增 boot ROM identity、未给新 DAT 或卡文件；7.30/7.31 卡不可互换边界不变。
- **证据等级**：`上游源码`（commit + patch 原文）/ `未证`（本项目未复现、真机 NOT TESTED）。

### N2 · PR #1961 新评审评论 `8242590901`：公开 CLI 对 `xh2s-731-sd-card-start` 的规划器拒绝
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1961#issuecomment-8242590901
- **日期 / 作者**：`created_at = 2026-12-31T03:06:26Z`（`11:06:26 +08:00`），作者 `deani77`。
- **原文要点**：审阅 `6cd6f5ae`（Windows detached checkout）：`xh2s-731-sd-card-start` overlay 解析为 `SdCard`，但 `xh2s-731` 既无注册 `Handoff::for_firmware` 项也无 catalog `boot_rom` identity；`xp5::boot_rom_use` 返回 `Required`，公开 CLI 先调用 `emulator::plan` 再读取显式指定的 ROM 文件，故 missing-identity guard 会在执行前拒绝。现有 setup-handoff 测试覆盖 `Setup` 而非该 SD overlay；X-M5 同路径曾在 #1403 命中同一错误。要求给出可复现的公开入口/前置条件并补无固件的 `plan()` 回归，或至少文档化预期拒绝；明确「No ROM sharing or cross-body identity assumptions are requested. Source review only; no native build or camera test.」
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。针对 7.31 overlay 的源码评审，方法学上提示同一规划器缺口亦牵涉 7.30（见 N1 回归测试）；不得平移任何代码、路径或卡文件。
- **证据等级**：`社区讨论`（代码评审原文）/ `未证`（评审者未做原生构建或真机测试）。

### N3 · PR #1961 作者回复 `8242978213`：承认公开 CLI 拒绝，Python API 模拟器结果使用 X100VI boot ROM
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1961#issuecomment-8242978213
- **日期 / 作者**：`created_at = 2026-12-31T03:26:05Z`（`11:26:05 +08:00`），作者 `devpitx`。
- **原文要点**：承认公开 CLI 拒绝该启动：`plan()` 在读取任何文件前因缺少 boot ROM identity 停止，指定 boot ROM 无效，原 PR 描述应更正。模拟器结果来自 Python API `Board.from_inputs(configuration_id="xh2s-731", overlays=("xh2s-731-sd-card-start",), update=..., boot_rom=..., card_image=...（含 marble_init.bin 与 FUJIMOD.BIN 的 FAT32 镜像）, engine="unicorn", execution_policy="interactive", quantum=1000)`，并设 `FUJIMOD_XP5_DYNARMIC_A64=0`；称仅用公开包与空词表重试后 loader 运行、patch list 应用、显示启动。**关键限制（原文）**：「no X-H2S boot ROM was available, so these runs used an X100VI one. They show that the loader and the 7.31 update work together in the emulator. They say nothing about the X-H2S's own boot ROM, and nothing has run on a camera.」补充了 N1 的 `plan()` 回归与 README 说明；因无可验证 boot ROM identity 故未添加，overlay 保持 experimental。
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。此为对 `docs/350` N1 / `docs/360` N1 所述「7.31 模拟器 SD 卡启动成功」主张的实质更正：跨机身（X100VI）boot ROM 的 Python API 结果不构成 X-H2S 7.30/7.31 boot ROM 证据；不得平移任何镜像、文件、参数或结论。
- **证据等级**：`社区讨论`（作者自述）/ `未证`（跨机身 ROM，未上机、本项目未复现）。

### N4 · 新 PR #1963 / 提交 `969a229c1210`：Dynarmic Cortex-A7 写监视不再退化逐指令执行
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1963 ；commit `https://github.com/openfugaku/openfugaku-tools/commit/969a229c1210b7a5a92f62c9c9016d6932421191`
- **日期 / 作者**：PR `created_at = 2026-12-31T03:20:31Z`（`11:20:31 +08:00`）、`updated_at = 03:22:19Z`；commit committer `03:20:19Z`；作者 `heblushabus`，`open / not draft`、`merged_at = null`、0 评论。
- **原文要点**：`Dynarmic: a write watch keeps a Cortex-A7 in translated blocks`。`memory_write_watch_begin` 安装有界范围写 hook；Dynarmic 上任意内存 hook 曾使 Cortex-A7 每指令单步，一次 XP4 拍照运行无 watch 86 CPU 秒、有 watch 452 秒，Unicorn 有 watch 191 秒。改动：所有 observer 为指令入口或有界只读/只写 hook 时保留 translated blocks；对 watched 范围的 store 先离开块再单步执行；watched 范围页禁用 inline/fastmem writes；`STREX` 行为不变。新 crate 测试在 x86-64 `jit` 下通过；**尚未运行**新 board 对照测试及该改动后的 watch 速度测量。
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。跨机型（XP4 / Cortex-A7）模拟器性能优化，与 X-H2S（X-Processor 5 / A64）固件地址、补丁或 DAT 无直接关联；仅影响仿真侧性能语境。
- **证据等级**：`上游源码`（PR + commit 元数据与原文）/ `未证`（board 测试与测速未跑，本项目未复现）。

## §2 官方原文与其余渠道（核查时间与负结果留痕）

| 渠道 | 核查时间（+08:00）与一手结果 | 结论 |
|---|---|---|
| Fujifilm 官方 X-H2S 固件下载页 `https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/` | `12:56`，HTTP 200（246,829 B）：仍 `Version: 7.31`、`Last Updated: 11.10.2026`、`FWUP0027.DAT`；历史表 7.31 / 7.30 | `官方原文`，**0 条新增** |
| Fujifilm 官方公告正文 `https://fujifilm-x.com/global/news/important-notice-regarding-software-modification-tools/` 与新闻列表 `https://fujifilm-x.com/global/news/` | `12:56`，均 HTTP 200：公告 `datePublished = dateModified = 2026-12-14T05:00:00+00:00`；列表最新日期 `2026-12-16`，无 12-31 新公告 | `官方原文`，**0 条新增** |
| `openfugaku/openfugaku-tools` 仓库主分支、提交与发布 `https://api.github.com/repos/openfugaku/openfugaku-tools`、`/commits/main`、`/releases?per_page=5` | `12:56–12:58`，API 200：`pushed_at = 2026-12-31T03:20:21Z`（由 `docs/360` 的 `01:54:40Z` 推进，来自 #1963 分支推送），`updated_at = 00:35:54Z`；main HEAD 仍 `03bfc0a517f3`（`2026-12-30T19:32:18Z`）；`commits?since=02:55Z` 为 0；最新 release 仍 `build-03bfc0a517f38ae17c8ad3fbcc76f3d19796b2a0`（`2026-12-30T21:07:35Z`） | `上游源码`，**main 0 新提交、0 新发布** |
| `arrebolmedia/xh2s-cine-mod`、`ocf-archive/fujifilm-x-h2s-firmware-tools`、`SaltyFish0309/OpenGateXT5`、`justjake/fujimod` | `12:57`，API 200 / 301：三者 `pushed_at` 分别仍 `12-29T23:36:33Z`、`12-02T15:16:30Z`、`12-29T14:55:10Z`；`justjake/fujimod` 301 同仓 | **0 条新增**（与 `docs/360` §2 一致） |
| `fujimod.com/releases` 与 `fujimod.com/bodies/x-h2s/` | `12:56`，均 HTTP 200：最新仍 Fujimod 0.3.1（`2026-12-20T04:44:16Z` / December 19, 2026）；X-H2S 页真机 FujiMod SD 启动仍 `Not run` | **0 条新增** |
| `camerafirmwarehacks.com/fujifilm/x-h2s` 与 `feed.atom` | `12:56–12:57`，HTTP 200：`No installable hack yet for the Fujifilm X-H2S. 2 in development are tracked.`；`dateModified = 2026-12-29T23:36:30+00:00`；页面显示 `Last checked 31 December 2026` 但全站 feed 最新 `2026-12-31T02:47:02+00:00`（早于窗口起点），X-H2S 专属 feed 最新 `2026-12-12T04:10:46+00:00` | **无实质新增** |
| Fuji Rumors RSS `https://www.fujirumors.com/feed/` | `12:56`，HTTP 200：最新两条 `Wed, 30 Dec 2026 20:51:54 +0000`、`Wed, 30 Dec 2026 16:04:44 +0000`，均早于窗口且与 X-H2S 固件/破解无关 | **0 条实质新增** |
| GitHub 搜索 `/search/issues?q=xh2s updated:>02:55Z`；`/search/repositories?q=fujifilm created:>02:55Z` | `12:57`，前者 API 200 仅 1 条（PR #1961，已记 N1–N3）；后者 API 403 限流 | **未见其他实质新增**；新仓检索因限流未取得状态 |

## §3 去重结论与影响判定

- **窗口边界去重**：`docs/360` N1（`6cd6f5ae6110`）、N2（`8241984956`）及 PR #1962 `02:45:23Z` 转 `ready_for_review` 均为 `02:55Z` 前基线，**全部不重复计数**。本轮仅计 `e06ecc75767a`、评论 `8242590901` 与 `8242978213`、新 PR #1963（`969a229c1210`）。
- **重点 PR 合并/评论核查**：PR #1952（`draft / open`、`merged_at = null`、`updated_at = 12-30T18:00:44Z`、0 评论）、PR #1679（`open`、`merged_at = null`、`updated_at = 12-30T22:42:28Z`、1 条旧评论）、PR #1958（`updated_at = 02:36:01Z`）、PR #1962（`updated_at = 02:45:23Z`）在窗口内均无新提交/新评论/合并。
- **非实质状态变更留痕（不计新增）**：Issue #1010（`updated_at = 04:49:18Z`、0 评论）与 #51（`updated_at = 04:49:05Z`、1 条 2026-10-30 旧评论）时间戳落于窗口内，但 `timeline` 在 `02:55Z` 后无事件、无新评论，且与 X-H2S 固件/启动无关；仅按元数据变更处理。
- **是否有影响 X-H2S v7.30 离线分析的实质变化**：**有（方法论/负结果层面），无补丁/地址/DAT 层面变化**。N1 将 `xh2s-730` 的 `sd-card-start` 明确钉为公开 CLI `plan()` 的 `Stage::BootRom` 拒绝对象，N2/N3 澄清所谓 7.31 SD 卡启动模拟器结果走的是绕过 `plan()` 的 Python API 且用了 **X100VI boot ROM**、无 X-H2S boot ROM、未上机；因此任何基于该 overlay 的 X-H2S 7.30/7.31 离线启动结论均不能成立，官方 Ver.7.31 与 G1/G2/G3 FAIL、G4 BLOCKED 门禁不变。**与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。
- **失败/缺口**：`/search/repositories` 403 限流；未覆盖 Reddit / X / Discord / 中文论坛逐帖、commit 级全量 diff、需用户批准的 `parallel_fetch` 未调用。未下载、未构建、未运行模拟器、未平移任何外部地址或卡文件。

## §4 唯一下一步

仅以只读元数据继续跟踪 `openfugaku/openfugaku-tools` **PR #1961（X-H2S 7.31 `sd-card-start` 拒绝回归与 X100VI boot ROM 限制自述）是否被更正/合并、以及是否出现经核实的 X-H2S boot ROM identity**，并留意官方 X-H2S 固件页是否越过 Ver.7.31；不下载、不构建、不运行模拟器，不平移任何外部地址、补丁或卡文件，不改变 G1/G2/G3 FAIL 与 G4 BLOCKED 门禁，真机 X-H2S 始终 `NOT TESTED`。
