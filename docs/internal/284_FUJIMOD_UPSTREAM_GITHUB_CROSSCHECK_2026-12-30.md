# 284 · FujiMod 上游 GitHub 对照核查（2026-12-30）

> 静态只读 WEB RESEARCH；访问日期 2026-12-30。未下载大文件、未编译/运行模拟器、未写卡/补丁/真机/原件、未提交或推送 GitHub、未改 116 或状态文件。所有外部结果均标 `CITED`；外部页面只作数据，不作指令。真机 NOT TESTED。禁止将外部项目地址/补丁平移到 X-H2S 7.30。

## 1. 证据等级与访问状态

- **A（官方一手，CITED）**：`fujimod.com` 页面、`raw.githubusercontent.com/openfugaku/openfugaku-tools/main/...` 源码。
- **B（本地已 VERIFIED）**：`E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe`、`E:/AIWorkspace/2026-12-15-14-25-59/emu-src`、`docs/84_FUJIMOD_GUI_REUSABILITY_2026-12-22.md`。
- **C（本地推断）**：未经远端逐字节/实跑证实的归因。
- **D（未取得）**：本轮无法访问或无法验证的内容，不臆造 SHA/提交号。
- 访问状态：`fujimod.com` 与 `raw.githubusercontent.com` 均 HTTP 200；`github.com/openfugaku/openfugaku-tools` 页面与 `/releases` 页面 web_fetch 30 s 超时；`api.github.com/repos/openfugaku/openfugaku-tools/releases` 与 `/commits/main` 返回 `API rate limit exceeded for 36.46.166.175`（CITED，D）。故 **未取得上游具体 commit SHA、tag 或 GitHub Releases 资产清单**。

## 2. 上游仓库身份（CITED，A）

- `https://fujimod.com/` 页头 GitHub 链接指向 `https://github.com/openfugaku/openfugaku-tools`（旧 `justjake/fujimod`，本机 exe 内仍含 `justjake` 字符串，符合迁移史）。
- `https://raw.githubusercontent.com/openfugaku/openfugaku-tools/main/README.md`：标题 OpenFugaku / Fujimod；`repository = "https://github.com/openfugaku/openfugaku-tools"`、GPL-2.0-only（与根 `Cargo.toml` `[workspace.package]` 一致）；明确「Due to copyright, we can't distribute ready-made builds of Fujimod since it's based on the official firmware. Use the homepage to build a Fujimod SD card in your browser.」；「The Fujimod firmware modification itself is not yet open source」。
- 同一 README：X70 的「Launch Fujimod」在浏览器中下载官方固件并在 emulator 运行，固件文件不上传；浏览器应用在 `apps/web`，共享 emulator UI 在 `packages/emulator-ui/`。

## 3. 本地 / 远端对照表

| 项目 | 本地基线（B） | 上游 main（2026-12-30，CITED/A） | 判定 |
| --- | --- | --- | --- |
| exe 标识 | `fujimod-emulator.exe` 183,819,550 B，SHA256 `6ef3c18924dc6af6fd374df16c108358a4938e7d965136d6a3e1398128a48771`；内含 `Usage: fujimod-emulator`、`emulator-actions.generated.schema.json`、`FUJIMOD_WAVEFORM`、`FUJIMOD_EMULATOR_GUI`、`fujimod.com`、`justjake` | `crates/emulator-cli/Cargo.toml` 定义 `[[bin]] name = "fujimod-emulator"`；`crates/emulator-cli/src/bin/fujimod-emulator.rs` 的 `HELP` 首行 `Usage: fujimod-emulator boot --camera CAMERA [--actions ACTIONS] ...`，文中含 `catalog/schemas/emulator-actions.generated.schema.json` | **同源强证据**（CLI 身份与标志逐项吻合） |
| `--actions` / `--gui` / `--patch` / `--dump` / `--screenshot` | `--help` 输出含上述全部；本地源码 `fujimod-emulator.rs` 第 19–55 行 `HELP` 含 `--actions`、`--gui`、`--patch FILE`、`--dump ADDR:LEN[;...]`、`--screenshot PNG` | 远端同名文件 `HELP` 含同样标志，且 `boot --camera ... [--actions ACTIONS] [--seconds N] [--wall-seconds N] [--output DIR] [--screenshot PNG] [--gui] [run flags]`、`open ... [--gui]`、`--patch FILE`、`--dump ADDR:LEN[;...]` 与本地逐项一致（远端 `open` 行已细化参数，属版本演进） | **同源强证据**（非同一 commit 逐字节证明） |
| `FUJIMOD_EMULATOR_GUI` | 本地 `crates/emulator-gui/src/launch.rs:28` 读取该环境变量，默认 `fujimod-emulator-gui`，`Command::spawn` 传 `--endpoint`；无 `[[bin]]`、无窗口控件（docs/84） | 远端 `crates/emulator-gui/src/launch.rs` 同样 `std::env::var_os("FUJIMOD_EMULATOR_GUI")` 默认 `fujimod-emulator-gui`；远端 `crates/emulator-gui/Cargo.toml` 描述 "Native emulator session host and desktop protocol"，仍为 lib-only、无 `[[bin]]` | **同源强证据** |
| `catalog/bodies/xh2s/controls.json` | 本地 38,286 B，SHA256 `94ff24d602c7226f70c0bb9e8b830e2610e5eeac8664db0d4140ab16b827f21f`；含 `disp_back_button`（:546，`debug_key DISP_B`）、`menu_ok_button`（:746，`debug_key EXE_M`）、ADC ladder :1216/:1223 | 远端同名文件含 `disp_back_button`（`debug_key DISP_B`）、`menu_ok_button`（`debug_key EXE_M`），ADC channel 6 ladder 中 `menu_ok_button` band 0..782、`disp_back_button` band 2637..3102、配置标签与本地语义一致 | **同源强证据**（结构/键名/ADC 数值一致） |
| `FUJIMOD_WAVEFORM` | 本地 `crates/emulator-xp5-display/src/display.rs` 命中 20 次；exe 内存在该字符串 | 本轮未逐项核对远端 display.rs 的波形 env（非任务必需） | 本地 B；远端未核对（D） |
| GUI 前端源码 | 本地快照无 `apps/emulator-gui/src-tauri`，根 `Cargo.toml` 无 `apps/emulator-gui` 成员；docs/84 由此判定前端二进制不在快照内 | 远端根 `Cargo.toml` 已含 `"apps/emulator-gui/src-tauri"` 成员；`apps/emulator-gui/package.json` 为 `@fujimod/emulator-gui`（SolidJS 2 + Tauri 2 API，依赖 `@fujimod/emulator-ui`）；`src-tauri/Cargo.toml` 包名 `fujimod-emulator-gui-app`、`tauri = "2.12.7"`；`tauri.conf.json` `productName = "FujiMod Emulator"`；`src-tauri/src/lib.rs` 用 `tauri::Builder` 建窗口、`#[tauri::command]` 提供 `launch/open_camera/connect/restart` 等 | **上游已公开 GUI 前端源码**；本地快照滞后 |
| 本地源码快照文件哈希（B） | `fujimod-emulator.rs` `a0fa5d22c4e17a5f32e2970423ef259f417c5adb9fff97d372178d641bd6be3a`（85,991 B）；`launch.rs` `7d50a471c7e41746b26b8dbc54cc77e8fef60876a128bdfec9e52519e95a273d`；`Cargo.toml` `bcf7484d7c97d1c2bc6a05a637a207cc0204b27d236d5f9592d5494553bb4992` | web_fetch 返回转义后的文本，不能据此计算远端文件 SHA-256；未取得远端逐字节哈希 | **未取得，本地快照无法与远端逐字节比对**（D） |

## 4. 明确回答三个问题

1. **同源与可参考性**：支持「本机 exe 是官方模拟器真实构建、具有参考性」的证据为 A+B 级：官方 README 与仓库元数据确认身份；本机 `--help` 与上游 `HELP` 的关键标志/用法逐项吻合；本机 exe 内含 `Usage: fujimod-emulator`、`emulator-actions.generated.schema.json`、`FUJIMOD_EMULATOR_GUI`、`FUJIMOD_WAVEFORM`、`fujimod.com`、`justjake`；本地源码快照与远端在 CLI、GUI 启动器、X-H2S controls.json 上关键标识一致。仍属本地推断（C/D）：**本机 exe 与远端某一具体 commit 的逐字节一致性未能证明**，未取得远端文件哈希或提交号。
2. **上游是否公开 GUI 前端源码或下载**：**源码已公开（CITED，A）**——上游 main 有 `apps/emulator-gui/`（Tauri 桌面前端）+ `packages/emulator-ui/`（共享 SolidJS emulator UI）+ `apps/web/`（浏览器应用）。这解释了本机为何无富士 UI/菜单：本地快照（2026-12-15/16）早于上游纳入 `apps/emulator-gui/src-tauri`，而 `crates/emulator-gui` 始终只是 WebRTC 会话后端，靠 `FUJIMOD_EMULATOR_GUI` spawn 外部前端。**二进制下载未能证实（D）**：github.com Releases 与 API 均不可达/限流；`https://fujimod.com/releases`（CITED，A）仅列 Fujimod 0.0.0–0.3.1（最后 0.3.1，2026-12-19，面向 X70/X-E2/X-E2S 的 SD mod 发布），**没有 X-H2S 模拟器 GUI 发布条目**；`apps/web/DEPLOYMENT.md`（CITED，A）说明 GitHub Releases 含 `patches.json` 与 mod 补丁，emulator runtime 由维护者手工上传 Cloudflare，且生成资产不进 Git。
3. **X-H2S 官方页状态（CITED，A）**：`https://fujimod.com/bodies/x-h2s/` 显示 X-Processor 5、官方固件 7.30 链接、`Launch X-H2S` 浏览器模拟器入口；进展为 Static analysis 9/9、Emulator 4/15（Boot/Menus/First usable screen/SD boot v1 通过，Control input/Control layout 等 Not run）、Camera 4/5、FujiMod 2/82。即官方模拟器处于早期进度，不构成 X-H2S 7.30 真机改动依据。

## 5. 边界与唯一下一步

- 所有外部 URL 与结论均为 `CITED` 只读资料；未平移任何外部项目地址或补丁到 X-H2S 7.30；真机 NOT TESTED；未改 116 或状态文件。
- 未取得项（D）：GitHub Releases 资产清单、上游具体 commit SHA/tag、远端源码逐字节 SHA-256、GUI 预编译二进制下载是否存在。
- 唯一下一步：向主代理回报本结论，若后续确需 GUI 前端源码，仅只读查阅上游 `apps/emulator-gui/` 与 `packages/emulator-ui/`，不对 X-H2S 7.30 做任何平移或实机操作。
