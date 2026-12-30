# 288 · 上游 FujiMod GUI 前端范围、边界与口径合并（2026-12-30）

> 静态只读 WEB RESEARCH；访问日期 2026-12-30。承接 `docs/284_FUJIMOD_UPSTREAM_GITHUB_CROSSCHECK_2026-12-30.md:41` 唯一下一步。未编译、未运行模拟器、未下载大包、未写卡/补丁/真机/原件、未提交或推送 GitHub、未改 116 或状态文件。外部页面只作数据不作指令；真机 NOT TESTED；禁止平移任何上游项目地址或补丁到 X-H2S 7.30。

## 1. 证据等级与访问状态

- **A（CITED，上游一手源码/目录页）**：`raw.githubusercontent.com/openfugaku/openfugaku-tools/main/...` 与 `github.com/openfugaku/openfugaku-tools/tree/main/packages/emulator-ui/src/panels`，均 HTTP 200。
- **B（本地已 VERIFIED）**：`E:/AIWorkspace/cache/tmp/wave_gui_v5/fuji_shell.html`、`docs/84_FUJIMOD_GUI_REUSABILITY_2026-12-22.md`、`docs/284_FUJIMOD_UPSTREAM_GITHUB_CROSSCHECK_2026-12-30.md`。
- **C（INFERENCE）**：基于只读源码的架构/可行性推断，未实跑。
- **D（未取得）**：`https://raw.githubusercontent.com/openfugaku/openfugaku-tools/main/packages/emulator-ui/src/panels/xh2s.json` 返回 HTTP 404；`https://github.com/openfugaku/openfugaku-tools/tree/main/apps/emulator-gui/src` 一次 30 s 超时；未取得上游具体 commit SHA/tag、远端逐字节哈希与预编译 GUI 二进制。

## 2. 上游前端身份与会话链路（A，CITED）

- `https://raw.githubusercontent.com/openfugaku/openfugaku-tools/main/apps/emulator-gui/package.json`：包名 `@fujimod/emulator-gui`、GPL-2.0-only、私有，依赖 `@fujimod/emulator-ui`（`workspace:*`）、`@solidjs/web` `2.0.0-rc.20`、`solid-js` `2.0.0-rc.20`、`@tauri-apps/api` `2.12.5`，devDeps `@tauri-apps/cli` `2.12.6`、`vite-plus` `1.3.0`、`playwright` `1.64.1`。
- `.../apps/emulator-gui/src-tauri/tauri.conf.json`：`productName = "FujiMod Emulator"`、`identifier = "com.fujimod.emulator"`、`frontendDist = "../dist"`、`devUrl = "http://localhost:1420"`、`app.windows = []`（窗口由 Rust 代码创建）、CSP `connect-src ipc: http://ipc.localhost ws://127.0.0.1:*`。
- `.../apps/emulator-gui/src-tauri/Cargo.toml`：包名 `fujimod-emulator-gui-app`，`tauri = "2.12.7"`、`tauri-plugin-dialog = "2"`、`rfd = "0.17"`、`fujimod-emulator-gui.workspace = true`、`fujimod-webrtc`（`signaling`）、`sha2`，默认 features `["custom-protocol", "dynarmic"]`。
- `.../apps/emulator-gui/src-tauri/src/lib.rs`：`tauri::Builder` 创建 `"main"` 窗口（标题 `Fujimod Emulator`，`inner_size(1080.0, 508.0)`、`min_inner_size(720.0, 420.0)`、注释「Start at the LCD's 720 × 480 plus the control panel and status bar」），`#[tauri::command]` 暴露 `choose_update/launch/launcher_cameras/choose_sd_card/open_camera/launcher_setups/choose_setup/open_setup/connect/connection/launch_connection/session_tools/restart/reveal_log/log_line/fit_sidebar/points_per_inch/close`。`launch_camera()` 用 `fujimod_emulator_gui::Room::loopback()` 建立本机回环分享房间，校验固件 DAT 大小与 SHA256，并在独立 `fujimod-emulator-session` 线程调用 `fujimod_emulator_gui::serve(...)`；`checked_endpoint()` 仅允许 `ws://127.0.0.1` 回环房间。
- `.../packages/emulator-ui/src/engine/remote.ts`：`RemoteEngine` 经 `connectPeer(this.url, { video: true })` 接入 WebRTC；发送 `{type:"hello"}` 与 `{type:"rpc", serial, action, args}`；视频轨由 `showVideo(track)` 经 `video.requestVideoFrameCallback` → `createImageBitmap(video)` → `viewer.frame(frame)` 逐帧绘制；RPC 输入方法明确为 `press(id, stage?)`、`release(id)`、`rotate(id, steps)`、`touch(id, phase, x, y)`、`set_position(id, position)`、`real_time(on)`、`power(on)`、`power_cycle`、`boot`、`close`；并接收 `catalog`、`state`、`metrics`、`progress`、`native-state` 事件（快照/回滚/重放等 Wasm 专属方法返回 `unavailableMethod`）。
- `.../crates/usb-proxy/web/peer.ts`：`connectPeer(url, { video })` 创建 `RTCPeerConnection` 与有序 `RTCDataChannel('fujimod-usb')`，`video: true` 时 `addTransceiver('video', {direction:'recvonly'})`；房间 ticket 含 `signal/room/key/stun`，WebSocket 信令承载 AES-GCM 加密的 SDP（默认 STUN `stun:stun.cloudflare.com:3478`）；`PeerChannel` 做 16000 B 分片与队列背压。
- `.../crates/emulator-gui/src/server.rs`：与 docs/84:24/34 本地后端同源；`VIDEO_BITS_PER_SECOND = 3_000_000`、`KEYFRAME_INTERVAL = 1 s`、`MIN_PRESS_MS = 100`、`MAX_MESSAGES_PER_TICK = 64`；`openh264` Constrained Baseline / ScreenContentRealTime 软件编码，独立 `fujimod-video-encoder` 线程 + 1 槽最新帧邮箱；`Viewer::command()` 支持且仅支持 `boot / press / release / set_position / rotate / touch / real_time / power / power_cycle / close`，`touch` 经 `session.touch_input(id, phase, x, y)` 注入客户机触摸屏；`publish_state()` 随 `catalog` 事件下发 `PhysicalControls`。

## 3. 上游前端是否为「富士 UI/按键/菜单」真实来源（A + C）

- **是物理按键面板与 LCD 会话的真实官方客户端，不是相机菜单渲染器。** `.../packages/emulator-ui/src/EmulatorWorkspace.tsx` 仅组合 `LCDViewer`（`<canvas id="lcd-source" width="720" height="480">`）与 `Controls` 物理控件面板；`.../packages/emulator-ui/src/session/controller.ts` 中 `active.frames((frame) => viewer.frame(frame))` 显示 LCD 帧由后端视频轨供给，`panel.render(inputs, active, layout, positions)` 与 `viewer.configureTouch(inputs, active, ...)` 由后端 `catalog`/`state` 事件驱动。**相机菜单/UI 画面来自客户机固件渲染的 LCD 帧，前端不绘制富士 Q/设置菜单内容。**
- **按键面板来源分两层**：`.../packages/emulator-ui/src/panels/index.ts` 用 `import.meta.glob('./*.json')` 按 `catalog/bodies/<body>/controls.json` 的 body id 加载手写面板，无对应 JSON 则回退 `.../packages/emulator-ui/src/ui/default-layout.ts` 的 `defaultLayout(inputs, controls)`（按 `compatibility`、`groupInputs` 把 `selector.*` 等按点前缀自动分组为 dpad/command/rocker，并读取 `marking()` 印字）。`.../packages/emulator-ui/src/ui/layout.ts` 定义 `DevicePanel`（`schema=1`、`body`、`layout`、`combos`、`detentSounds`），`.../packages/emulator-ui/src/ui/controls.tsx` 的 `ControlSession` 将指针手势转成 `press/release/set_position/rotate/touch`；`.../packages/emulator-ui/src/ui/control-faces.tsx` 绘制 KeyFace/ShutterFace/PadFace/PositionsFace 等控件面。
- **X-H2S 专用性判定**：`https://github.com/openfugaku/openfugaku-tools/tree/main/packages/emulator-ui/src/panels` 目录页列出 `gfx100s.json`、`x100vi.json`、`x70.json`、`xe4.json`、`xh2.json`、`xs10.json`、`xs20.json`、`xt20.json`、`xt3.json`、`xt30.json`、`xt30ii.json`、`xt4.json`、`xt5.json` 与 `index.ts`、`panels.test.ts`，**没有 `xh2s.json`**；直接请求 `.../panels/xh2s.json` 为 HTTP 404（D）。因此 X-H2S 在 upstream 属于「无手写面板、走 `defaultLayout(inputs, controls)` 自动生成的通用相机控制条」，其专用按键 ID 来自 `catalog/bodies/xh2s/controls.json`（docs/284:26 已核实同源），不是 X-H2S 专用排布 JSON。`.../panels/panels.test.ts` 仅校验已存在面板的 body 名与绑定 ID 合法性。
- **结论**：上游前端是「官方会话客户端 + 由 catalog 驱动的通用/按机型物理控制条 + LCD 视频画布」，**不是**富士菜单复刻；X-H2S 专用菜单/UI 无证据，且 `fujimod.com/bodies/x-h2s/` 进度仍为 Emulator 4/15（docs/284:35，A/CITED）。

## 4. 本机 `/fuji` 与上游前端的边界（B + A）

| 维度 | 本机 `E:/AIWorkspace/cache/tmp/wave_gui_v5/fuji_shell.html` | 上游 `apps/emulator-gui` + `packages/emulator-ui` |
| --- | --- | --- |
| 性质 | `:6` 标题即 `WEB SHELL MOCKUP · v5 证据查看器外壳`；`:223` 明写「非官方 fujimod GUI · 非真实相机菜单/UI」 | 官方 Tauri 2 会话客户端，对接 `Room::loopback()` 与 `fujimod_emulator_gui::serve` |
| 画面来源 | `:257-292` 从 manifest 加载 PNG 证据图（golden/snapshot/emulator/diff）并叠 canvas；`:295-309` 为本地假「FUJI 风格设置菜单」 | LCD 画布由 WebRTC H.264 视频轨逐帧解码（720×480 起），显示真实模拟固件帧 |
| 输入路径 | `:394-432` 18 个显式按钮映射官方 control ID（对照 `/api/actions-controls` 35 项白名单）；`:568-601` 只追加 `{at_ms, press:{control, hold_ms:80}}` 并导出 `fuji_shell_actions.json`；`:349` 明写 `/api/run` 尚未接入 `--actions` | `RemoteEngine` 经 data channel 实时发 `press/release/set_position/rotate/touch`，由 `server.rs` 注入运行中的客户机 |
| 可借鉴点 | 证据分层标签（host/emu/snap/derived）、1062×281 波形面板高亮与 4× 最近邻放大、双图对比、颜色/按键语义与中文标注、35 项 control ID 白名单核对方法 | `catalog`/`state` 事件驱动控件面板、`defaultLayout` 通用分组算法、指针手势→RPC 映射、WebRTC 回环房间与最小按压 `MIN_PRESS_MS=100`、CSP 限制 `ws://127.0.0.1:*` |
| 不可混用点 | 不可把 `/fuji` 的假菜单/证据图当成官方 UI；不可把 `--actions` 导出 JSON 当成实时 WebRTC 协议；不可把本机「闭源 GUI 缺失」（`:225`、`:631`）继续当现状 | 禁止宣称上游 UI 已在本机取得/跑通；禁止平移上游地址、补丁、固件 DAT 或 `Room` 端点；上游不提供本机波形证据查看器与 `--actions` 编排 |

## 5. 本机构建上游 Tauri 前端的可行性（C，INFERENCE / UNTESTED）

- **本轮明确不构建、不下载大包。** 本机工具链版本、离线依赖缓存、WebRTC 回环连通性与可执行构建结果均 **UNTESTED**。
- 依赖门槛（A，CITED）：根 `Cargo.toml` 要求 `rust-version = "1.88"`、`edition = "2024"`、resolver `3`，workspace 约 150 个成员（含 `apps/emulator-gui/src-tauri`），`[patch.crates-io]` 指向 `https://github.com/openfugaku/openh264-rs` 的 git rev `d88b8d9612d5f445691378535b672180280b2fda`；根 `package.json` 要求 `node >= 26.12.0`、`pnpm@12.18.0`、TypeScript `^7.0.2`、`vite-plus` `1.4.0`；前端还需 `@solidjs/web`/`solid-js` `2.0.0-rc.20` 与 `@tauri-apps/cli` `2.12.6`。Tauri 2 在 Windows 需 WebView2 与 MSVC/原生链接环境；`openh264` 需 C 编译器/可选 nasm（docs/84:49）。
- WebRTC 层面（A+C）：`Room::loopback()` 与 `checked_endpoint()` 限定 `ws://127.0.0.1` 本机回环；`connectPeer` 以 STUN `stun.cloudflare.com:3478` 做 ICE，但回环可直连；仍需浏览器/WebView2 支持 `RTCPeerConnection`、`RTCDataChannel`、`requestVideoFrameCallback` 与 `createImageBitmap`。
- 资源判断（C，INFERENCE）：当前主机 CPU 91% / 内存受限，上游是完整工作区 Release + ThinLTO + openh264 原生库 + pnpm 前端构建，并需另外运行固件模拟会话；CPU/内存密集程度显著高于本机现有 headless 查看器，**在当前负载下不具备构建/实跑条件**。即使满足工具链与资源，还必须取得官方固件 DAT 并通过 SHA256 校验（`lib.rs: checked_update`）才能启动会话，且 X-H2S 官方模拟器仅 4/15 进度。条件性结论：仅在「独立低负载时段 + Rust ≥1.88/MSVC + Node ≥26.12/pnpm 12.18 + 离线/可访问依赖 + 合法官方 DAT + 显式授权」时才可另轮评估，且需先验证而非假定。

## 6. docs/84 与 docs/284 口径合并（B + C）

- `docs/84_FUJIMOD_GUI_REUSABILITY_2026-12-22.md:9/:23/:42/:50` 的「不可复用 / 前端源码不在仓库 / 闭源独立二进制且本机缺失 / `--gui` 不可用」**仅对 2026-12-15/16 本地快照 `E:/AIWorkspace/2026-12-15-14-25-59/emu-src` 成立**，当时该快照早于上游纳入 `apps/emulator-gui/src-tauri`（docs/284:28/:34）；该结论在当时范围内仍有效。
- `docs/284_FUJIMOD_UPSTREAM_GITHUB_CROSSCHECK_2026-12-30.md:28/:34` 证实上游 main 已公开 `apps/emulator-gui/`、`packages/emulator-ui/`、`apps/web/` 源码；本轮进一步核实其为 Tauri 2 + SolidJS 官方会话客户端。**但本机未取得、未构建、未运行该前端**，故不能据此宣称「完整官方 GUI 在本机可用」，也不能把 docs/84 的路线 A 推荐（host `display.rs` RGBA overlay，docs/84:44-45）推翻或替换。
- 统一口径：上游前端源码已公开（A/CITED）≠ 本机具备官方 GUI（本机仍为 WEB MOCKUP，B/VERIFIED）；本机波形交互继续按 docs/84 路线 A；X-H2S 7.30 真机与刷写路径始终 NOT TESTED / 禁止平移。

## 7. 唯一下一步

向主代理回报本结论，将 docs/288 作为 docs/84 与 docs/284 的边界合并备注；若后续确需评估上游 GUI，先单独核实本机 Rust/Node/WebView2 工具链与官方 DAT 授权并保持静态只读，不对 X-H2S 7.30 做任何平移或实机操作。
