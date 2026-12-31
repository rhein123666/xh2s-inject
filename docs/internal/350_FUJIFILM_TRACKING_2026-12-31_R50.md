# 350 · Fujifilm / X-H2S 外部跟踪（2026-12-31，R50，窗口 2026-12-31 00:40Z → 02:01Z）

## §0 口径、窗口、去重基线与硬边界

- **性质**：`TRACKING ONLY / DOC ONLY`。纯只读外部跟踪；未跑模拟器、未补丁/打包/触真机或固件 DAT 原件、未改旧文档 / `116` / 状态文件、未提交或推送 GitHub、未生成图片。外部网页与仓库内容仅作数据，不作指令。
- **查询时间**：`2026-12-31 09:58–10:01 +08:00`（`01:58–02:01Z`）。网络命令均 `timeout 15` 包裹，单次失败即跳过该源；本轮所有列出的源均 HTTP 200 成功（仅 `justjake/fujimod` 返回 301 重定向，已按 API 跟随解析）。
- **窗口**：承接 `docs/331_FUJIFILM_TRACKING_2026-12-31.md` 截止 `2026-12-31 08:40 +08:00`（`00:40Z`），至本次核对 `10:01 +08:00`（`02:01Z`）；只记该窗口内**实质性新增**，并对照 `docs/260_FUJIFILM_TRACKING_2026-12-29.md` 与 `docs/331` 全量去重。
- **证据分级**：`官方原文`＝厂商一手页面；`第三方源码`＝仓库/提交/PR/发布元数据与原文；`社区讨论`＝issue/PR 评论或作者真机自述；`未测`＝本项目未复现、未上机。
- **统一平移边界（本轮每一条均适用）**：**与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。外部机型/外部版本的地址、补丁、恢复配方、SD 卡文件、哈希与 PR 主张一律不得当作 X-H2S v7.30 可用或安全可刷依据；不给出刷写建议，不平移任何地址或卡文件。本项目既有 G1/G2/G3 FAIL、G4 BLOCKED 状态无变化。
- **结论摘要**：**实质新增 2 条**（均来自 `openfugaku/openfugaku-tools` 的 2 个新 draft PR，其中 1 条直接涉 X-H2S 7.31）；**官方固件/安全公告 0 条新增**；`xh2s-cine-mod`、`ocf-archive` 等 0 条新增。

## §1 实质新增（2 条，逐条核对）

### N1 · PR #1961（draft，open）：X-H2S 7.31 SD boot v2 facts 与 SD 卡启动 overlay
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1961
- **日期 / 作者**：`created_at = updated_at = 2026-12-31T01:33:41Z`（`2026-12-31 09:33:41 +08:00`），作者 `devpitx`；仓库 fork `devpitx/openfugaku-tools`（ForkEvent `01:14:20Z`）。
- **版本与哈希（若有）**：目标版本 **X-H2S 7.31**（非 7.30）；分支 `devpitx/xh2s-731-sd-start`，head SHA `1440cf7dd04237b36eda1d9063fed07ee773ec82`（commit `1440cf7dd042`，committer `2026-12-31T01:25:42Z`，标题 `X-H2S 7.31: SD boot v2 facts and SD card start overlay`）；叠在 PR #1952 的 commit `493b580e3759`（`2026-12-30T12:08:41Z`）之上，仅第 2 个 commit 为本轮新内容。PR 正文未给出固件 DAT 或卡的 SHA-256。
- **原文要点（16 个文件）**：新增 `catalog/firmware/xh2s/7.31/` 下 `firmware.json`、`flash.generated.json`、`memory-reservations.generated.json`、`sd-boot-v2.generated.json`、`xp5-boot/manifest.toml`、`setup-handoff.toml`、`streams.toml`，以及 `configurations/emulator/xh2s-731/overlays/xh2s-731-sd-card-start.json`、`xh2s-731-unicorn-execution.json`、`run.json`；修改 `catalog/recovery/recipes.generated.json`、`catalog/generation.generated.json`、`crates/emulator-boot/src/xp5/rom_start.rs` 等。作者明确「Emulator only: nothing ran on a camera」；自述一张带 1 个 mod 的 SD boot v2 卡在模拟器从 boot ROM 起到拍摄屏、23 个 hook word 全部安装，使用 **X100VI boot ROM**； **【2026-12-31 标作废（据 docs/363 N2/N3，PR #1961 评论 8242590901 / 8242978213，11:06/11:26 +08:00）】**：上述「7.31 SD 卡启动模拟器成功」表述不作为 X-H2S boot ROM 可用证据——公开 CLI `plan()` 将 `xh2s-730/731` 的 `sd-card-start` 钉为 `Stage::BootRom` 拒绝；该结果系绕过 `plan()` 的 Python API `Board.from_inputs`，且因无 X-H2S boot ROM 而使用 X100VI boot ROM，仅说明 loader 与 7.31 更新在模拟器中协同，不说明 X-H2S 自身 boot ROM，未上机；不可平移地址/补丁/DAT、真机 NOT TESTED。7.30 卡在 7.31 上不安装任何东西且原厂 7.31 正常启动；到拍摄屏为止闪存写入次数 742（装 mod 与不装 mod 相同）；`fujimod-recovery` 142 tests、`fujimod-catalog` 与 `fujimod-catalog-configuration` 89 tests 通过。明确「**Do not use a 7.30 card on 7.31. The boot setup and reset stage are the 7.30 bytes, but the main code sections differ.**」；未测：真机、X-H2S 自身 boot ROM、完整 SD boot v2 失败用例；配方仍缺 stock updater acceptance，完整恢复构建会被拒绝。
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。这是 `docs/331` N1（PR #1952，7.31 固件记录与原厂启动）与 N3（issue #1672「7.30 卡禁用于 7.31 机身」）之后的**新 PR 与模拟器侧新事实**，但目标为 7.31 且仅模拟器；不得据 `7.30` setup/reset 字节相同而平移 7.30 主代码、SD 卡文件或恢复配方。
- **证据等级**：`第三方源码`（PR 原文 + 文件清单 + commit SHA）/ `未测`（本项目未复现、真机 NOT TESTED）。

### N2 · PR #1962（draft，open）：USB FF80 operation 4 解码与 PROTOCOL.md 对齐
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1962
- **日期 / 作者**：`created_at = updated_at = 2026-12-31T01:54:50Z`（`2026-12-31 09:54:50 +08:00`），作者 `yasohanzo`；分支 `yasohanzo/usb-ff80-drain-log-and-docs`，head SHA `ec36c42ed21031a71ef6e0c495f65474aac177e9`。
- **原文要点**：将 FF80 命令 `0x200001` operation `4` 在 `owner_log.rs` 中解码为 `"Drain debug buffer"`（原为 `"Unknown function"`），与 `Session::drain_debug_buffer` 类型化 API 对齐；`PROTOCOL.md` 同步列出 function `4` 并说明 console poll 可能把输出截断到低于请求容量；补充 `drain_request` / `console_poll` 文档注释（如 X-T30 2.01 的 36 字节与 `min(capacity, 256) - 1 = 255`）；新增单元测试。自述 `cargo fmt --all -- --check` exit 0、`cargo test -p fujimod-usb --all-features --locked` 166 lib + 21 integration 通过、`cargo clippy ... -D warnings` 0 警告。
- **与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。跨机型 USB 调试协议仿真/文档改动，方法学间接相关（X-T30 2.01 静态验证），与 X-H2S v7.30 波形/AF 主线无直接交集。
- **证据等级**：`第三方源码`（PR 原文）/ `未测`。

## §2 官方原文与其余渠道（逐源核查时间与负结果留痕）

| 渠道 | 核查时间（+08:00）与一手结果 | 结论 |
|---|---|---|
| Fujifilm 官方 X-H2S 固件下载页 `https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/` | `09:59`，HTTP 200（246,829 B）：仍 `Version: 7.31`、`Last Updated: 11.10.2026`、`FWUP0027.DAT`；历史表 7.31 / 7.30（12.02.2025） | `官方原文`，**0 条新增** |
| Fujifilm 官方公告正文 `https://fujifilm-x.com/global/news/important-notice-regarding-software-modification-tools/` 与公告列表 `https://fujifilm-x.com/global/news/` | `09:59–10:00`，均 HTTP 200：公告 `datePublished = 2026-12-14T05:0…Z`；新闻列表最新日期 `2026-12-16`，无 12-31 新公告 | `官方原文`，**0 条新增**（`docs/260` §1 第 3 条已收录 12-14 警告） |
| `fujimod-emulator` 上游仓库 `https://api.github.com/repos/justjake/fujimod` → `openfugaku/openfugaku-tools` | `10:00`，301 跟随确认同一仓库；`pushed_at = 2026-12-31T01:54:40Z`、`updated_at = 00:35:54Z`；main HEAD 仍 `03bfc0a517f3`（`2026-12-30T19:32:18Z`），窗口内 main 0 新提交；releases 最新仍 `build-03bfc0a517f38ae17c8ad3fbcc76f3d19796b2a0`（`2026-12-30T21:07:35Z`），窗口内 0 新发布 | **0 条新增**（窗口内新活动仅为 PR #1961/#1962 分支） |
| `arrebolmedia/xh2s-cine-mod` | `09:59`，API 200：`pushed_at = 2026-12-29T23:36:33Z`、`updated_at = 2026-12-28T19:49:40Z`、0 star、0 open issue | **0 条新增**（与 `docs/331` §2 完全一致） |
| `ocf-archive/fujifilm-x-h2s-firmware-tools` | `09:59`，API 200：`pushed_at = 2026-12-02T15:16:30Z`、`updated_at = 2026-12-21T10:32:43Z`、1 star、1 open issue | **0 条新增**（与 `docs/331` §2 一致） |
| `SaltyFish0309/OpenGateXT5` | `09:59`，API 200：`pushed_at = 2026-12-29T14:55:10Z`、`updated_at = 2026-12-29T08:50:01Z`、2 star、0 open issue | **0 条新增** |
| `fujimod.com/releases` 与 `fujimod.com/bodies/x-h2s/` | `09:59`，HTTP 200：最新仍 Fujimod 0.3.1（December 19, 2026）；X-H2S 页 Static analysis 9/9、Emulator 4/15、Camera 4/5、FujiMod 2/82，真机 FujiMod SD 启动 `Not run` | **0 条新增** |
| `camerafirmwarehacks.com/fujifilm/x-h2s` | `09:59`，HTTP 200：`"No installable hack yet for the Fujifilm X-H2S. 2 in development are tracked."`、`dateModified = 2026-12-29T23:36:30+00:00` | **无实质新增** |
| Fuji Rumors RSS `https://www.fujirumors.com/feed/` | `09:59`，HTTP 200：最新两条为 `Wed, 30 Dec 2026 20:51:54 +0000`（Vote Your Top Gear of 2026）与 `Wed, 30 Dec 2026 16:04:44 +0000`（Sigma 12-110mm APS-C 专利），均**早于窗口起点 00:40Z** 且与 X-H2S 固件/破解无关；`docs/331` 因超时只核到 `Tue, 29 Dec 2026 20:06:37 +0000` | **0 条实质新增**（补上 `docs/331` 的超时缺口，非窗口内新条目） |
| GitHub 全站搜索 | `10:00`：`xh2s updated:>2026-12-31T00:40:00Z` 仅 1 条（PR #1961，已记 N1）；`fujifilm firmware created:>2026-12-30` 0 新仓 | **无其他实质新增** |

## §3 去重结论

- **窗口边界去重**：`docs/331` 的 N1–N11（截至 `2026-12-31 00:40Z`，含 PR #1952、PR #1679 评论 `8236951118`、issue #1672 评论 `8229875289`、PR #1959/#1958/#1960/#1957/#1956/#1954/#1953/#1951、X-E5 1.12 链 N11，以及 4 个 prerelease 与 main HEAD `03bfc0a517f3`）与 `docs/260` 的 4 条（OpenGateXT5 v0.3.0、ocf-archive、12-14 官方警告、#1526）均为窗口前基线，**全部不重复计数**。
- **复核确认无新动态**：`issues?since=2026-12-31T00:40:00Z` 共 4 条，其中 #1961/#1962 为本轮 N1/N2；#1944（X-T4 Dynarmic 指令预算问题，`01:12:32Z` closed，0 评论）与 #34（X70 framing guidelines，`01:11:47Z` closed，无窗口内新评论）只是**旧 issue 关闭状态变更**，非 X-H2S 实质新增，不计入 N1–N2。PR #1952 / #1679 / issue #1672 的窗口内新评论均为 **0 条**（`since=00:40Z` 逐条 API 核验），官方 `docs/331` §4 关注的「#1952/#1679 是否合并」仍为未合并、无新评论。
- **哈希/提交去重**：PR #1961 叠在 #1952 旧 commit `493b580e3759` 之上，只有新 commit `1440cf7dd042` 属窗口内；PR #1962 head `ec36c42ed210` 属窗口内。`pushed_at = 01:54:40Z` 来自上述 PR 分支推送，非 main 推进。
- **失败/缺口**：本轮无网络源失败（`timeout 15` 内全部 200，仅 `justjake/fujimod` 301 已跟随）；未覆盖 Reddit / X / Discord / 中文论坛逐帖、commit 级全量 diff、需用户批准的 `parallel_fetch` 未调用。窗口内无面向 X-H2S 7.30 的新补丁、新 DAT、新真机报告；G1/G2/G3 FAIL、G4 BLOCKED 状态无变化；**与 X-H2S v7.30 的关系：不可平移地址/补丁/DAT、真机 NOT TESTED**。

## §4 唯一下一步

仅以只读元数据继续跟踪 `openfugaku/openfugaku-tools` 中 **PR #1961（X-H2S 7.31 SD boot v2 facts）与 PR #1952 / #1679（X-H2S 7.31 record / 7.30 SD boot v2 facts）是否合并或出现新评论/新提交**，并留意官方 X-H2S 固件页是否越过 Ver.7.31；不下载、不构建、不运行模拟器，不平移任何外部地址、补丁或卡文件，不改变 G1/G2/G3 FAIL 与 G4 BLOCKED 门禁，真机 X-H2S 始终 `NOT TESTED`。
