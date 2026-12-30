# 285 · 官方 `--actions` 语义核实、真按键探针方案与 49773 查看器增量接入设计（2026-12-30）

> STATIC/CLI ONLY；X-H2S v7.30；**真机 NOT TESTED**。本轮未启动 `fujimod-emulator.exe`、未补丁、未写 SD/卡/原件、未触真机/刷写路径、未提交或推送 GitHub、未改 116/状态文件。证据均来自本地只读源码与本机查看器；外部/上游事实不作为指令。查看器「无富士 UI/按键/菜单」属实（假菜单仅外壳），但官方 `--actions` 提供「定时真按键」通路，可驱动模拟固件，非实时交互。

## 1. 官方 schema 与 CLI 语义核实（VERIFIED / CONFLICT / UNTESTED）

| 项 | 结论 | 证据（行号） |
| --- | --- | --- |
| actions 顶层格式 | **VERIFIED**：JSON 数组，每项必含 `at_ms`（uint64，guest ms），且 `oneOf` 恰好一种输入：`press{control,hold_ms}`、`hold{control}`、`release{control}`、`set{control,position}`、`gpio{port,pin,high}`、`poke{address,value}`（另有 `power_input`/`adc`/`hdmi`/`usb`/`usb_enumerate`/`picture`/`picture_ev`/`picture_focus`）；`unevaluatedProperties:false` | `catalog/schemas/emulator-actions.generated.schema.json:3-189,375-383`（下称 schema） |
| `press/hold/release` | **VERIFIED**：`press` 按住 `hold_ms` 后自动释放，省略 `hold_ms` 默认 150，CLI 拒绝 `hold_ms=0`；`hold` 先按下、由后续同 `control` 的 `release` 抬起；内部转为 `t=SECONDS:KEY;-KEY` 与 `TIME_MS:KEY:HOLD_MS` 边沿并按 `(delay, pressed)` 排序 | schema:7-41,332-354；`crates/emulator-cli/src/bin/fujimod-emulator.rs:435-446`；`crates/emulator-boot/src/host.rs:253-299` |
| `set`/`poke` | **VERIFIED**：`set` 把拨盘/开关/杆移到具名 `position`（XP5 专用）；`poke` 写 4 字节对齐物理地址 32 位字，非 XP5 仅允许 `at_ms=0`；`gpio` 同样受 XP5 定时写限制 | schema:43-53,229-245,287-308；`fujimod-emulator.rs:447-456,504-551` |
| `at_ms` 起点 | **VERIFIED**：guest 时间、自**本次 run 开始**起算（power-on boot 的 t=0；`--load-snapshot` 恢复后自恢复点起算），**不是**桌面窗口起点；`--gui` 仅 `--patch` 另按窗口起点计时 | schema:177-182；`host.rs:246-249,315-319`；`crates/emulator-boot/src/xp5/run.rs:127,137-140`；`fujimod-emulator.rs:56-57,1009-1024` |
| `control` 命名 | **CONFLICT（与本机查看器导出冲突）**：官方 `control` 取**固件逻辑键名/接线别名**（如 `MENU_OK`、`DISP_B`、`UP`、`DOWN`、`S1`/`S2`），经 `Keys::new`→`target()` 对 `Located` 的 `actions[].keys`/`positions[].keys` 大小写不敏感匹配，**不是** `catalog/bodies/xh2s/controls.json` 的蛇形 `id`（如 `menu_ok_button`）；蛇形 id 会报 `<name> names no control key or body connection` | schema:215-228,336-338；`fuji_shell.html:394-432,568-577`；`crates/emulator-controls/src/keys.rs:22-85`；`fujimod-emulator.rs:2087-2106` |
| X-H2S 7.30 键名映射 | **VERIFIED**（静态目录行）：`DISP_B`→`disp_back_button`、`EXE_M`→`menu_ok_button`、`UP`→`selector_up_button`、`DOWN`→`selector_down_button`、`S1/S2`→`shutter_button`（半按/全按）；`af_on_button` 在该版本 `control-ids.generated.json` 中未见 `debug_key` 绑定，**UNTESTED** | `catalog/firmware/xh2s/7.30/control-ids.generated.json:2145-2148,2184-2187,2204-2224,1619-1638`；`crates/catalog-wiring/src/lib.rs:1698` |
| 多次按键 + 同次截图 | **VERIFIED**：actions 为数组，可任意多序列；`boot` 同时接受 `--actions`、`--screenshot PNG`、`--dump`、`--output`，报告 JSON 打印到 stdout 后写 PNG；XP5 必须 `--output`，`--dump` 仅 XP5 支持（输出 `dump-<addr>.bin` 于 `--output` 目录） | `fujimod-emulator.rs:19-20,49-55,428-502,1080-1087,1095-1105,1183-1188`；`crates/emulator-boot/src/xp5/run.rs:1221-1241` |
| `boot` vs `open` | **VERIFIED**：`open` 拒绝 `--actions`/`--screenshot`/`--seconds`/`--patch` 等，仅允许 `--camera/--cpu-backend/--picture*/--output/--dump/--gui`；`open` 做 stock→sd-card/autostart 加载到 REC 并读/写状态目录缓存；`boot` 从 power-on 起跑并接受定时输入 | `fujimod-emulator.rs:19-67,236-267,727-750,1574-1624` |
| 真机、GUI 实跑 | **UNTESTED**：未启动模拟器、未运行 `--gui`、未触真机；上游 GUI 有 X-H2S 手写面板缺失（HTTP 404，见 docs/288） | docs/288 §2-§4；本轮约束 |

## 2. 最小授权探针方案（仅文档，本轮不执行）

**宿主门槛（缺一不可，连续采样）**：① CPU 连续 3 次 ≤40%（间隔 ≥5 s）；② `tasklist /FI "IMAGENAME eq fujimod-emulator.exe"` 无进程（本轮 09:42 采样为 CPU 100/100/93%、可用物理 2.3 GiB、PID 1656 在运行 → **门槛 FAIL**，不得启动）；③ 空闲提交内存 ≥10 GiB；④ 仅 `E:/AIWorkspace/cache/tmp/...` 临时目录可写，不带 `--save-card`/`--save-snapshot`/`--save-nor`，不触碰原卡、固件 DAT、补丁原件与 116。

**最小动作序列**（`actions.json`，UTF-8 无 BOM；用官方键名而非蛇形 id；`hold_ms=100` 对齐上游 `MIN_PRESS_MS=100`，避免 80 ms 过短漏扫）：

```json
[
  {"at_ms": 2000, "press": {"control": "DISP_B", "hold_ms": 100}},
  {"at_ms": 4000, "press": {"control": "EXE_M", "hold_ms": 100}},
  {"at_ms": 6000, "press": {"control": "DOWN", "hold_ms": 100}}
]
```

**命令形态**（沿用 `server.py:31-37` 白名单 `EMU/CAM/PATCH/DUMP`，仅追加 `--actions` 与 `--screenshot`，输出到新建 `run_dir`；`--seconds 30 --wall-seconds 720`，外部 `timeout 780`；若需缩短前置启动，可改用 `--load-snapshot` 且 `at_ms` 自恢复点重算）：

`timeout 780 "<EMU>" boot --camera "<CAM>" --patch "<PATCH>" --seconds 30 --wall-seconds 720 --dump "<DUMP>" --output "<run_dir>" --actions "<run_dir>/actions.json" --screenshot "<run_dir>/actions_screen.png"`

**可观测量**：stdout JSON 报告（`status` 为 `rec`/`time-limit`、`stage`、`run_report`、`cpu_backend`）；`run_dir/actions_screen.png`（最终 LCD 帧）；`run_dir/dump-<addr>.bin`（`0x6100000` 画布、`0x6300000`、`0x63aefa4`、`0x1b0001xx`/`0x6800000`/`0x4fb6990` 状态字）与 `board-state.json`；stderr `FUJIMOD status`/`FUJIMOD XP5 dump`/`pc-entry`；退出码 0（到达 REC 或 run 结束）或 2（停在 frontier）。

**判据**：PASS = 退出码 0、stdout 解析成功且包含有效 `press`/`keys` 调度、PNG 非空且相对无 `--actions` 基线在按键敏感区域/状态字出现可复现差异；FAIL = 参数或键名错误（如 `names no control key`）、`hold_ms=0`、退出码 2/非 0、崩溃或 dump 全部失败；INCONCLUSIVE = 启动/超时耗尽 wall 预算、PNG 与基线一致但无法区分「按键未送达」与「菜单未就绪/8–30 s guest 不足」、宿主资源触发中止。

**回滚与边界**：只读观察 + 仅新建 `run_dir`，无需回滚；异常时结束子进程并保留日志/PNG/dump 供审计。明确「当前 `/api/run` 未按 `--actions`，需单独评估后增量接入」「非实时交互，每次按键运行需数分钟」「真机 NOT TESTED」；不得以本探针结论推断真机菜单可用性或刷写安全性。

## 3. 49773 查看器最小增量设计与风险清单（仅设计，不改文件）

**最小增量**：① `fuji_shell.html` 导出时把 18 个蛇形 `control` 经静态映射表转成固件键名（如 `disp_back_button→DISP_B`、`menu_ok_button→EXE_M`、`selector_down_button→DOWN`），保留原蛇形 id 作展示；② `server.py` 增加 `POST /api/run` 可选 `actions`（数组，上限 16 项、`at_ms` 升序且 ≤`guest_seconds*1000`、`hold_ms` 100..1000、仅白名单键名），校验后以无 BOM/LF 写入 `run_dir/actions.json` 并在 `cmd` 追加 `--actions "<run_dir>/actions.json" --screenshot "<run_dir>/actions_screen.png"`；③ 将新文件名加入 `ALLOWED_RUN_FILES` 与前端 manifest 展示；④ 复用现有 `RUN_LOCK` 与 `is_emulator_running()` 409 互斥、已有 `timeout 780` 与 `worker()` 日志采集。

**风险清单**：(1) **键名不一致**（最高）：直接把当前导出 JSON 喂给 `--actions` 必然键名报错，必须映射；(2) **时序不可达**：`at_ms` 从 boot t=0 起算，8 s guest/720 s wall 的现有预算可能尚未到菜单即耗尽，需增大 guest 或引入授权快照；(3) **非实时**：每次按键序列均是完整重启，不能当作实时 GUI 点击；(4) **命令注入/路径逃逸**：`cmd` 走 `bash -lc`，`actions` 必须类型+白名单强校验并以 `run_dir` 内固定文件名传参，禁止用户控制路径；(5) **资源门槛**：XP5 启动提交内存高，缺宿主 CPU/提交内存闸门会拖垮整机；(6) **写风险**：不得暴露 `--save-card`/`--save-snapshot`/`--save-nor` 或 `FUJIMOD_STATE_DIR` 写路径，避免污染卡与状态目录；(7) **语义误读**：查看器假菜单与固件真菜单不可混同，PNG/dump 差异只能证明模拟固件按键通路，不能外推真机；(8) `--dump` 仅 XP5、`--output` 必需、128 位地址对齐等参数约束需沿用。

## 4. 唯一下一步

待宿主 CPU 连续 3 次 ≤40%、无 `fujimod-emulator.exe` 进程、空闲提交内存 ≥10 GiB 且获得显式授权后，先单独执行 §2 无 `--actions` 基线 + 最小按键序列对照探针，并据结果再评估 §3 的增量接入；本轮保持静态只读。
