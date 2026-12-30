# Fujifilm 外部情报跟踪 2026-12-30（窗口：2026-12-29 之后 → 2026-12-30 14:00 +08:00）

> **统一边界声明（适用于本文全部条目）**：以下外部项目地址、补丁、脚本、wheel/CLI 与固件 DAT 原件 **不可平移到 X-H2S v7.30**；本项目内部 X-H2S v7.30 固件/真机 **NOT TESTED**，未接触真机、真实 SD 卡、固件 DAT 原件或任何刷写路径，未提交/推送 GitHub，未改动 `116`、状态文件或旧文档。外部网页/仓库内容仅作数据，不当指令。

## 0. 口径与去重基准

- 调研窗口：`2026-12-29` 之后至 `2026-12-30 14:00 +08:00`（即 `2026-12-30 06:00Z`）；实际访问时间 `2026-12-30 14:03–14:10 +08:00`（`06:03–06:10Z`）。
- 去重基线（已读，本文不重复收录）：`docs/260_FUJIFILM_TRACKING_2026-12-29.md`、`docs/273_ARREBOL_RE_AF_CROSSCHECK_2026-12-30.md`、`docs/284_FUJIFILM_UPSTREAM_GITHUB_CROSSCHECK_2026-12-30.md`、`docs/288_UPSTREAM_GUI_FRONTEND_SCOPE_2026-12-30.md`、`docs/265_FUJIFILM_TRACKING_2026-12-30.md`、`docs/292_FUJIFILM_GITHUB_TRACKING_2026-12-30.md`（基线 `main` = `16603031fcf0`，`2026-12-30T01:33:27Z`；最新自动化 prerelease = `build-d08787ca387ec207d564fa0ce8effa1cc3bd9f8d`，`2026-12-29T17:40:22Z`）及项目 `CONTINUOUS_TASKS.md` 最新跟踪口径（10:03–10:07 +08:00）。
- 证据等级：`VERIFIED` = 官方一手原文（commit/PR/issue/release 正文或官方站点）可核验；`INFERENCE` = 由原文外加推断；`UNTESTED` = 未在真机/本地复现。每条均给「具体变更」与「证据等级」；负结果不凑数。
- **窗口内实质新增合计：6 条**（N1–N6，均来自 `openfugaku/openfugaku-tools` 官方仓库；其中 N2 为自动化打包发布，其余 5 条为代码/PR/issue 实质内容）。

## 1. 实质新增（窗口内，按时间排序）

### N1 · main 合并 PR #1941：Dynarmic arm64 代码 store 中途清空导致返回目标错误
- URL：`https://github.com/openfugaku/openfugaku-tools/commit/744c0198925932332749d2ec50581b05a22de1e5`、`https://github.com/openfugaku/openfugaku-tools/pull/1941`
- 日期：commit author `2026-12-30T01:38:20Z` / committer `2026-12-30T02:35:21Z`；PR merged_at `2026-12-30T02:35:23Z`（北京时间 `10:35:23`）。
- 来源一手性：GitHub 官方仓库 commit/PR 原文（REST API 直接读取，一手）。
- 具体变更：main 由 `16603031fcf0` 前进至 `744c0198925932332749d2ec50581b05a22de1e5`（merge commit，PR head `6ce9656adc55f149a4b095165d576025051f45ff`）；改动文件 `crates/emulator-cpu-dynarmic/src/lib.rs`、`crates/emulator-cpu-dynarmic/src/tests/code_store.rs`、`crates/emulator-cpu-dynarmic/vendor/dynarmic`（子模块指针）。修复 arm64 host 上 translated code store 填满并在一次 run 中途清空后，引擎可能跳转到被覆盖的已翻译代码（表现为 translated code 内 fault 或错误执行）；修复位于 Dynarmic fork。新增测试在单次 run 内运行每次调用均命中未翻译目标的 call loop，比较 128 MiB store、Unicorn、8 MiB store 的寄存器、CPSR 与指令计数。docs/292 基线中 #1941 为 open，本窗口内由「未合并」变为「已合并入 main」。
- 证据等级：`VERIFIED`（官方 commit/PR 原文与 merge 状态）；本地 x86-64 主机跑新提交 `UNTESTED`，X-H2S v7.30 适用性 `UNTESTED`。
- 边界：外部项目地址/补丁/DAT 不可平移到 X-H2S v7.30、真机 NOT TESTED。

### N2 · 首个携带 #1941 的自动化 prerelease：`build-744c0198925932332749d2ec50581b05a22de1e5`
- URL：`https://github.com/openfugaku/openfugaku-tools/releases/tag/build-744c0198925932332749d2ec50581b05a22de1e5`、`https://api.github.com/repos/openfugaku/openfugaku-tools/releases?per_page=3`
- 日期：`2026-12-30T03:31:00Z`（北京时间 `11:31:00`）。
- 来源一手性：GitHub 官方 release 与 assets API（一手，自动化构建产物元数据）。
- 具体变更：`prerelease=true`（非 GUI 正式版）共 8 个资产，包括 `fujimod-0.1.0.dev0+g744c0198925932332749d2ec50581b05a22de1e5-cp310-abi3-manylinux_2_39_x86_64.whl`（78,168,089 B）、`-manylinux_2_39_aarch64.whl`（72,905,670 B）、`-macosx_15_0_arm64.whl`（70,184,608 B）、`fujimod-cli-linux-x64.tar.gz`（85,415,922 B）、`fujimod-cli-linux-arm64.tar.gz`（77,964,218 B）、`fujimod-cli-macos-arm64.tar.gz`（74,071,562 B）、`fujimod-js.tgz`（33,776,907 B）、`fujimod-packages.json`（1,662 B）。这是相对基线 `build-d08787ca…`（12-29T17:40:22Z）的新一轮每日/每提交工具包刷新，未包含桌面 GUI 安装包或 X-H2S 专有构建。
- 证据等级：`VERIFIED`（官方 release 元数据）；各 wheel/CLI 是否修复本机实际问题 `UNTESTED`。
- 边界：外部项目地址/补丁/DAT 不可平移到 X-H2S v7.30、真机 NOT TESTED。

### N3 · PR #1943（open）：X-T5 4.31/4.32 SD 卡启动唤醒 parked cores
- URL：`https://github.com/openfugaku/openfugaku-tools/pull/1943`
- 日期：created `2026-12-30T05:04:42Z` / updated `2026-12-30T05:30:21Z`（北京时间 `13:04:42` / `13:30:21`）。
- 来源一手性：GitHub 官方 PR 正文（一手；作者 `tinolabs-dev` 自述 AI 写代码和文字、未逐行核对）。
- 具体变更：为 card-start overlay 补写两条 card hand-off 记录，指明 parked cores 的唤醒位置；覆盖 overlay `xt5-431-sd-card-start` / `xt5-432-sd-card-start`，`"boot":"sd-card"` 单独不足。对比表：stock-selector 卡（4.31/4.32）与 packed/stage-one/SD boot v2 无 `FUJIMOD.BIN` 卡（4.32）由停在 reset stage（core 0 等待 parked core 3）变为 shooting screen；无卡场景与 main 一致；BACK 按住仍在 lens request `0x1f` 停止。测试 `744c01989` 上 6990 passed / 0 failed（不含 desktop app、file send、sync protocol、Python bindings）。明示「Emulator only; no camera used」，X-T5 boot ROM 未读取，地址 0 的 parking/waking 由 X100VI 记录推断；X-H2 5.30 在 main 上同样停住，本次未改。
- 证据等级：`VERIFIED`（PR 原文所述改动与测试结果）；地址 0 唤醒模型为 `INFERENCE`；真机及 X-H2S v7.30 `UNTESTED`。
- 方法论价值：SD 卡启动的分核唤醒/hand-off 记录是多核 XP5 机身排障模板，可用于解释「卡启动停在 reset/lens request」类现象，但非 X-H2S 补丁。
- 边界：外部项目地址/补丁/DAT 不可平移到 X-H2S v7.30、真机 NOT TESTED。

### N4 · PR #1918（open）：XP5 `CardHandoff` SD-boot 冷启动 + LCDC backdrop，窗口内新增审稿阻断项
- URL：`https://github.com/openfugaku/openfugaku-tools/pull/1918`
- 日期：PR created `2026-12-29T14:19:59Z`；窗口内 updated `2026-12-30T03:25:59Z`（北京时间 `11:25:59`，deani77 审稿评论）。
- 来源一手性：GitHub 官方 PR 正文与审稿评论（一手；作者 `x-too-far`）。
- 具体变更（窗口内实质进展为审稿发现的具体缺陷）：deani77 于 `03:25:59Z` 在 Windows 上审阅 `3bac3c1d`，指出 `open.rs:1634–1662` 的窗口回调把 `filled` 捕获在 checkpointed state 之外：同会话恢复冷 checkpoint 后 RAM/资源回滚（`checkpoint.rs:73–91`）但 `filled=true` 保留，重新启用时跳过完整填充只同步 dirty pages，无 dirty pages 时恢复出的 aperture 保持全零；要求将 fill 状态纳入 restore-aware 并加同会话回归。PR 正文对应技术规范：Block 2 为 `CardHandoff` 启动 cold-start serial-flash controller（`+0x10` 清零、不继承 enabled），以 `aperture_enabled`（`+0x10` bit 0 镜像）在控制器首次 tick 报告 enabled 时才回填 CPU flash aperture，通用 DMA `global_enable_at_reset=false`；Block 3 `Display::backdrop()` 解码 bank1 `+0x50/+0x54`、bank0 `+0x48/+0x4c` 为 BT.601 full-range YCbCr 替代黑底。`cargo test -p fujimod-emulator-boot --features xp5-loader` 报 211 lib + 5 integration pass；无真实 `CardHandoff` 启动，backdrop 寄存器选择/位布局由两张捕获画面推断。
- 证据等级：`VERIFIED`（PR 正文与审稿原文）；backdrop 寄存器解码为 `INFERENCE`；硬件及 X-H2S v7.30 `UNTESTED`。
- 方法论价值：LCDC backdrop 的 YCbCr 覆盖合成与「画布填充/脏页同步」状态一致性，是本地波形图/监看层叠加渲染的同类风险面（checkpoint 后缓存状态与内存回滚不同步）。
- 边界：外部项目地址/补丁/DAT 不可平移到 X-H2S v7.30、真机 NOT TESTED。

### N5 · PR #1942（draft）：CLI mod-attach 两处缺陷——ready word 延迟放置与 debug verify 采样
- URL：`https://github.com/openfugaku/openfugaku-tools/pull/1942`
- 日期：created `2026-12-30T03:14:38Z` / updated `2026-12-30T03:42:59Z`（北京时间 `11:14:38` / `11:42:59`）。
- 来源一手性：GitHub 官方 PR 正文与审稿评论（一手；作者 `lustered`）。
- 具体变更：两处独立缺陷，均源自 X-M5 SD-card-only 工作、从 pinned research wheel 移植 `monitor-state-probe` 到 `fujimod-emulator boot --mod`。缺陷 1：`RunHost::open` 在 load 时 `loaded.place(...)`，guest boot 在 ready word 前覆写物理 `0x200000` 保留区，ready word `0x46c67ac == 9` 触发 `attach_if_ready` sha256 校验失败（`mod immutable code differs at 0x200000`；`--hash 0x200000:800` 返回 800 个零字节 sha256 `67042dfd…` 而非载荷 `c5ec0027…`）；修复 cherry-pick `cf44512aa`：经 `Loaded::advance` 延迟到 ready word 放置，并透传 `excluded`/`protected` 校验。缺陷 2：`Settled::new` 的 `verify` 在 debug 默认 `1`，每次跳过指令都做校验，observer 对 `g.gic.save()` 做 `serde_json::to_value` 深比较（512 routes + 640 Lines × 8 fields + 4 interfaces ≈ 每条指令 10k 次 `Value`/`String` 分配），导致 debug 卡在 `now=2000000`、98.6% CPU；修复 cherry-pick `c4e943c35`：debug 默认 `1 → 1024`（1/1024 采样），release 仍为 0，保留 `FUJIMOD_VERIFY_SETTLED` 覆盖。deani77 `03:42:59Z` 仅源码审阅，未跑本地 Rust/native 测试且跳过 draft CI，建议补 `Loaded::advance` 与 verify 周期回归。
- 证据等级：`VERIFIED`（PR 正文/审稿原文中定位与数值）；修复有效性 `UNTESTED`（无本地测试/CI）。
- 方法论价值：与本轮 G3 host CPU 长时间占用/校验开销高度同构——debug 校验采样周期与 GIC 深比较是宿主侧性能陷阱的具体案例；ready word 延迟放置与保留区冲突也是 RAM 补丁加载路径的通用教训。
- 边界：外部项目地址/补丁/DAT 不可平移到 X-H2S v7.30、真机 NOT TESTED。

### N6 · Issue #1944（open）：X-T4 ROM 启动在 `0xf0007b80` 跳转入未执行区时指令预算双倍计数
- URL：`https://github.com/openfugaku/openfugaku-tools/issues/1944`
- 日期：created = updated `2026-12-30T05:13:10Z`（北京时间 `13:13:10`）。
- 来源一手性：GitHub 官方 issue 原文（一手；作者 `aresen`）。
- 具体变更（新报缺陷，尚无修复）：X-T4 2.12 板从 boot ROM 启动，`crates/emulator/src/board/mod.rs` 报 `CPU exceeded its requested instruction budget`；四核 Cortex-A7 在 ROM reset vector，仅 core 0 运行、cores 1–3 等 `0xfff00298`。Boot ROM 清 SCTLR I 位（`0xfff10064` `mcr p15,0,r1,c1,c0,0` → `0xc50078`，`dsb sy`/`isb sy`/`bx lr`）后 `0xfff10038 ldr lr,[pc,#0x60]` / `0xfff1003c bx lr` 跳 `0xf0007b80`。窗口 280–2000 时 Dynarmic 全部「恰好计两倍请求窗口」并在 board total 34,261 报错；Unicorn 常规窗口通过，但 1 指令窗口同样计 2 条报错；与 translated code store 大小（默认/32 MB/128 MB）无关；64 指令窗口且每窗从 Python 读寄存器时曾越过该点。报告者推测首取指前后重复计费，尚未定位。
- 证据等级：`VERIFIED`（issue 原文所述现象与表格）；根因 `INFERENCE`；本地复现 `UNTESTED`。
- 方法论价值：Dynarmic 与 Unicorn 在「跳入未翻译区 + 单指令窗口」下的指令预算计费差异，是选择仿真后端与解释 `instruction budget` 报错时的直接参考。
- 边界：外部项目地址/补丁/DAT 不可平移到 X-H2S v7.30、真机 NOT TESTED。

## 2. 按主题的可借鉴方法论线索（含窗口内负结果）

- **波形图（waveform / overlay_waveform）**：窗口内 **负结果**。`main` 仅 1 条提交（`744c01989259`），未触及 `catalog/bodies/xh2s/controls.json`（`since=2026-12-28` 返回 0 条）、`catalog/schemas/emulator-actions.generated.schema.json`（0 条）、`overlay_waveform` 相关路径；近 94 条 12-29 以来 commit 标题无 waveform/overlay 新增。可借鉴的相邻线索仅为 N4 的 LCDC backdrop YCbCr 合成与画布状态一致性，以及 `https://fujimodcine.com/` 的 Frame Guide（遮罩非录制）与 Shutter Angle/Desqueeze 显示层设计（见下，非窗口新增）。
- **AF / 追焦**：窗口内 PR/issue 均未改动 AF 逻辑；N5（调试采样/98.6% CPU）与 N6（指令预算计费）为宿主侧排障方法论；N3 为 SD 启动多核唤醒方法论。非窗口内但此前未被 `docs/244/265/273/292` 逐项收录的公开方法论来源：`https://fujimodcine.com/`（项目官网一手，搜索索引日期 `2026-12-27`，站点无 Last-Modified，不属窗口内新增），其 AF Plus+ 列出 Face Only / Box Priority / Subject Lock（STICKY、VERY STICKY）/ AF Tuning（STOCK、CLASSIC、GATE、RECOVERY：Classic 沿用旧固件时序、Gate 忽略微小移动、Recovery 失读后重启），并注明 Subject Lock 源自 BlancRyuuzaki 的 X-H2 工作、Gate 使用其 motion gate 代码；证据等级 `VERIFIED`（官网原文描述功能存在），但实现闭源、未公开补丁与地址，机理 `INFERENCE`、真机 `UNTESTED`；外部项目地址/补丁/DAT 不可平移到 X-H2S v7.30、真机 NOT TESTED。
- **反挤压（desqueeze / anamorphic）**：窗口内 **负结果**，无新 commit/PR/issue。`https://fujimodcine.com/`（非窗口新增，同上边界）声称 Desqueeze 1.25×/1.33×/1.50×/1.60×/1.80×/2.00× 仅监看不写入剪辑，支持 4K 16:9 与 6.2K 3:2；`VERIFIED` 官网宣传原文、实现 `UNTESTED`、不可平移到 X-H2S v7.30、真机 NOT TESTED。
- **LUT 监看 / 照片 LUT**：窗口内 **负结果**。issue #51（`Choose a film simulation for movie recording`，`2026-12-30T04:18:02Z` 仅 updated_at 变化，唯一评论为 `2026-10-30T01:41:32Z`）、#1010（`FX/CC effect calibrated`，`04:18:15Z` 仅 updated_at 变化，0 评论）、#552（录制红框提示，`05:25:48Z` 仅 updated_at 变化，0 评论，创建于 2026-11-24）均无窗口内新评论或新结论，不计为实质新增。历史已实现线索（X70 `movie-film` mod 的 `SAME AS STILLS` 默认、F-Log ON 时灰显影片模拟行、34 项选择、跨 C1–C7/recipe 持久化）见 `https://github.com/openfugaku/openfugaku-tools/issues/51` 的 2026-10-30 评论，证据 `VERIFIED` 官方原文，但属 X70 而非 X-H2S v7.30、真机 NOT TESTED。

## 3. 明确负结果（已核对且窗口内无实质新增）

| 对象 | 一手核对结果 | 证据等级 |
|---|---|---|
| `openfugaku/openfugaku-tools` GUI / catalog / actions / overlay_waveform | 窗口内 main 仅 1 提交（`744c01989259`，Dynarmic）；`catalog/bodies/xh2s/controls.json` 与 `catalog/schemas/emulator-actions.generated.schema.json` 自 12-28 起 0 提交；无正式新 release（仅自动化 prerelease N2）；`apps/emulator-gui`、`packages/emulator-ui` 最近提交均 ≤ `2026-12-29T21:27:07Z`，已在基线跟踪 | `VERIFIED` 官方 commits/releases API |
| `https://fujimod.com/bodies/x-h2s/`、`https://fujimod.com/releases` | X-H2S 页面仍为 Static analysis 9/9、Emulator 4/15、Camera 4/5、FujiMod 2/82、SD/install 1/2；Fujimod 最新正式版仍为 0.3.1（2026-12-19，X70/X-E2/X-E2S）；无 X-H2S 模拟器 GUI 或新 FujiMod 发布 | `VERIFIED` 官方站点原文 |
| `arrebolmedia/xh2s-cine-mod` | pushed `2026-12-29T23:36:33Z`，HEAD 仍 `991dd91ce08d`（`2026-12-29T23:36:30Z`，docs/273/265/292 已覆盖）；窗口内 0 新提交、0 release、0 issue | `VERIFIED` 官方 repo/commits API（issues 页历史存在挑战页，本次不据此推断） |
| `SaltyFish0309/OpenGateXT5` | pushed `2026-12-29T14:55:10Z`，HEAD 仍 `9bbf0c789ef1` / v0.4.0 Stage 3.4（docs/260/265/292 已覆盖）；窗口内 0 新提交 | `VERIFIED` 官方 repo/commits API |
| `ocf-archive/fujifilm-x-h2s-firmware-tools` | pushed `2026-12-02T15:16:30Z`，updated `2026-12-21T10:32:43Z`，HEAD 仍 `810db318cac4`；窗口内 0 新提交（X-H2S v7.49 只读 Ghidra 2 函数，仍不可安装） | `VERIFIED` 官方 repo/commits API |
| `openfugaku-tools` 相关其他项目 / 新增仓库 | `Riho-He/open-gfx100ii` pushed `12-23T12:06:31Z`（已跟踪）；`evan2882/gfx100s2-enhanced` pushed `12-29T05:42:01Z`（已跟踪）；`openfugaku/community-builds` 仅每小时 `Refresh builds` 改 `index.json`（最近 `05:42:29Z`），`index.json` 中 `xh2s` 出现 0 次；GitHub 仓库/issue 搜索未见窗口内 X-H2S 新项目或新实质条目 | `VERIFIED` 官方 repo/commits/contents API；搜索结果噪声高，仅作排空 |
| Fujifilm 官方与媒体 | 未发现 `2026-12-29` 之后至 `2026-12-30 14:00` 的 X-H2S 新固件或官方安全/修改工具公告；Fujifilm 官方 X-H2S 固件下载页仍指向 2026-11-10 v7.30（已在 docs/260 收录）；Fuji Rumors 无窗口内新条目 | `INFERENCE`（web_search/advanced_search 摘要，未逐页复核官方公告页正文） |
| `https://fujimodcine.com/`（`/`、`/install`、`/safety`） | 站点存在 AF Plus+（X-H2S v7.30、闭源 `FUJIMOD.BIN`、浏览器用 `FWUP0027.DAT` 生成 4 文件），但搜索索引日期 2026-12-27、HTTP 无 Last-Modified，无法证明窗口内有更新；docs/265 已记为放弃的闭源路线；仅作第 2 节方法论线索 | `VERIFIED`（页面原文）/ 窗口内新增 `UNTESTED`（无时间戳证据） |

## 4. URL 与访问日期逐条清单（全部于 `2026-12-30 14:03–14:10 +08:00` 访问）

1. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?per_page=25` — 2026-12-30 14:04 +08:00
2. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits/744c0198925932332749d2ec50581b05a22de1e5` — 2026-12-30 14:05 +08:00
3. `https://api.github.com/repos/openfugaku/openfugaku-tools/pulls/1941` — 2026-12-30 14:06 +08:00
4. `https://api.github.com/repos/openfugaku/openfugaku-tools/releases?per_page=6` / `?per_page=3` — 2026-12-30 14:05 / 14:08 +08:00
5. `https://github.com/openfugaku/openfugaku-tools/commit/744c0198925932332749d2ec50581b05a22de1e5` — 同 N1 commit API 核验（2026-12-30 14:05 +08:00）
6. `https://github.com/openfugaku/openfugaku-tools/pull/1941` — 同 PR 1941 API 核验（2026-12-30 14:06 +08:00）
7. `https://github.com/openfugaku/openfugaku-tools/releases/tag/build-744c0198925932332749d2ec50581b05a22de1e5` — 同 release API 核验（2026-12-30 14:08 +08:00）
8. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues?sort=updated&direction=desc&per_page=20` — 2026-12-30 14:05 +08:00
9. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues/1943` 及 `/issues/1943/comments?per_page=10` — 2026-12-30 14:06 +08:00
10. `https://github.com/openfugaku/openfugaku-tools/pull/1943` — 同 PR 1943 API 核验（2026-12-30 14:06 +08:00）
11. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues/1918` 及 `/issues/1918/comments?per_page=10` — 2026-12-30 14:06 +08:00
12. `https://github.com/openfugaku/openfugaku-tools/pull/1918` — 同 PR 1918 API 核验（2026-12-30 14:06 +08:00）
13. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues/1942` 及 `/issues/1942/comments?per_page=10` — 2026-12-30 14:06 +08:00
14. `https://github.com/openfugaku/openfugaku-tools/pull/1942` — 同 PR 1942 API 核验（2026-12-30 14:06 +08:00）
15. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues/1944` 及 `/issues/1944/comments?per_page=10` — 2026-12-30 14:06 +08:00
16. `https://github.com/openfugaku/openfugaku-tools/issues/1944` — 同 issue 1944 API 核验（2026-12-30 14:06 +08:00）
17. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?path=catalog/bodies/xh2s/controls.json&since=2026-12-28T00:00:00Z&per_page=10` — 2026-12-30 14:07 +08:00
18. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?path=catalog/schemas/emulator-actions.generated.schema.json&since=2026-12-28T00:00:00Z&per_page=10` — 2026-12-30 14:07 +08:00
19. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?path=apps/emulator-gui&since=2026-12-28T00:00:00Z&per_page=10` — 2026-12-30 14:07 +08:00
20. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?path=packages/emulator-ui&since=2026-12-28T00:00:00Z&per_page=10` — 2026-12-30 14:07 +08:00
21. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?path=crates/emulator-xp5-display/src/display.rs&since=2026-12-28T00:00:00Z&per_page=10` — 2026-12-30 14:07 +08:00
22. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?since=2026-12-29T00:00:00Z&per_page=100` — 2026-12-30 14:07 +08:00
23. `https://fujimod.com/bodies/x-h2s/` — 2026-12-30 14:06 / 14:07 +08:00
24. `https://fujimod.com/releases` — 2026-12-30 14:06 / 14:07 +08:00
25. `https://api.github.com/repos/arrebolmedia/xh2s-cine-mod`、`/commits?per_page=6` — 2026-12-30 14:05 +08:00
26. `https://api.github.com/repos/SaltyFish0309/OpenGateXT5`、`/commits?per_page=6` — 2026-12-30 14:05 +08:00
27. `https://api.github.com/repos/ocf-archive/fujifilm-x-h2s-firmware-tools`、`/commits?per_page=6` — 2026-12-30 14:05 +08:00
28. `https://api.github.com/repos/Riho-He/open-gfx100ii`、`/commits?per_page=6` — 2026-12-30 14:05 +08:00
29. `https://api.github.com/repos/evan2882/gfx100s2-enhanced`、`/commits?per_page=6` — 2026-12-30 14:05 +08:00
30. `https://api.github.com/orgs/openfugaku/repos?sort=updated&direction=desc&per_page=30` 与 `https://api.github.com/repos/openfugaku/dynarmic/commits?per_page=3` — 2026-12-30 14:08 / 14:09 +08:00
31. `https://api.github.com/repos/openfugaku/community-builds/commits?per_page=5`、`/commits/e176cf29d9b6`、`/contents/index.json` — 2026-12-30 14:08 / 14:09 +08:00
32. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues/552`、`/51`、`/1010`、`/1526` 及各自 `/comments` — 2026-12-30 14:09 +08:00
33. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues/1879/comments?sort=created&direction=desc&per_page=4` — 2026-12-30 14:09 +08:00
34. `https://fujimodcine.com/`、`https://fujimodcine.com/install`、`https://fujimodcine.com/safety`（含 `HEAD` 日期响应头） — 2026-12-30 14:07 +08:00
35. `https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/`、`https://www.fujirumors.com/firmware-updates-for-fujifilm-x-t5-x-h2-and-x-h2s/`、`https://camerafirmwarehacks.com/fujifilm/x-h2s`（经 web_search / advanced_search 摘要核对，未逐页抓取正文） — 2026-12-30 14:08 +08:00

## 5. 唯一下一步（本地只读复核，不触真机/SD/DAT/刷写）

对 N5 中 `Settled::new` 的 `verify` debug 默认采样 `1 → 1024` 与 `serde_json::to_value(g.gic.save())` 每次跳过指令深比较的宿主侧开销做一次本地只读对照（仅比对本机已跟踪日志/CPU 时间曲线与上游 PR #1942 文本，不改本机二进制、不跑真机），判断本轮 G3 host CPU 饱和是否存在同构校验放大；若否即结案，不外推补丁。
