# 255. v5 frame 桥尾部显示提交路径静态核对与本机查看器上线（2026-12-29）

> 证据等级：**VERIFIED（静态字节/反汇编）+ VERIFIED（本机 HTTP/主机静态）**；适用范围 **v7.30 / EMULATOR ONLY / HOST OVERLAY**；**真机 X-H2S 完全未测，不得写成真机可用或可刷**。
> 固件/DAT 原件只读；未触碰机身刷写路径、内部固件升级、SD 卡生产介质或真实相机。

## 1. 目的与问题

`docs/253` 记录 G3.1 画布停在恢复快照（仅 57.67% 渲染），`g31-diag` 已证明根因是 `--seconds 3` 的 `guest-time-limit` 在末次 `sample_wave_grid` 处截断，core/桥二进制无缺陷。为排除候选「core 完成后画布被其他代码恢复」并解释 `+0x170` 之后究竟发生什么，主代理在子智能体长跑期间独立静态核对 frame 桥尾部与 OS 提交函数。

## 2. 输入与可复现命令

- OS 只读切片：`E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`（SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`，v7.30，OS base `0x1421000`）。
- 补丁 TOML：`E:/AIWorkspace/cache/tmp/wave_core_v5/patch_v51_combo_v5core_g3.toml`（SHA256 `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`），frame 桥 `0x9001000`（452 B）。
- 只读分析脚本：`E:/AIWorkspace/cache/tmp/frame_bridge_tail/probe.py`（SHA256 `634d2602181a7b61b27c7b8fdd57d234d51cb19d3b3b5d5769d84fdbdc0c7392`）、`probe2.py`（SHA256 `202bcdb2ee1c74adbbe4ba302306e53561a293647f63ba09460c706645566c74`）；运行方式 `PYTHONPATH=E:/AIWorkspace/cache/pylibs "C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe" <script>`（Capstone 5.0.7）。
- 原始输出：`E:/AIWorkspace/cache/tmp/frame_bridge_tail/frame_bridge_18a2fd4.md`（SHA256 `d52260f74b37b2f4bb81381d91a4851c63a9628f79e7a1be2847a0c05e344236`）。
- 工具链教训：脚本不可命名为 `inspect.py`，否则遮蔽 Python 标准库 `inspect` 导致 `capstone` 循环导入失败；已改名 `probe.py`。

## 3. frame 桥 `0x9001000` 尾部静态反汇编

`+0x100` 起：`mov x16,#0x17a8; movk x16,#0x600,lsl#16; blr x16`（调用 v5 core `0x60017a8`），`+0x10c cbnz w0,#0x9001184`。`rc==0` 分支：

1. `dc cvac` 逐 0x40 行刷 `0x6100000 .. 0x62236d8`，`dsb ish`；
2. `ldr w0,[x19,#0xc8]`；`x1=0x6100000`（画布）；`w2=0x1098`；`w3=1`；`w4=0`；`w5=0`；`w6=0x426`(1062)；`w7=0x119`(281)；`[sp]=0`；`x16=0x18a2fd4`；`blr x16`；
3. `+0x184 stlr wzr,[x20]` 释放锁并返回。

## 4. OS `0x18a2fd4` 与下游 `0x18b0ea4`

`0x18a2fd4`（长度 `0xa0`）：`bl 0x18f42a4` 取全局对象，检查 `[x0+0x18]`、`[x0+0x48]`、`[x0+0x30]` 非空，写 `u32[[x0+0x30]+0x8c]=1`，再以 `w1=原 w0=[x19+0xc8]`、`x2=0x6100000`、`w2=0x1098`、`w3=1`、`w4=0`、`w5=0`、`w6=0x426`、`w7=0x119`、`[sp]=0` 调用 `0x18b0ea4`。

`0x18b0ea4` 以 `x2/w6/w7` 及 `[x0+0x30+0x28]` 做条件判定，成功路径调用 `0x18a78f4`（已见错误码 `0x1000`/`0x1001`/`0x1004`），或进入 `0x18b0f68` 的 `w24&0x3f` 查表 `0x1e21000+0xed8` 等；**具体业务语义未证（INFERENCE）**。

`0x18a2fd4` 全段仅 1 处精确 qword 字面量引用：OS `0x1f94010`（回调表邻项 `0x18a2f58`、`0x18a3078`、`0x18a311c`）。

**结论（VERIFIED，静态字节）**：`0x18a2fd4` 将 `0x6100000` 画布作为源提交给 OS 显示/通知路径，**不写画布**，因此进一步排除「core 返回后由提交函数恢复快照」的假设。3 s 截断造成的 G3.1 FAIL 与二进制无关，5 s/480 s 重跑（子智能体 `g31-rerunner`，新目录 `run_g3_v5core_c`）是正确最小修复。

## 5. 本机 v5 波形查看器（HOST OVERLAY / EMULATOR ONLY）

- 构建目录 `E:/AIWorkspace/cache/tmp/wave_gui_v5/`（子智能体 `viewer-builder`），仅本机临时目录，未写 `wave_core_v5/`、`XH2S_firmware/`、`xh2s-inject/`；`launch_v5_gui.sh` 原样未改（981 B，SHA `acf3dde6…00d31`）。
- 启动：`"E:/AIWorkspace/.dsh/dsh-runtimes/dsh-next-primary-runtime/dependencies/python/python.exe" E:/AIWorkspace/cache/tmp/wave_gui_v5/server.py`；URL `http://127.0.0.1:49773`（`GET /` 200，19,921 B；`/api/status` 200）。
- **启动教训**：从系统 Python 3.13 经 `os.execve` 重执行到 bundled Python 3.12 时崩溃 `[exit code: 3221225477]`（0xC0000005）；直接用 bundled Python 3.12（Pillow 12.3.0）启动即正常。
- **默认参数勘误与修复**：初版默认 `--seconds 3 --wall-seconds 280` 会复现 G3.1 截断；主代理已将 `server.py` 与 `index.html` 默认改为 `guest=5 / wall=480`，POST 上限放宽到 `540`，外层 `timeout 540`，并在页面写明 3 s 截断原因。重启后 `/api/status` 返回 `guest_seconds=5, wall_seconds=480`；在 `g31-rerunner` 运行期间 POST `/api/run` 返回 409 `Another fujimod-emulator.exe process is already running.`，互斥守卫生效。
- 资产与证据标注：`assets/manifest.json` 含精确源 SHA 与证据等级；种子/golden/面板 4×/快照底图/模拟器 G3 六视图与差异图均 1062×281 或 932×200，页面明确标注 `EMULATOR ONLY / 非真机 / 不可用于刷写` 与 `G3.1 FAIL`、真实相机 `NOT TESTED`。瞬时预览为 HOST OVERLAY / 已验 Rust v5 输出，非模拟器实时画面；官方 `--gui` 因缺 `fujimod-emulator-gui` 不可用。

> **订正（2026-12-29，依据 [256 号文档](256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md)）**：上文把 `guest=5 / wall=480` 作为「正确最小修复」并据此修改查看器默认的判断**已被 run C 实测推翻**。run C 仍为 `stop_reason="wall-clock-limit"`（`guest_seconds=4.637`、`wall_seconds=468.5013613`、101.0354 host s/guest s、EXIT=0、elapsed_s=484），G3.1 画布仍为 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`。查看器默认目前仍保留 5 s/480 s，应由另一任务更新为 `guest=8 / wall=720`（POST 上限与外层 `timeout 780`）；本轮不修改查看器代码。原文保留以记录当时的推断，G3 仍记 FAIL / `EMULATOR ONLY`，真机未测。

## 6. 证据总表与范围

| 结论 | 证据等级 | 适用范围 | 来源 |
|---|---|---|---|
| frame 桥 `0x9001000` 在 `rc==0` 后刷缓存并 `blr x16(0x18a2fd4)` 提交画布；不写画布 | VERIFIED（静态字节/反汇编） | v7.30 / 静态 | 本文件 §3；`frame_bridge_18a2fd4.md` |
| `0x18a2fd4` 取对象、置 `[x0+0x30]+0x8c=1`、以画布 `0x6100000` 与 `0x1098/1/0/0/1062/281` 调 `0x18b0ea4`；仅 1 处字面量引用 OS `0x1f94010` | VERIFIED（静态字节/反汇编） | v7.30 / 静态 | 本文件 §4 |
| `0x18b0ea4` 之后的显示/通知业务语义 | INFERENCE / UNTESTED | 未证 | 本文件 §4 |
| 本机查看器 `http://127.0.0.1:49773` 可运行，默认 5 s/480 s，互斥守卫有效 | VERIFIED（本机 HTTP + 源码） | HOST OVERLAY / EMULATOR ONLY | 本文件 §5 |
| run C（5 s/480 s）仍撞 `wall-clock-limit`，G3.1 画布仍非 golden；需按 ~101 host s/guest s 放大墙钟预算，run D（8 s/720 s、timeout 780）进行中 | VERIFIED-RUN（模拟器）+ VERIFIED（静态 SHA） | 模拟器 fujimod / `EMULATOR ONLY`；真机未测 | [256 号文档](256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md) §2 |
| 真机 X-H2S 可用/安全可刷 | UNTESTED（禁止宣称） | 真机 | 项目工程纪律 |

**唯一下一步**：等待 `g31-rerunner` 的 `run_g3_v5core_c` 完整结果，按 `tools/analyze_v5_g3.py` 核对 G3.1 画布 SHA 是否匹配 C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`；若 PASS 再同步台账与 GitHub main，仍严禁写入真机或 SD 卡生产介质。

> **订正（2026-12-29，依据 [256 号文档](256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md)）**：`run_g3_v5core_c` 已出结果且 FAIL（`wall-clock-limit`，G3 仍 FAIL）。**唯一下一步改为**：等待主代理已委派给 `g31-rerunner-d` 的 run D（`--seconds 8 --wall-seconds 720`，外层 `timeout 780`）完整结果；查看器默认改 8 s/720 s 由另一任务执行。run D 结果未出前不得宣称 G3 PASS，真机 X-H2S 仍 NOT TESTED。
