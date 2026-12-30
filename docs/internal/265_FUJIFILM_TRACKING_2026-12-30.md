# 265 — Fujifilm 破解/固件研究增量跟踪（2026-12-29 → 2026-12-30）

- 检索时间：2026-12-30 08:51–08:53 +08:00（只读增量，窗口 2026-12-29 至 2026-12-30）。
- 基线：`docs/260_FUJIFILM_TRACKING_2026-12-29.md`（2026-12-29 17:48–17:50 +08:00，4 条）、`docs/244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md`（128 行，含 7.30 本地镜像哈希与反汇编）。
- 统一边界：**外部成果对 X-H2S 真机未测/不可直接平移，G3 仍 FAIL，AF 归属未证**。
- 结论：**有实质新增**（5 条，来自 2 个既有仓库；涉及 6 个 2026-12-29 新 commit 与 1 个 release）。Fujifilm 官方 2026-12-29/12-30 公告/固件：**无新增**；`ocf-archive/fujifilm-x-h2s-firmware-tools`、`fujimod.com/bodies/x-h2s/`、`fujimod.com/releases`：**无新增**。

## 1. 新增条目（按与 X-H2S 7.30 波形/AF 主线相关性排序）

### [1] `arrebolmedia/xh2s-cine-mod`：Fix1 极性结论反转 + Fix2 被正式否定（高相关）
- URL：`https://github.com/arrebolmedia/xh2s-cine-mod/commit/b1020dffb93b63a3c79f989ed67cbd9abad33cfd`、完整补丁 `https://github.com/arrebolmedia/xh2s-cine-mod/commit/b1020dffb93b63a3c79f989ed67cbd9abad33cfd.patch`；`https://github.com/arrebolmedia/xh2s-cine-mod/commit/991dd91ce08d5f95e9ea1bf78f513ea847676ee2.patch`；HEAD `991dd91ce08d5f95e9ea1bf78f513ea847676ee2`（`https://api.github.com/repos/arrebolmedia/xh2s-cine-mod`）。
- 日期：b1020dff `2026-12-29T04:51:30Z`；991dd91 `2026-12-29T23:36:30Z`（pushed `2026-12-29T23:36:33Z`）。
- 来源等级：PUBLIC REPO（Rust，0 star / 0 fork / 0 open issue，无 license，外部作者自述 + 静态/对抗性复核）。
- 要点：
  - `mod/patches.json` 将 Fix1 gate 先迁至 7.31（`0x77e504` / VA `0x3448504`，sha `171fb878`），再于当日末回锚 7.30（`0x77e360` / VA `0x3448360`，`b.eq 0x344837c -> nop`，`0x540000e0 -> 0xd503201f`，stream_01 stock sha `86c8c9f0…`、patched sha `9a356f38…`；handler msg `0x17dd` @ `0x3448324`，ancla `0x77e3b8`）。7.30 与 7.31 gate word 及上下文 byte-identical。
  - **极性从 docs/244 与 `FIX_SPEC_730.md` 的「可能强制 descarte」改为「NOP = CONSERVA 测量」**：7.31 控制流复核称 `estado==2`（lente 移动）经 `b.eq` 跳入失效块 `0x344854c`（写 `2`/`0x800` 到 5 点），fall-through `0x3448508` 只增 hold-counter 并保留；7.30 对应失效块 @ `0x34483b8`、fall-through `0x3448364`。并明确警告 2/4 复核者曾读反极性，提出的无条件分支 `0x14000007` 会丢弃全部测量，**不得采用**。
  - **Fix2 36→32 ms 正式 refuted / no-ship**：36000 不是 36 ms 而是 ThreadX `levelsens` 任务的 `360.00°` 电子水平角（entry `0x1701a10`，name string `0x1c2f4c0`；5 处 36000 @ `0x17021fc`/`0x1702394`/`0x17024a0`/`0x17024c0`/`0x1702888`，reciprocal `0x7482296b asr#46`）；该 3-word 补丁只改其中 3 处，注入约 40° 偏置、破坏电子水平，对 AF 零作用。AF 测量节奏为 sensor/ISP/PDAF frame-clocked（msg `0x17d1` 每帧；`0x17dd` 是无静态 caller 的 SW callback），ARM 中不存在可补丁的 timing 常量。
  - **文档内部矛盾需注意**：`https://raw.githubusercontent.com/arrebolmedia/xh2s-cine-mod/main/patches/FIX_SPEC_730.md` 仍保留 Fix2 的 3-word 36→32 ms「active」表述与旧极性 caveat，而 HEAD `mod/patches.json` 已标 `refuted`/极性已解；不得依据 `FIX_SPEC_730.md` 应用 Fix2。
- 与 X-H2S 7.30 波形/AF 主线相关性：**直接相关**（同一 7.30 DAT `FWUP0027.DAT` sha `87c566c1…b13f731b`、同一 Fix1 gate `0x3448360`；对 docs/244 §6 的极性未决给出外部结论，但 AF 效果与归属仍未证）。
- 是否可平移：**否（默认不可平移、真机未测）**；仅作静态/ emulator 证据，不用于本项目补丁或刷写路径。

### [2] `arrebolmedia/xh2s-cine-mod`：7.30 Fix1 在 openfugaku/Unicorn 的 boot-safety 验证（高相关）
- URL：`https://github.com/arrebolmedia/xh2s-cine-mod/commit/be26656ccbdc36aafee3044357af22252c175de9`（`https://api.github.com/repos/arrebolmedia/xh2s-cine-mod/commits/be26656ccbdc36aafee3044357af22252c175de9`）；嵌入于 `mod/patches.json` HEAD `fix1_gate.verified_level` / `sd_card_build`。
- 日期：`2026-12-29T13:43:54Z`。
- 来源等级：PUBLIC REPO（外部作者 emulator 实测记录；本项目未运行模拟器）。
- 要点：openfugaku/Unicorn（`engine=unicorn` + `cpu-backend dynarmic`）中 stock 7.30 与 7.30+Fix1（RAM poke `0x3448360` = `1f 20 03 d5`）均到达相同 live-view Movie（REC standby，H.264 LongGOP 4K59.94），截图 pixel-identical、8 frames nonblack、frontier 空、无崩溃，`--dump` 证实 NOP 驻留；7.31 gate word 与上下文 byte-identical，故 boot-safety 外推至 7.31。7.31 在 openfugaku 不可冷启（loader 约 88% 不同、EL3→EL1 handoff `0x5847c` 由 `0x580006e1` 变为 `0xb9404fe2`、catalog 仅 `xh2s-730`），但变化不涉及 stream_01。明确声明 emulador 不建模 AF 焦点，**AF 效果与极性最终只能真机判定**。
- 与主线相关性：**直接相关**（7.30 Fix1 的 boot-safety 外部证据；不构成 AF 归因证明，亦不替换本项目 G3 判定）。
- 是否可平移：**否（默认不可平移、真机未测）**；本项目不得运行模拟器或据此外推真机效果。

### [3] `arrebolmedia/xh2s-cine-mod`：SD-boot 交付载体变更与未验证边界（中相关）
- URL：`https://github.com/arrebolmedia/xh2s-cine-mod/commit/38843a8b26425dd617283da30155de4dc21654c3`；`mod/patches.json` HEAD `sd_card_build.blocker`。
- 日期：`2026-12-29T23:24:04Z`。
- 来源等级：PUBLIC REPO（设计/流程陈述，未真机验证）。
- 要点：放弃闭源 `fujimodcine V2/FUJIMOD.BIN`（clean-room），改用开放 `openfugaku sd-boot-v1-startup --ram-patches` + trampolin section4（`preloaded_ram_edits`）；openfugaku 对 `xh2s-730` 标 `can_build=false`（缺 2 个 binding），故使用手工 `recipe_xh2s_final.json`；emulator 从 `.DAT` 经 SetupHandoff 启动，`ffboot`/`marble_init` 不进 DRAM，**不验证 SD 卡交付**，仅真机可验；计划 staged `check` 卡（ISO+REC，绿灯）与 DISP/BACK stock 恢复卡（sha `87c566c1`）。另见 `https://raw.githubusercontent.com/arrebolmedia/xh2s-cine-mod/main/patches/FIX_SPEC_731_reference.md`：Fix2 的 `0x2394238`/`0x2394234` 被明确称为 `0x1701a10` 内部采样 latch（"nadie la lee fuera"），物理镜头写经 `0x1708e54` 的间接 `blr x2`，仍需 Ghidra/emulator/真机追踪。
- 与主线相关性：**中等**（涉及 SD boot/RAM patch 路线与 AF 归属未证的技术边界，与本项目 safer-path 纪律一致）。
- 是否可平移：**否（默认不可平移、真机未测）**；不触真机 SD 卡/刷写路径。

### [4] `SaltyFish0309/OpenGateXT5` v0.4.0：400 Hz Gyroflow `.GCSV` 边车日志（低相关）
- URL：`https://api.github.com/repos/SaltyFish0309/OpenGateXT5/releases`；`https://api.github.com/repos/SaltyFish0309/OpenGateXT5/commits?per_page=20`（PR #3 merge `9bbf0c789ef123329b6101d4f9c06d5f9c873ac2`、docs `a4c61178f43b4dcb38c44914880df770be65a6ef`、feat `8eb1671b17ac2b61d830437383e2a3ff27b46eeb`）；`https://api.github.com/repos/SaltyFish0309/OpenGateXT5`（pushed `2026-12-29T14:55:10Z`，2 star，GPL-3.0）。
- 日期：release 发布 `2026-12-29T14:55:07Z`，tag `v0.4.0`「Stage 3.4: 400 Hz Gyroflow .GCSV Sidecar Logger」，无 assets（仅源码）。
- 来源等级：PUBLIC REPO（作者硬件实测报告 `analysis/STAGE3_4_HARDWARE_REPORT.md`，仅 X-T5 v4.32）。
- 要点：在 v0.3.0 Stage 3.3 之上加 Stage 3.4，读 4 kHz IMU 角速 `0xFA2F53D0/D4/D8`（`gscale=0.0000763582` rad/s/LSB，±143°/s）、16 kHz tick `0xFA2F516C`（`tscale=0.0000625`），写 400 Hz `.GCSV`（Gyroflow IMU Log v1.3，48 MiB / 131.07 min，128 KiB 顺序写、FAT32 4 GB 分段）；`frame_readout_time` 30.91 ms（10-bit 29.97p Row `0x5E`）/36.49 ms（12-bit 23.98–25p Rows `0x63`/`0x5C`），Gyroflow.exe v1.7.1 消除 97%–99% 滚动倾斜；`IS Mode = OFF` 才写、其他模式抑制并清除同名旧 sidecar；CI 614/614 测试；Stage 3.3 `ffboot.bin` sha 未变 `53b38f9c05…`。Stage 3.4 预期卡文件哈希 `marble_init.bin` `94a3bc3d06…`、`ffboot.bin` `85555a3ffd…`。**无 AF patch、无 X-H2S 内容**。
- 与主线相关性：**低**（仅 X-T5 v4.32 陀螺仪边车；与 X-H2S 7.30 波形/AF 主线无机制交集；其 30.91/36.49 ms 是读出时间而非 AF 周期）。
- 是否可平移：**否（默认不可平移、真机未测）**。

### [5] `arrebolmedia/xh2s-cine-mod`：Color Chrome Video RE 结论与「虚拟操作者防抖」构思（旁支，低相关）
- URL：`https://github.com/arrebolmedia/xh2s-cine-mod/commit/9d59dd34795efc6d4efc3eb1cd61144f46f1ee09`、`https://github.com/arrebolmedia/xh2s-cine-mod/commit/17ce0613ce524243d6c3098e58bafa8c0dfe4104`。
- 日期：均为 `2026-12-29T13:44Z`（13:44:07 / 13:44:14Z）。
- 来源等级：PUBLIC REPO（静态 RE 结论 / 概念草稿）。
- 要点：前者判定 7.31 视频无 Color Chrome 属纯软件门控（`0xffd08100` 每帧置 0；规划 Plan A hook @ `0x318e338`），与 AF/波形无关；后者提出「操作者虚拟稳定」逆向 IS 概念，明确「Sin RE aun」，锚点 `recmvrReccRoute 0x3185f4c`/RESZ/CREATE_VDC，无实现。
- 与主线相关性：**无直接相关**（不与 7.30 波形/AF 补丁冲突，记录以避免后续重复检索）。
- 是否可平移：**否（默认不可平移、真机未测）**。

## 2. 已核对且「无新增」的来源清单与时间戳（2026-12-30 +08:00）

| 来源 | URL | 核对时间 | 结果 |
|---|---|---|---|
| `ocf-archive/fujifilm-x-h2s-firmware-tools` | `https://api.github.com/repos/ocf-archive/fujifilm-x-h2s-firmware-tools` | 08:51 | 无新增：created `2026-12-01T21:07:34Z`，pushed `12-02T15:16:30Z`，updated `12-21T10:32:43Z`，1 star/0 fork/1 open issue，与 docs/260 完全一致 |
| fujimod 官方 X-H2S 页 | `https://fujimod.com/bodies/x-h2s/` | 08:51 | 无新增：Static 9/9、Emulator 4/15、Camera 4/5、FujiMod 2/82、SD card/install 1/2；AUTOFOCUS builds 与 SD boot v1 FujiMod SD image 仍 `Not run` |
| fujimod Releases | `https://fujimod.com/releases` | 08:51 | 无新增：最新 0.3.1（2026-12-19，X70/X-E2/X-E2S），无 12-29/12-30 条目 |
| Fujifilm 官方新闻列表 | `https://www.fujifilm.com/jp/ja/news/list` | 08:53 | 无新增：最新至 2026-12-24（ cinema 活动、チェキ CM、SX802），12-16 为镜头固件，12-14 为软件改写工具注意公告（已收于 docs/260）；无 12-29/12-30 X-H2S 固件/公告 |
| Fujifilm 官方 X-H2S 固件公告 | `https://www.fujifilm.com/jp/ja/news/list/14181` | 08:52 | 窗口外基线：2026-11-10 `X-H2S Ver.7.31`（并 X-H2 5.33、X-T5 4.32）；入口 `https://www.fujifilm-x.com/ja-jp/support/download/firmware/cameras/x-h2s/`（直连 HTTP 403，索引日期 2026-11-10；另有 `https://www.fujifilm-x.com/pl-pl/support/download/firmware/cameras/x-h2s/` 索引 Version 7.31 Last Updated 10.11.2026） |
| Fujifilm 官方固件下载页（global） | `https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/` | 08:52 | 直连 HTTP 403 未能抓正文；经官方新闻与多地区索引交叉确认仍为 7.31 / 2026-11-10，无 12 月下旬新版本 |
| Fuji Rumors | `https://www.fujirumors.com/` | 08:52 | 无新增：12-29 为 Viltrox 50-150mm AF 镜头预告，无 12-29/12-30 X-H2S 固件/破解条目 |
| GitHub 新仓库搜索 | `https://api.github.com/search/repositories?q=fujifilm+created:%3E=2026-12-29&sort=created&order=desc&per_page=20` | 08:52 | 无相关新增：14 个仓库均为消费级 App/工具（X100VI/X-E5 控制、RAW 转换等），无 X-H2S 固件/SD boot/AF |
| GitHub issues/PR 搜索 | `https://api.github.com/search/issues?q=X-H2S+updated:%3E=2026-12-29…`、`…q=fujimod+updated:%3E=2026-12-29…` | 08:52 | 无 X-H2S 7.30 波形/AF 新条目；openfugaku 近期 PR #1922（GFX 100 II GPIO/SPI2）、#1882（X100VI 1.31 eye sensor）、#1935（camera pages newest stock firmware，X-T5 4.31→4.32 显示）、#1656（X-Pro2 5.11 PTP AF）、#1920（Dynarmic 加速）均非 X-H2S |
| `openfugaku/openfugaku-tools` main commits | `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?since=2026-12-29T00:00:00Z&per_page=30` | 08:52 | 12-29 多条提交（emulator panel dial、Dynarmic aborted LDM/X-E5 eye sensor、XP4 projected reads 等）；未见 X-H2S 7.30 AF/波形变更 |
| `arrebolmedia/xh2s-cine-mod` releases | `https://api.github.com/repos/arrebolmedia/xh2s-cine-mod/releases` | 08:52 | 抓取失败（代理/短页），未采用 Parallel 回退（任务要求自主、不提问）；仓库 0 release 由 `https://api.github.com/repos/arrebolmedia/xh2s-cine-mod` 元数据间接印证 |

## 3. 汇总判定与边界

- 官方 2026-12 下旬 X-H2S 固件/公告：**无新增**（最近官方版本仍 7.31 / 2026-11-10；12-14 软件改写工具公告已在 docs/260）。
- 重点 4 源：`SaltyFish0309/OpenGateXT5` 有 v0.4.0（X-T5 侧，低相关）；`arrebolmedia/xh2s-cine-mod` 有 6 个 12-29 commit（Fix1 极性结论、Fix2 否定、7.30 emulator boot-safety、SD 交付路线，主线相关）；`ocf-archive/fujifilm-x-h2s-firmware-tools` 与 `fujimod.com/bodies/x-h2s/` 无新增。
- **统一边界：外部成果对 X-H2S 真机未测/不可直接平移，G3 仍 FAIL，AF 归属未证。** 本轮外部 Fix1 极性/Fix2 refuted 结论均不构成对本项目 G3 或 AF 归属的证明；`FIX_SPEC_730.md` 与 `mod/patches.json` 的内部矛盾已记录，防止误用 Fix2。
- 唯一下一步：在只读静态层面把本轮「Fix1 极性已由外部控制流复核称 NOP=CONSERVA、Fix2 被否为 `levelsens` 360.00°」同步进 `docs/244` 的 AF 归属跟进条目并标注与外部矛盾点，仍不触真机、SD 卡或刷写路径。
