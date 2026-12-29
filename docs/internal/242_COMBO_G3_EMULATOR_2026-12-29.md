# 242 · combo 档 G3 模拟器闭环：control 字读回与计数落地

- 日期：2026-12-29
- 作用域：**`EMULATOR ONLY`（fujimod-emulator.exe，主机运行）＋ `host` 静态验证**
- 真机：**未测**。本文不构成真机可用、安全可刷或真机波形可见的表述；未触碰相机、真实 SD 卡或固件原件。
- 前文：`docs/241`（设计/G1/G2 静态）。本文覆盖其中「rustc 编译、SD 卡打包、卡级 G2、G3 模拟器均 NOT_RUN，卡目录不存在」的 2026-12-28 状态；原文保留作历史记录。

## 0. 一句话结论

468 B combo 桥已经独立 rustc 复现、打包进隔离卡目录并通过 G2 卡级验证；本机模拟器 **1 次** G3 run（exit 0，276 s，stop reason `guest-time-limit`）读回：

- `0x1b000100` magic=`0xdeadbeef`，rc=`0`；
- `0x1b000240` enter=27，`0x1b000244` geom_zero=27，几何 `(w,h,stride)` 全 0；
- 新增槽 `0x1b000260` ctrl0=`0x00000000`，`0x1b000264` ctrl1=`0x00000001`，`0x1b000268` both_zero=0；
- 画布与 seed 差 11650/298422 像素，bbox `(723,182)–(955,231)`；与 observe G3 的输出并非逐字节相同（47 像素不同，原因未查）。

证据等级：**`VERIFIED-RUN` / `emu`（仅模拟器）**。真实 X-H2S 的 control 字、MMIO 读安全性、槽写入、format、可见性、启动与回滚全部仍未测。

## 1. 本轮实际执行

### 1.1 rustc 独立复现

- `combo_bridge_rustc.bin`：468 B，SHA256 `a5cd33f09a8cb4fc78f7ccfdfbfb561fef4f8ebddd11231195c37e3e61c70aab`，与 `bridge_v5_combo.bin` 逐字节一致。
- `combo_bridge.elf`：66,576 B，SHA256 `282823768f269a9323ff7188d282ff99b20d32426625bad35787bd2f1367935c`；`combo_bridge_gate.bin` / `.elf` 与上相同。
- `check_rs_vs_bin.py`：117/117 条一致（`VERIFIED` / `host`）。
- 环境：E 盘已有 Rust 1.100.1；`RUSTUP_HOME=E:/AIWorkspace/toolchain/rustup`，`CARGO_HOME=E:/AIWorkspace/toolchain/cargo`。未安装新依赖。

### 1.2 打包与 G2

- 卡目录：`E:/AIWorkspace/cache/tmp/wave_bridge/combo/card_out_v51_combo/`（隔离主机产物，非真机 SD 卡）。
- `ffboot.bin`：150,999,492 B，SHA256 `ec5d7436009cfc6f6a3add49aaec1e2b673d76e1e8e176be52858efa8509b3d5`。
- G3 补丁 `combo/patch_v51_combo_g3.toml` SHA256 `236422296982f3afd2b966e2c7d323c44e0fba6d06495728df9169f34e1caf91`。
- G2 静态（`verify_combo_card.py --static`）：**PASS=6 FAIL=0 NOT_RUN=2**（S5/S6 为该模式设计上不执行的项）。
- G2 卡级（`verify_combo_card.py --card card_out_v51_combo`）：**PASS=4 FAIL=0 NOT_RUN=0**；其中 C1 `verify_card.py --profile-json` **PASS=34 FAIL=0 SKIP=0**。
- 本轮修复了 `verify_combo_card.py::check_card` 的既有缺陷：`md` 未定义（本机 Python 无 capstone），导致卡级验证曾崩溃。现在用 6 条精确 AArch64 指令字的 raw match（`d2802011 f2a36011 d297ddef f2bbd5af b900022f b9000620`）确认 magic/rc writer 在桥中，输出 PASS；未改冻结的 `verify_card.py`。修复后日志在 `combo/gates_verified_2026-12-29/`。
- 早先 qwen 子代理相关伪造 gate 报告已移入 `_polluted_qwen_2026-12-28/`；不得作为证据。

## 2. G3 模拟器 run（唯一一次）

- 命令类别：`fujimod-emulator.exe boot --camera step4_smoke/camera_vg_smoke.json --patch combo/patch_v51_combo_g3.toml --seconds 3 --wall-seconds 280 --dump ... --output combo/run_g3_combo`，外层 `timeout 360`。
- 前置门：`avail_phys_kb=834804`，`avail_pagefile_kb=14097572`，`emulator_procs=0`，`ok=true`；输出 `PRECONDITION OK`。
- `timing.txt`：`T0=1798505229`，`T1=1798505505`，`elapsed_s=276`，`EXIT=0`；stdout `"stop_reason": "guest-time-limit"`。
- 7 个 dump：`0x6100000:1193688; 0x1b000100:24; 0x1b000120:32; 0x1b000180:36; 0x1b000240:48; 0x6800000:16; 0x4fb6990:8`。
- 完整 dump 哈希/字段/判定：`.../combo/run_g3_combo/analysis.txt`（本轮生成）。

### 2.1 读回表（全部为模拟器值）

| 地址 | 值 | 说明 |
|---|---|---|
| `0x1b000100` | `0xdeadbeef` | magic；`rc@0x1b000104=0` |
| `0x1b000240` | 27 | enter 计数 |
| `0x1b000244` | 27 | 几何为零次数 |
| `0x1b000250` / `0x254` | 0 / 0 | 几何三元组全 0（另 `0x4fb6990` 8 B 全 0） |
| `0x1b000258` | 0 | 原始 8 B 几何 |
| **`0x1b000260`** | **`0x00000000`** | **ctrl0（读 `0xff990060`）** |
| **`0x1b000264`** | **`0x00000001`** | **ctrl1（读 `0xff9a0068`）** |
| **`0x1b000268`** | **0** | both-zero 计数；与 ctrl1!=0 一致 |
| `0x1b00026c` | 0 | 未写 |
| `0x1b000120` 32 B、`0x1b000180` 36 B、`0x6800000` 16 B | 全 0 | 本轮在模拟器无额外可辨写入 |

- 新增 3 槽 `0x260..0x26b` 在模拟器中可写（此前仅 `INFERRED`）；ctrl0 非零槽与 ctrl1=1 证明了两条 `ldr w` 与两条 `str w` 在本次 run 确实执行。`ctrl0=0` 单独不能区分「读到 0」与「未读」；`both_zero=0` 也与 ctrl1=1 一致。
- 按 docs/241 的静态公式 `format=(ctrl>>16)&3`：`(0>>16)&3=0`、`(1>>16)&3=0`，即 emulator 的两个 ctrl 高位字段都为 0。**这是对模拟器值的公式读数，不是真机 ctrl 值或真机 format 结论。**

### 2.2 画布对比

- `dump-6100000.bin` == 1,193,688 B，SHA256 `0d8967b06b5ca3f98b10f883748d8c674c8ce21f5fe433344de7e5857ed7153d`。
- 相对 seed：11650 / 298422 像素不同，bbox `(723,182)–(955,231)`；与 observe G3 `run_observe3` 的差异计数和 bbox 相同。
- 但与 `run_observe3/dump-6100000.bin` 直接比较：**不是逐字节一致**，47 个像素不同，bbox `(921,209)–(927,230)`。原因未查，不能写成「与 observe 像素完全相同」。仅能确认相对 seed 的差异计数相同。

## 3. 门禁总表与证据边界

| 门 | 结果 | 作用域 |
|---|---|---|
| G1 host 静态（capstone 16/16，来源 docs/241） | 历史 PASS（本轮未重跑 capstone） | host |
| rustc 单编 SHA 匹配 | PASS | host |
| G2 静态 | 6 PASS / 0 FAIL / 2 NOT_RUN | host-run |
| G2 卡级 + verify_card | 4 PASS / 0 FAIL / 0 NOT_RUN；verify_card 34/0/0 | host/CARD 静态 |
| G3 模拟器一次 run | 已完成：magic/rc、ctrl 槽、计数、画布如上 | **EMULATOR ONLY** |
| G4 真机 | **未测 / NOT_RUN** | 无证据 |

**仍未闭合（全部 `未测` / 真机）**：真实 ctrl 值、MMIO `ldr` 是否异常、真实页可写性、`format` 真值、真实渲染/显示、加载/启动与恢复路径。下一步若继续推进，应先审定真机前置 SOP 与风险门；本会话不触达真实相机或 SD 卡。
