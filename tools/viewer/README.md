# tools/viewer · 本机波形证据查看器（文本源码，仅离线研究）

> 源码来自本机 `E:/AIWorkspace/cache/tmp/wave_gui_v5/`（`fuji_shell.html` 1108 行、`server.py` 464 行），仅同步文本源码；**不含** `assets/*.png`、`dynamic/frames/*.bmp`、`dynamic/dynamic.html`、`runs/`、`golden`、camera JSON、patch TOML、模拟器二进制或任何卡镜像/原件。默认监听 `http://127.0.0.1:49773`（Python stdlib + Pillow）。`server.py` 使用 `RUN_LOCK=threading.RLock()` 修复 `start_run` 持锁调用 `snapshot_state()` 造成的自死锁，并以 `409` 互斥避免并发启动模拟器。

## 路由与口径

- `/`（同 `/index.html`、`/fuji`）：**WEB MOCKUP 仿富士外壳**，仅查看器外壳与证据展示，按键只改查看器状态并导出 `--actions` 编排 JSON，**不驱动固件、不是官方 fujimod GUI、不是真实相机菜单/UI**。
- `/classic`：旧证据检视页。
- `/dynamic`：**HOST ALGORITHM PREVIEW**（离线整数算法复现的 24 帧动态风景预览），不是模拟器帧、不是真机画面。
- `/api/actions-controls`：X-H2S `controls.json` 官方白名单（源快照只读映射）；`/api/run`：仅 `boot --patch` headless，默认 8 s guest / 720 s wall（外层 `timeout 780`），**当前未接入 `--actions`**，与实时相机控制无关。

## 边界

真实按键 `--actions` 的固件逻辑键名映射（`DISP_B`/`EXE_M`/`UP`/`DOWN`/`S1`/`S2` 等）见 [docs/285](../docs/internal/285_OFFICIAL_ACTIONS_PROBE_PLAN_2026-12-30.md)；上游 GUI 前端源码范围见 [docs/288](../docs/internal/288_UPSTREAM_GUI_FRONTEND_SCOPE_2026-12-30.md)；动态风景通路与预览边界见 [docs/289](../docs/internal/289_DYNAMIC_LANDSCAPE_LIVE_WAVEFORM_2026-12-30.md)。

**禁止把本页/本源码当作官方 GUI、G3 PASS 或真机证据；EMULATOR ONLY / 真机 X-H2S NOT TESTED，不可用于刷写。**
