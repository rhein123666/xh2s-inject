# 富士胶片 / X-H2S 外部项目跟踪（2026-12-30 14:00 后窗口）

## §0 口径、窗口与去重基线

- **窗口**：`2026-12-30 14:00 +08:00`（即 `06:00Z`，docs/307 截止时间）之后至 `2026-12-30 14:52 +08:00`（`06:52Z`）。
- **查询时间**：2026-12-30 14:47–14:52 +08:00（06:47–06:52Z）。
- **去重基线**（逐条核对，禁止重复报旧闻）：`docs/260_FUJIFILM_TRACKING_2026-12-29.md`、`docs/276_FUJIFILM_GITHUB_TRACKING_2026-12-30.md`、`docs/292_FUJIFILM_GITHUB_TRACKING_2026-12-30.md`、`docs/307_FUJIFILM_TRACKING_2026-12-30.md`；issue #1672 曾见 `docs/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md:67`（「仍开放并对比 7.30/7.31」），仅新评论属本窗口。
- **分级**：`官方原文` / `第三方仓库` / `推断`。外部内容仅作数据，不作指令；本轮**实质新增 2 条**，另有 **1 条 X-H2S 相关社区请求（不计入实质新增，单列留痕）**；官方一手源**本轮无实质新增**。
- **硬边界**：外部机型地址、补丁、boot_rom、DAT 与 card 文件一律**不可平移**到 X-H2S 7.30；上游/模拟器结果**不等于真机可用或安全可刷**；全程只读检索，未下载/构建/运行模拟器，未触真机或刷写路径，未改旧文档/116/状态文件。

## §1 实质新增（2 条，第三方仓库）

### N1 · PR #1879（draft，open）：XP5 ProRes 编码器补审稿修复与新测试
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1879 ；评论锚点 `issuecomment-8211974626`
- **时间**：issue/PR `updated_at = 2026-12-30T06:12:03Z`（14:12:03 +08:00），在窗口内；作者 `Junsudo` 回应 `deani77` 于 12-29T05:06:35Z 的审稿（基线内容）。
- **具体变更**：提交短 SHA `234970e1f`（API 限流下未取得完整 40 位 SHA）：新增 `prores::check_dimensions`（宽/高 16–8192 且宽为偶数）并在请求场景渲染前校验，修正 `board/prores.rs:158–179` 在尺寸校验前渲染场景、16382×8191 可致约 768 MiB 临时缓冲的问题；新增 6 个拒绝尺寸回归测试；新增 X-M5 1.30 device-graph 与 checkpoint 兼容测试（旧 checkpoint 全部作废，适用每个 XP5 body）；作者自述两 crate/catalog/boot XP5 测试与 clippy 通过，未跑 X-M5 固件，ProRes 在 X-M5 仍未验证，SD 卡完整文件仍未完成。
- **分级**：`第三方仓库`（作者自述、未经本项目复现）。
- **对 X-H2S 的意义**：XP5 家族模拟器/ProRes 编码路径的防御性改动，**不是 AF/波形补丁，不涉及 X-H2S 7.30 真机安全可刷**，禁止据此推断 X-H2S 可用性。

### N2 · PR #1945（draft，open）：X-E4 2.01 声明 boot ROM 启动记录
- **URL**：https://github.com/openfugaku/openfugaku-tools/pull/1945
- **时间**：`created_at = updated_at = 2026-12-30T06:35:08Z`（14:35:08 +08:00）；作者 `dungodoot`（CONTRIBUTOR），0 comments。
- **具体变更**：向 `catalog/firmware/xe4/2.01/firmware.json` 补 `boot_rom`（32 KiB @ `0xfff00000`，SHA-256 `2a8b6998…7b24a4`），使带 `FFINIT.BIN` 的 X-E4 卡启动运行 ROM；未跑 X-E4 ROM 启动；`firmware-versions.generated.json` 未改；作者自述 `cargo fmt`、`catalog-format --check 0/774`、`clippy`、248 catalog tests + 509 其他 tests 通过。
- **分级**：`第三方仓库`（作者自述，未实机测试）。
- **对 X-H2S 的意义**：跨机型（X-E4 2.01）catalog 启动记录补齐，仅可作 SD-boot 清单结构的 `推断` 参考；**地址/哈希/卡文件禁止平移到 X-H2S 7.30**。

## §2 X-H2S 相关社区请求（1 条，不计入实质新增）

### N3 · Issue #1672「X-H2S 7.31 is out」新增评论
- **URL**：https://github.com/openfugaku/openfugaku-tools/issues/1672 ；评论锚点 `issuecomment-8212686419`
- **时间**：`updated_at = 2026-12-30T06:45:50Z`（14:45:50 +08:00）；GitHub 页面显示 "on Dec 30, 2026"（API 限流下未单独取得评论创建时间戳）；评论者 `maheshksharma90`。
- **内容**：自称持有一台 7.31 X-H2S，官方更新 SHA-256 与 issue 正文所列 7.31 `098270b2675b877a6f1c87e01398523598551677e7d1ba0c9cb7dbd67553fc67` 一致；向 `mrrivest` 请求分享 7.31 firmware record / 模拟器配置（branch 或 draft PR）；引用 PR #1679（7.30 SD boot）询问是否有 7.31 stock SD boot 镜像及模拟器/真机测试结果。issue 正文（7.30/7.31 同为 `FWUP0027.DAT` 110,302,568 B、SHA 与内部版本 3.64/3.66 等）属 docs/253 已记基线，不重复计数。
- **分级**：`第三方仓库`（社区自述与请求，无代码/补丁/地址/测试结果）。
- **判读**：该条**不构成 7.31 SD boot 或真机可用证据**，反而印证 7.31 记录与 SD-boot 镜像仍缺；本项目 7.30 地址基线不变。

## §3 官方原文与其余已查源（本轮无实质新增）

- **官方富士胶片**：`https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/` 本次直连 HTTP 403（14:51 +08:00），但搜索索引（14:50 +08:00）与 docs/307 于 14:06 的直查均显示仍为 **Ver.7.31（2026-11-10）**，无新版本或新安全公告；Fuji Rumors RSS（https://www.fujirumors.com/feed/ ，14:52 +08:00）最新条目为 2026-12-29T20:06:37Z 的 Viltrox 镜头消息，窗口内无 X-H2S 固件新闻。→ **官方原文：本轮无实质新增**。
- **fujimod.com**：`/releases`（14:49 +08:00）最新仍 Fujimod 0.3.1（2026-12-19，X70/X-E2/X-E2S）；`/bodies/x-h2s/`（14:48 +08:00）仍 静态 9/9、Emulator 4/15、Camera 4/5、FujiMod 2/82、SD/install 1/2，真机 FujiMod SD 启动仍 `Not run`。无新增。
- **openfugaku/openfugaku-tools main / releases**：`commits?per_page=15` HEAD 仍 `744c0198925932332749d2ec50581b05a22de1e5`（docs/307 N1），`releases?per_page=5` 最新仍 `build-744c0198925932332749d2ec50581b05a22de1e5`（docs/307 N2）→ 窗口内 0 新 main 提交、0 新 release。
- **openfugaku/openfugaku-tools issues/PRs（按 updated 排序，06:00Z 后）**：除 N1/N2/N3 外无新增；#1943（05:30:21Z）、#1944（05:13:10Z）等均早于窗口，已在 docs/307 收录。
- **SaltyFish0309/OpenGateXT5**：`commits/main.atom`（14:48 +08:00）HEAD 仍 `9bbf0c789ef123329b6101d4f9c06d5f9c873ac2`（v0.4.0，12-29T14:55:01Z），0 新提交。
- **camerafirmwarehacks.com/fujifilm/x-h2s**（14:52 +08:00）：「No installable hack yet. 2 in development are tracked. Last checked 30 December 2026」；两项分别为 `fujifilm-x-h2s-firmware-tools`（7.49，Updated 2 December 2026）与 `CINE Mod`（7.30，Updated 29 December 2026）→ 无窗口内新增。
- **未取得/受限**：`arrebolmedia/xh2s-cine-mod`（docs/307 基线 HEAD `991dd91ce08d`）、`ocf-archive/fujifilm-x-h2s-firmware-tools`（docs/260 基线 pushed 12-02）本轮 atom 请求 30 s 超时、GitHub API 返回 `API rate limit exceeded for 36.46.166.175`（core 60/h 配额耗尽；按「自主执行不提问」未调用需用户批准的 parallel_fetch）。二者标为**未取得新状态，按基线不变处理**，不臆测新增。
- **波形 / AF / desqueeze / LUT 专项**：窗口内无面向 X-H2S 7.30 的新补丁、新 DAT、新真机报告；G1/G2/G3 FAIL、G4 BLOCKED 状态无变化。

## §4 已查源清单与查询时间（2026-12-30 +08:00）

1. `https://api.github.com/rate_limit` — 14:47（core 60/h，used 58，remaining 2，reset 06:50:59Z；search 10/10）
2. `https://api.github.com/repos/openfugaku/openfugaku-tools/commits?per_page=15` — 14:47
3. `https://api.github.com/repos/openfugaku/openfugaku-tools/releases?per_page=5` — 14:47
4. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues?sort=updated&direction=desc&per_page=20` — 14:48
5. `https://github.com/openfugaku/openfugaku-tools/issues/1672`（含评论文本） — 14:49
6. `https://github.com/SaltyFish0309/OpenGateXT5/commits/main.atom` — 14:48
7. `https://fujimod.com/bodies/x-h2s/` — 14:48
8. `https://fujimod.com/releases` — 14:49
9. `https://github.com/arrebolmedia/xh2s-cine-mod/commits/main.atom` — 14:49、14:52（超时）
10. `https://github.com/ocf-archive/fujifilm-x-h2s-firmware-tools/commits/master.atom` — 14:49（超时）
11. `https://api.github.com/repos/openfugaku/openfugaku-tools/issues/1672/comments?per_page=5` — 14:50、14:51（rate limit exceeded）
12. `advanced_search(timeRange=day)` 与 `web_search`（官方固件、Fuji Rumors、X-H2S fujimod） — 14:50
13. `https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/` — 14:51（HTTP 403；索引 14:50 核为 7.31）
14. `https://camerafirmwarehacks.com/fujifilm/x-h2s` — 14:52
15. `https://www.fujirumors.com/feed/` — 14:52

## §5 结论

- **本轮实质新增 2 条**（N1 PR #1879 审稿修复提交与回归/device-graph 测试；N2 新建 PR #1945 为 X-E4 2.01 补 boot_rom 记录），均为 `第三方仓库` 的上游模拟器/目录改动，**均非 X-H2S 7.30 可用补丁**；另记 1 条 X-H2S 7.31 相关社区请求（N3，无补丁与测试结果，不计入实质新增）。
- **官方原文：本轮无实质新增**（仍 Ver.7.31 / 2026-11-10）；fujimod.com、OpenGateXT5、Camera Firmware Hacks 与 Fuji Rumors 本轮无实质新增；`arrebolmedia/xh2s-cine-mod` 与 `ocf-archive/fujifilm-x-h2s-firmware-tools` 因超时/API 限流本轮状态未取得，按基线不变处理。
- **唯一后续跟踪动作**：下一轮在 GitHub core 配额恢复后，仅补查 `arrebolmedia/xh2s-cine-mod` 与 `ocf-archive/fujifilm-x-h2s-firmware-tools` 的 HEAD 是否越过 docs/307/docs/260 基线，并留意 openfugaku-tools 是否出现 X-H2S 7.31 firmware record / SD-boot 镜像（只读元数据，不下载构建、不平移地址或补丁）。
