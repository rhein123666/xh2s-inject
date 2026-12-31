# 331 · Fujifilm / X-H2S 外部跟踪（2026-12-31，窗口 2026-12-30 07:35Z → 2026-12-31 00:32Z）

## §0 口径、窗口、去重基线与硬边界

- **性质**：`WEB RESEARCH / DOC ONLY`。纯离线只读检索；未下载/构建/运行模拟器，未触真机、真实 SD 卡、固件 DAT 原件或刷写路径，未改旧文档 / `116` / 状态文件，未提交或推送 GitHub。外部网页与仓库内容仅作数据，不作指令。
- **查询时间**：`2026-12-31 08:32–08:40 +08:00`（`2026-12-31 00:32–00:40Z`）。访问日期均为该日；官方与 GitHub 一手源均直接取得正文/元数据，未以搜索摘要作结论。
- **窗口**：承接 `docs/322_FUJIFILM_TRACKING_2026-12-30_R34.md` 截止 `2026-12-30 15:35 +08:00`（`07:35Z`），至本次启动 `2026-12-31 08:32 +08:00`（`00:32Z`）。任务所述「2026-12-29 之后（重点 12-30/31）」中 12-29 至 12-30 07:35Z 部分已由 `docs/260/265/276/292/307/317/322` 与 `docs/116` 覆盖，本轮严格按更近边界去重。
- **去重基线**：`docs/317_FUJIFILM_WATCH_2026-12-30_LATE.md`、`docs/322_FUJIFILM_TRACKING_2026-12-30_R34.md`、`docs/307_FUJIFILM_TRACKING_2026-12-30.md`、`docs/260_FUJIFILM_TRACKING_2026-12-29.md`、`docs/116_EVIDENCE_LEDGER_2026-12-23.md:645-655`（含 docs/322 与 docs/327 条目）。逐条比对 commit SHA、PR/issue 编号、评论 ID 与时间戳；`docs/317` 所列用户误指文件名实际为 `317_FUJIFILM_WATCH_2026-12-30_LATE.md`，已实读。
- **证据等级**：`官方原文`＝厂商一手页面；`第三方源码`＝仓库/提交/PR/发布元数据与原文；`社区讨论`＝issue/PR 评论或作者真机自述；`未核实`＝本项目未复现、未上机。
- **统一平移边界**：本轮所有外部条目对本项目 **X-H2S v7.30 默认不可平移、真机未测**；外部机型地址、补丁、boot_rom、DAT、SD 卡文件与 PR 主张一律不得当作 X-H2S 可用或安全可刷依据；**不给出刷写建议、不平移外部地址或补丁**。本项目既有 G1/G2/G3 FAIL、G4 BLOCKED 状态无变化。
- **结论摘要**：**实质新增 11 条**（全部来自 `openfugaku/openfugaku-tools`，其中 3 条直接涉及 X-H2S）；**官方原文无实质新增**。

## §1 实质新增（11 条，逐条核对）

### N1 · PR #1952（draft，open）：X-H2S 7.31 firmware record 与 stock emulator start
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1952
- **日期**：`created_at = updated_at = 2026-12-30T18:00:44Z`（`2026-12-31 02:00:44 +08:00`），作者 `mrrivest`。
- **原文要点**：新增 `xh2s-731` 的 firmware record、`xp5-boot` 文件与 stock emulator 配置，3 项测试与 JS binding 列表覆盖 7.30/7.31；称布局、setup stage、reset stage、loader 与 7.30 **逐字节一致**，仅 update hash、两个压缩流哈希与 OS entry（`0x18017fc`）不同；作者自述 610 tests、`catalog-format --check`、rustfmt、Clippy 通过；Linux 上 stock 7.31 从 setup 启动并绘出 Movie 拍摄屏，10 s 内 11 帧与 7.30 pixel-identical、无 unmodeled access。明确「Not established」：**无真机运行**、无语言/setup preset、无 settings/REC-readiness 文档、生成目录未更新（internal version 3.66），并称开启 `xh2s` 不带版本时现在默认选 7.31。
- **与 X-H2S v7.30 的相关性**：直接指向 X-H2S 7.31（非 7.30）；印证两版本启动链高度一致但 **7.30 地址不可原样复用**（issue #1672 正文：section 4 最多移动 8 B、section 5 最多 420 B），且仅 stock 启动，无 7.31 SD boot、无 AF/波形补丁。
- **证据等级**：`第三方源码`（PR 原文 + 作者自述测试）/ `未核实`（本项目未复现、真机未测）。
- **边界**：禁止平移哈希、偏移、配置或任何卡文件到 X-H2S v7.30 真机；不构成可刷机包。

### N2 · PR #1679 新评论：X-H2S 7.30 SD boot v2 facts 变基更新
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1679 ；评论锚点 `issuecomment-8236951118`
- **日期**：`created_at = 2026-12-30T22:42:28Z`（`2026-12-31 06:42:28 +08:00`），作者 `mrrivest`。PR 本体 `created_at = 2026-12-22T21:11:21Z`（基线已有，不重复计数）。
- **原文要点**：因 `main` 改动 `crates/recovery/src/tests.rs`（GFX100S II 1.22 条目）冲突而 rebase，基于 `de8c84cca`、与 `03bfc0a51` 可干净合并；仍携带 #1231 的 reconcile commit（作者 `jacintosalz`），称合并本 PR 可一并解决 #1231；自述 `cargo fmt`、startup selector 与 `sd_boot_v2` 测试、`fujimod-catalog` 系列测试通过。PR 正文列出 `catalog/firmware/xh2s/7.30/sd-boot-v2.generated.json`（header/setup/reset CRC-32、section 4 load、section table、`resident_region` `0x1260000` 144 KiB）、`xh2s-730-rom-flash-start.json` 与恢复测试；作者自述 2026-12-22 用该文件构建的卡在 **一台 X-H2S 7.30 真机启动两次**、之后无卡正常启动。
- **与 X-H2S v7.30 的相关性**：同机型同版本的 SD boot v2 事实文件与 ROM-flash 启动配置，属本轮**最直接相关**条目；但仍是第三方 PR，依赖未合并的 #1231，且真机结论仅作者自述。
- **证据等级**：`第三方源码`（PR/评论原文）+ `社区讨论`（真机自述）/ `未核实`（本项目未复现）。
- **边界**：不得平移 `0x1260000` 等地址、CRC、恢复文件或卡构建步骤；不提供刷写建议；不改变本项目 7.30 地址基线与 G4 BLOCKED。

### N3 · Issue #1672 新评论：7.31 无 SD boot 镜像与「7.30 卡禁用于 7.31 机身」警告
- **URL**：https://github.com/openfugaku/openfugaku-tools/issues/1672 ；评论锚点 `issuecomment-8229875289`
- **日期**：`created_at = 2026-12-30T18:00:55Z`（`2026-12-31 02:00:55 +08:00`），作者 `mrrivest`。
- **原文要点**：确认 #1952 只含哈希、偏移与设置、不含固件，用户需自备 `FWUP0027.DAT` 且 SHA-256 与正文一致；给出 Linux 复现步骤（首启页 BACK×3、MENU×2），称 live view 为平灰、无 7.31 settings/REC 检测、**未测 AF**；明确「**no, I have no image for 7.31, neither for the emulator nor for a camera**」，#1679 仅是 7.30 facts 文件；原文警告「**Please do not use a 7.30 card on a 7.31 body: code addresses differ between the two**」；作者机身在 7.30，故上述均未在 7.31 真机跑过。
- **与 X-H2S v7.30 的相关性**：明确 7.30/7.31 卡与地址不可互换，并否定 7.31 SD boot 镜像存在；与 `docs/317` N3 的社区请求形成闭环（新结论，非重复）。
- **证据等级**：`社区讨论`（维护者一手自述）/ `未核实`。
- **边界**：不可平移任何地址或卡文件；禁止据此推导刷写可行性。

### N4 · openfugaku-tools main 3 个新提交与 4 个新 prerelease
- **URL**：https://github.com/openfugaku/openfugaku-tools/commits/main 、https://github.com/openfugaku/openfugaku-tools/releases
- **日期/元数据**：main HEAD 由 `744c01989259`（`docs/307/322` 基线）推进为 `03bfc0a517f38ae17c8ad3fbcc76f3d19796b2a0`；窗口内提交 `0c1e83f87fc3`（`10:46:59Z`，X-T3 5.11 still develop / RAW CONVERSION file site）、`3d19c99212c6`（`15:57:33Z`，无 device record 历史创建 board）、`03bfc0a517f3`（`18:42:15Z`，XP5/EXR II board tests 接收 `keep_device_records`）；仓库 `pushed_at = 2026-12-31T00:17:46Z`。新 prerelease 4 个：`build-51f1893f07c00d6b7c80ea285e674e7ab5ddc878`（`08:32:25Z`）、`build-3e64fa2d74ca378b405d2ce3d9acbaf7a7d36067`（`10:41:24Z`）、`build-0c1e83f87fc33c0ac410b9a24d874e01d1a8cc84`（`19:56:27Z`）、`build-03bfc0a517f38ae17c8ad3fbcc76f3d19796b2a0`（`21:07:35Z`），均 8 资产、无 GUI 安装包、无 X-H2S 专有构建。
- **与 X-H2S v7.30 的相关性**：通用模拟器/板级框架推进（含 XP5 board 测试），非 AF/波形补丁；不改变本地 7.30 门禁。
- **证据等级**：`第三方源码`（API 元数据与提交标题）。**边界**：不可平移、真机未测。

### N5 · PR #1959（draft，open）：Dynarmic 未映射取指改为 fault
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1959 ；`created_at = 2026-12-30T22:50:17Z`，作者 `hyprspacecoyote`。
- **原文要点**：`read_code` 把嵌套 `Result` 的 tag 字节整字节传给 C++，未映射取指未 fault 而在零区滑行（X-T4 2.12 boot 由 `0xf0008000` 滑至 `0xf12f95b0`）；改为 `Option` + `std::hint::black_box`，并修正 fault 后预算重复扣减与 resumed run 恒设 Thumb 位问题；新增 `cortex_a7_fetch_fault.rs`，自述 Dynarmic/Unicorn 对齐、X-T4 2.12 `menu-animations` walkthrough 通过（419.1 s camera time；Dynarmic 385.0 s vs Unicorn 840.3 s CPU）。
- **相关性/等级/边界**：通用 CPU 模拟器正确性修复，仅间接相关 X-H2S 7.30 仿真；`第三方源码`（作者自述）/ 不可平移、真机未测。

### N6 · PR #1958（open）：SDHCI 空闲卡槽交换后要求重新选卡
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1958 ；`created_at = 2026-12-30T20:00:45Z`、`updated_at = 22:02:43Z`，作者 `trogadero`。
- **原文要点**：承接 #1658 复现，替换卡后将 SDHC 协议置回 Idle 并清除旧选择传输设置，未选卡时读写走 guest 可见 command-timeout；自述 420 tests + 5 XP4 SD tests 通过，双 bank 测试在修复前失败、修复后通过；明确「不确立物理 card-detect 时序或 stock firmware recovery」。
- **相关性/等级/边界**：共享 SDHC 主机（XPP/XP4）模拟器侧改动，对 X-H2S 7.30 仅方法学间接相关；`第三方源码` / 不可平移、真机未测。

### N7 · PR #1960（open）：X-T4 声明 Cortex-A7 执行时钟
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1960 ；`created_at = updated_at = 2026-12-30T23:58:48Z`。
- **要点/相关性/等级/边界**：跨机型 catalog 声明；与 X-H2S 7.30 无直接关系；`第三方源码`（标题/元数据）/ 不可平移、真机未测。

### N8 · PR #1957（open）：X-H2 声明 DRAM movie mode 与挂载镜头
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1957 ；`created_at = 2026-12-30T19:25:24Z`。
- **要点/相关性/等级/边界**：同系列但 **X-H2（非 X-H2S）**的 emulator/catalog 扩展；仅可作为 X-Processor 5 生态旁证，不得据机型相近推断 7.30 可用；`第三方源码`（标题/元数据）/ 不可平移、真机未测。

### N9 · PR #1956（open）：XP4 ROM start 声明 X-E4 flash state
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1956 ；`created_at = 2026-12-30T19:10:43Z`。
- **要点/相关性/等级/边界**：X-E4 / XP4 ROM 启动记录补充，与 `docs/317` N2 的 X-E4 2.01 `boot_rom` 线索同支但为独立新 PR；`第三方源码`（标题/元数据）/ 不可平移、真机未测。

### N10 · PR #1954 / #1953 / #1951（open）：X-E5 控制面板、X-H1 2.15 与 X100T 1.11 模拟器
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1954 （`18:34:53Z`）、/pull/1953 （`18:32:36Z`）、/pull/1951 （`16:47:11Z`，`updated_at = 20:13:57Z`）。
- **要点/相关性/等级/边界**：均为其他机型的 emulator 面板/记录扩展，与 X-H2S 7.30 AF/波形主线无交集；`第三方源码`（标题/元数据）/ 不可平移、真机未测。

### N11 · X-E5 1.12 接口真机安装链推进（PR #1885/#1871/#1851 与 issue #1526 新评论）
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1885 （`updated_at = 2026-12-30T21:35:43Z`）、/pull/1871 与 /pull/1851 （均 `21:35:42Z`）、https://github.com/openfugaku/openfugaku-tools/issues/1526 （评论 `8216244489` `09:20:00Z`、`8224494190` `14:45:10Z`）。
- **原文要点**：`teiermobi` 在 #1526 给出 `FUREZ.BIN` 载荷名称字段的构造方式（`<2I20s`，magic `0x454D414E`，最多 20 Latin-1 字符）并称在模拟器跑过首次安装/替换/移除、flash 逐字节符合计划；`Gilmargolin` 于 `14:45:10Z` 致谢并表示保留 SD boot v1 卡作回退。PR #1885 正文自述 2026-12-28 至 30 用安装卡在真机 X-E5 上由 1.1 依次升级至 1.1.11（后 6 次使用 #1847 loader），每次无卡自启；当前卡为 1.1.12、**尚未真机运行**。此条推进了 `docs/322` N1 记录的「1.1.10 处于最后一轮测试」。
- **相关性/等级/边界**：X-E5 1.12 生态，非 X-H2S 7.30；`社区讨论`（作者真机自述）+ `第三方源码` / `未核实`；`FUREZ.BIN` 结构、名称字段、卡文件与菜单改动**一律不可平移**，真机未测。

## §2 官方原文与其余渠道（本轮无实质新增 / 负结果留痕）

| 渠道 | 一手核对结果（访问日期 2026-12-31 +08:00） | 结论 |
|---|---|---|
| Fujifilm 官方 X-H2S 固件下载页 `https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/` | `08:34` 直连 HTTP 200（246,829 B）：仍 `Version: 7.31`、`Last Updated: 11.10.2026`、`FWUP0027.DAT`；历史表 7.31 / 7.30（12.02.2025）。**证据等级：官方原文** | **无实质新增**（与 `docs/322` §3 一致） |
| Fujifilm 官方公告页 `https://fujifilm-x.com/global/news/important-notice-regarding-software-modification-tools/` 与 `/global/news/` | 直连超时（HTTP 000）；`docs/115:102`、`docs/260` §1 已收录 2026-12-14 官方警告，无新公告证据 | **无新增（未取得新状态，按基线不变）** |
| Fuji Rumors RSS `https://www.fujirumors.com/feed/` | 直连超时（HTTP 000）；`docs/322:38` 已于 12-30 15:30 核至 `Tue, 29 Dec 2026 20:06:37 +0000` Viltrox 镜头消息 | **无新增（未取得新状态）** |
| `arrebolmedia/xh2s-cine-mod` | API 200：`pushed_at = 2026-12-29T23:36:33Z`、`updated_at = 2026-12-28T19:49:40Z`、0 star、0 open issue，与 `docs/322` §4 基线完全一致 | **无新增** |
| `ocf-archive/fujifilm-x-h2s-firmware-tools` | API 200：`pushed_at = 2026-12-02T15:16:30Z`、`updated_at = 2026-12-21T10:32:43Z`、1 star、1 open issue，HEAD 基线不变 | **无新增** |
| `SaltyFish0309/OpenGateXT5` | API 200：`pushed_at = 2026-12-29T14:55:10Z`、2 star、0 open issue，v0.4.0 基线不变 | **无新增** |
| `fujimod.com/releases` | HTTP 200：最新仍 Fujimod 0.3.1（December 19, 2026，X70/X-E2/X-E2S） | **无新增** |
| `fujimod.com/bodies/x-h2s/` | 直连超时（HTTP 000）；`docs/322:49` 已核静态 9/9、Emulator 4/15、Camera 4/5、FujiMod 2/82，真机 FujiMod SD 启动 `Not run` | **无新增（未取得新状态）** |
| `camerafirmwarehacks.com/fujifilm/x-h2s` | HTTP 200：`"No installable hack yet. 2 in development are tracked."`、`dateModified = 2026-12-29T23:36:30+00:00`，页面 `Last checked 31 December 2026` | **无实质新增**（仅每日检查日期更新） |
| openfugaku-tools 其他仅元数据更新（不计实质新增） | #1945（`16:18:20Z`）、#1942（`14:49:02Z`）、#1934（`15:23:45Z`）、#1658（`19:47:20Z`）、#1918（`09:44:41Z`）、#1913（`09:06:32Z`）、#1526（`14:45:10Z`，已在 N11）、#149/#1438/#1519/#552/#1010/#51 等；未逐条复核窗口内新评论内容 | **去重留痕，不计入 N1–N11** |
| GitHub 全站搜索 | `xh2s updated:>2026-12-30T07:35:00Z` 共 4 条，即 #1679/#1952/#1672/#1957（已全收录）；`xh2s created:>2026-12-29` 共 2 条（#1952/#1957）；`fujifilm created:>2026-12-30T07:35:00Z` 共 32 条，均为 RAW/色彩/USB 等图像软件与无关项目，无 X-H2S 固件/破解新仓 | **无其他实质新增** |
| 波形 / AF / desqueeze / LUT 专项 | 窗口内无面向 X-H2S 7.30 的新补丁、新 DAT、新真机报告；G1/G2/G3 FAIL、G4 BLOCKED 状态无变化 | **无新增** |

## §3 去重说明

- `docs/317` 的 N1（PR #1879）、N2（PR #1945 初建）、N3（issue #1672 `8212686419` 评论）与 `docs/322` 的 N1（#1526 `8213020971` 评论）为窗口前内容，均不重复计数；本轮 #1672 的 `8229875289`、#1526 的 `8216244489`/`8224494190`、#1945 的 `16:18:20Z` 更新按 ID/时间戳区分，仅新评论计入（#1945 未复核内容故不计）。
- `docs/307` N1/N2 的 main HEAD `744c01989259` 与 release `build-744c01989259…` 为旧基线；本轮新 HEAD `03bfc0a517f3` 与 4 个新 prerelease 单独计入 N4。
- `arrebolmedia/xh2s-cine-mod`（HEAD `991dd91ce08d`）、`ocf-archive/fujifilm-x-h2s-firmware-tools`（`pushed 12-02`）在 `docs/317` 因限流/超时未取得、`docs/322` 已补齐并确认为基线不变；本轮再次 API 200 复核仍无新提交，不臆测新增。
- 官方 X-H2S 固件页在 `docs/317:38` 曾 403，`docs/322:36` 已 HTTP 200 核为 7.31；本轮 HTTP 200 复验一致，不重复记为新发现。
- **检索受限**：官方公告页、Fujifilm `/global/news/`、Fuji Rumors RSS、`fujimod.com/bodies/x-h2s/` 本轮直连超时；未调用需用户批准的 `parallel_fetch`，按「自主执行不提问」记为「未取得新状态，按基线不变」，不写成新增。Reddit / X / Discord / 中文论坛逐帖与 commit 级全量 diff 未覆盖。

## §4 唯一下一步

仅以只读元数据继续跟踪 `openfugaku/openfugaku-tools` 中 **PR #1952（X-H2S 7.31 record）与 PR #1679（X-H2S 7.30 SD boot v2 facts）是否合并或出现新评论/新提交**，并留意官方 X-H2S 固件页是否越过 Ver.7.31；不下载、不构建、不平移任何外部地址、补丁或卡文件，不改变 G1/G2/G3 FAIL 与 G4 BLOCKED 门禁，真机 X-H2S 始终 `NOT TESTED`。
