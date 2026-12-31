# 312 Combo 调用计数器语义更正清单（docs/305 只读复核）

- 范围：`STATIC / ARTIFACT AUDIT ONLY`；`EMULATOR ONLY` / `v7.30` / 真机 X-H2S `NOT TESTED`。
- 约束：本轮只读核对与文档产出；不跑模拟器、不改旧文档、不改 `116` / `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md`、不提交或推送 GitHub、不触真机/SD/DAT 原件/刷写路径。只读脚本与输出：`E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_counter_312/`。
- 依据：`research-history/docs/305_G3_RUNTIME_TIMING_EVIDENCE_2026-12-30.md` §1–§2；`E:/AIWorkspace/cache/tmp/wave_core_v5/bridge_v5/bridge_v5_combo_core.bin`；四轮 `dump-1b000240.bin`；`E:/AIWorkspace/cache/tmp/wave_bridge/combo/run_g3_combo/analysis.txt:32-48`；`AGENTS.md:19`。
- 结论速览：**VERIFIED，CONFLICT 0**。新解读成立：`0x1b000240` 是 combo 桥/wave_render_rgba 调用次数计数器（无条件 +1），`0x1b000244` 为 geometry-zero 计数（同值）；四轮 B/C/D/E = 27/53/20/109，与 v4 combo G3 的 27 同布局，SHA 差异仅在前 2 个 u32。主更正清单 **5 条**（docs/304:34、CONTINUOUS_TASKS.md:9、PROJECT_STATE.md:8/100/111），按 `AGENTS.md:19`「在原文档标作废再更新证据总表」仅列清单不执行改文。**门禁无变化**：222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL、G4 BLOCKED、真机 NOT TESTED 均不变。

## 1. 亲自只读复核（docs/305 §1–§2 关键字节与对照）

### 1.1 桥反汇编地址核验（Capstone 5.0.7，ARM64 小端）

`bridge_v5_combo_core.bin`：468 B，SHA `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f`（与 docs/305:100 桥哈希一致），装载 `0x9000000`，共 117 条指令，完整反汇编见 `audit_counter_312/bridge_disasm.txt`。关键地址逐条吻合：

| 偏移 / 地址 | 实测指令 | 语义（与 docs/305 §1.2 对照） |
|---|---|---|
| `+0x024..+0x028` / `0x9000024..0x9000028` | `mov x9, #0x240`；`movk x9, #0x1b00, lsl #16` | `x9 = 0x1b000240`，计数器基址 |
| `+0x02c..+0x034` / `0x900002c..0x9000034` | `ldr w10, [x9]`；`add w10, w10, #1`；`str w10, [x9]` | **无条件** `[0x1b000240] += 1`（每次进入 combo 桥） |
| `+0x040..+0x078` / `0x9000040..0x9000078` | `ldrh w12/w13/w14, [x11]`（`x11=0x4fb6990`）；`strh` 到 `0x1b000250/0x258`；`cmp w12, #0; cset w17, eq`；`ldr w10,[x9,#4]; add w10,w10,w17; str w10,[x9,#4]` | 低 16 位为 0 时 `[0x1b000244] += 1`（geometry-zero 计数） |
| `+0x084..+0x0c0` / `0x9000084..0x90000c0` | 读 `0xff996060`/`0xff9a0068`，写 `0x1b000260/0x264`；两者均 0 时 `add w16,w16,w14; str w16,[x9,#8]` | `[0x1b000248] += 1`（both-zero 计数） |
| `+0x0d4..+0x130` | `dc cvac` 循环刷 `0x6100000..0x62236d8`、scratch 与代码区 | 同 docs/305:30 |
| `+0x134..+0x164` / `0x9000134..0x9000164` | `x0=0x6100000, x1=0x426(1062), x2=0x119(281), x3=0x6300000, x4=0x0c7626, x5=0x400069, x16=0x60017a8`；`blr x16` | **无条件**调用 `wave_render_rgba` |
| `+0x170..+0x17c` / `0x9000170..0x900017c` | `mov x15,#0xbeef; movk x15,#0xdead,lsl #16; str w15,[x17]; str w0,[x17,#4]` | 写 magic `0xdeadbeef` 与 rc 到 `0x1b000100` |
| `+0x190..+0x1a0` / `0x9000190..0x90001a0` | `dc cvac` 刷画布循环 + `dsb sy` | 无 OS 提交调用 |

### 1.2 四轮 dump 与 v4 `analysis.txt:32-48` 逐词对照

`dump-1b000240.bin` 均为 48 B（12×u32 小端）。v4 `analysis.txt:32-48` 原文字段：`0x1b000240 enter_count=0x1b (27)`、`0x1b000244 geom_zero_count=0x1b (27)`、`0x248=0`、`0x260 ctrl0=0`、`0x264 ctrl1=1`、`0x268 both_zero_count=0`，`hex=1b0000001b000000…00010000000000000000000000`、SHA `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`（与 v4 dump 逐字节一致）。

| 轮次 | `dump-1b000240.bin` SHA256 | `0x240` | `0x244` | `0x248` | `0x264` ctrl1 | 12 词中与 v4 不同的词索引 |
|---|---|---:|---:|---:|---:|---|
| v4 combo G3 | `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904` | 27 | 27 | 0 | 1 | 基线 |
| B | `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904` | 27 | 27 | 0 | 1 | 无（12/12 u32 全同） |
| C | `582b21f583529e30aa24aa07ddad743a8823cc1608045d7fc5bf65a326126cd3` | 53 | 53 | 0 | 1 | 仅 `[0],[1]`（27→53） |
| D | `a4a833d21f555f3f7a85d635173f15611c10e2bb548f65addf6cb4140eb612b4` | 20 | 20 | 0 | 1 | 仅 `[0],[1]`（27→20） |
| E | `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582` | 109 | 109 | 0 | 1 | 仅 `[0],[1]`（27→109） |

逐词核验结果：C/D/E 的 `[2..11]`（含 `0x248=0`、`0x260=0`、`0x264=1`、`0x268=0`）与 v4 全同，**仅前 2 个 u32 随 combo 调用次数变化**；`0x240 == 0x244` 四轮恒等，与桥 `+0x2c..+0x34` 无条件 +1 及 `+0x68..+0x78` geometry-zero 条件 +1 一致（`x11=0x4fb6990` 三元组低 16 位恒 0）。此项与 docs/305:34-43、:87 完全吻合，**CONFLICT 0**。

### 1.3 辅助一致性核验（排除「初值」解释）

四轮 `dump-1b000100.bin` 均 `magic=0xdeadbeef, rc=0`；`dump-1b000120.bin`、`dump-1b000180.bin` 均全零；`dump-6100000.bin` 四轮 SHA 均为恢复的 dimmed 快照 `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc`。故 C/D/E 的 `0x240/0x244` 非零（53/20/109）是实际调用次数，而非内存未初始化「初值」。

**判定：docs/305 §1–§2 关于计数器语义与 v4 对照的新解读 = VERIFIED（静态字节/反汇编 + 既有 dump 逐词复核）；CONFLICT 0。**

## 2. 逐条精确更正清单（主清单 5 条；仅列不执行）

行号说明：任务点名的行号来自 docs/305:43 写作时（14:18:08）的旧快照；并行同步子智能体在 14:19:16 与 14:22:15 两次向 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md` 顶部插入「最新回合」区块，导致行号连续漂移（14:22:15 快照：`CONTINUOUS_TASKS.md` +19、`PROJECT_STATE.md` +15）。故下面每条同时给出「原行号 → 14:22:15 实际行号」，并以**旧原文精确片段**为唯一定位依据；执行改文时须按片段检索，不按行号硬替换。**建议新文案**为逐字可替换片段，该行其余部分保持不变。

### C1 `research-history/docs/304_G3_GRID_PROGRESS_TRIAGE_2026-12-30.md:34`（现仍 34）

- 旧原文：`| `dump-1b000240.bin` SHA256 | `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`（== v4 combo G3，6/6） | `582b21f583529e30aa24aa07ddad743a8823cc1608045d7fc5bf65a326126cd3`（5/6） | `a4a833d21f555f3f7a85d635173f15611c10e2bb548f65addf6cb4140eb612b4`（5/6） | `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582`（5/6） |`
- 建议新文案：`| `dump-1b000240.bin` SHA256（combo 调用计数；VERIFIED，docs/305 §1.2 / docs/312 §1） | `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`（== v4 combo G3 27 次，6/6） | `582b21f583529e30aa24aa07ddad743a8823cc1608045d7fc5bf65a326126cd3`（53 次，5/6：仅前 2 词不同） | `a4a833d21f555f3f7a85d635173f15611c10e2bb548f65addf6cb4140eb612b4`（20 次，5/6：仅前 2 词不同） | `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582`（109 次，5/6：仅前 2 词不同） |`
  - 注：保留 SHA 字面比对 6/6、5/6 事实，但明确差异原因仅为调用次数，非「初值/异常」。

### C2 `CONTINUOUS_TASKS.md:9` → 14:22:15 实际 `CONTINUOUS_TASKS.md:28`

- 旧原文：`G3.5 `dump-1b000240.bin` `34f650cb…f582` == 初值 ≠ v4 combo G3 期望`
- 建议新文案：`G3.5 `dump-1b000240.bin` `34f650cb…f582` 为 combo 桥调用计数 `0x1b000240=0x244=109`，12/12 u32 中仅前 2 词与 v4 combo G3 的 27 不同、后 10 词全同（非「初值/≠ v4 期望」异常，字面 SHA 比对仍 5/6）`
- 理由：run E 该行其余 `G3.5 5/6 PASS`、G3.1 画布 FAIL、G3 FAIL、G4 BLOCKED 等门禁陈述不变。

### C3 `PROJECT_STATE.md:8` → 14:22:15 实际 `PROJECT_STATE.md:23`

- 旧原文：`G3.5 `dump-1b000240.bin` `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582` == 初值 ≠ v4 combo G3 期望`
- 建议新文案：`G3.5 `dump-1b000240.bin` `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582` 为 combo 桥调用计数 `0x1b000240=0x244=109`（12/12 u32 仅前 2 词与 v4 的 27 不同、后 10 词全同，非「初值/≠ v4 期望」异常；字面 SHA 比对仍 5/6）`
- 理由：同一 run E 结论的精确更正，保留该行 FAIL 归因与门禁口径。

### C4 `PROJECT_STATE.md:100` → 14:22:15 实际 `PROJECT_STATE.md:115`

- 旧原文：`G3.5 5/6 PASS（`dump-1b000240.bin` SHA `a4a833d21f555f3f7a85d635173f15611c10e2bb548f65addf6cb4140eb612b4`，开头 `1400000014000000...`）`
- 建议新文案：`G3.5 5/6 PASS（`dump-1b000240.bin` SHA `a4a833d21f555f3f7a85d635173f15611c10e2bb548f65addf6cb4140eb612b4`，`0x1b000240=0x244=0x14=20` 次 combo 调用；仅前 2 词与 v4 `1b000000...` 不同、后 10 词全同，非初值异常）`

### C5 `PROJECT_STATE.md:111` → 14:22:15 实际 `PROJECT_STATE.md:126`

- 旧原文：`G3.5 5/6 PASS（`dump-1b000240.bin` SHA `582b21f5…126cd3` 开头 `35000000...` vs v4 `1b000000...`）`
- 建议新文案：`G3.5 5/6 PASS（`dump-1b000240.bin` SHA `582b21f5…126cd3`，`0x1b000240=0x244=0x35=53` 次 combo 调用；仅前 2 词与 v4 `1b000000...` 不同、后 10 词全同，非初值异常）`

## 3. AGENTS.md 更正秩序与关联扩展位置

`AGENTS.md:19` 要求「新证据推翻旧结论时，在原文档标作废，再更新证据总表和本任务清单」。执行顺序（待并行同步结束后由总控统一执行；本轮只列清单）：

1. 在原结论所在文档标作废并替换（C1 `docs/304:34`；另见扩展 `docs/301:18,26`、`docs/304:68` 未知量 6 可标注已解）。
2. 更新证据总表 `research-history/docs/116_EVIDENCE_LEDGER_2026-12-23.md`（项目版 CRLF）与 `E:/AIWorkspace/github/xh2s-inject/docs/internal/116_EVIDENCE_LEDGER_2026-12-23.md`（仓库版 LF）中把 `dump-1b000240.bin` 差异解释为「初值/≠ v4 期望」的行：项目版 `:439`（run C，开头 `35000000...` vs v4 `1b000000...`）、`:467`（run D，开头 `14000000...`）、`:604`（run E，`6d0000006d000000… == 初值`）；仓库版对应 `:439`、`:467`、`:604`（双版实测一致，原 `:440/:468/:605` 行号笔误已更正）。追加一行 docs/305 + docs/312 的反汇编/逐词对照证据（VERIFIED，EMULATOR ONLY）。注：`docs/116:387` 关于 v4 27 次 enter 与 26 次 parity 差 1 的旧「未证」条目属历史诚实边界，不直接受本轮推翻，仅需加注 docs/305 §1.2 新语义，不标作废。
3. 更新 `CONTINUOUS_TASKS.md`（C2，14:22:15 实际 :28）与 `PROJECT_STATE.md`（C3–C5，14:22:15 实际 :23/:115/:126；按旧原文片段检索定位），同步 docs/305:43 中失效的旧行号引用为 docs/312 清单口径。

## 4. 门禁影响评估（不构成变化）

| 门禁 / 结论 | 是否变化 | 依据 |
|---|---|---|
| 222 排他 / 1 有界未证达（`0x1803ba0`） | **不变** | 属 AF/派发器静态主线，与 combo 运行期计数器语义正交（docs/306–308、PROJECT_STATE.md:8）。 |
| G3 FAIL | **不变** | G3.1 画布 `125b102f…14bcc` == 恢复 dimmed 快照 ≠ C pass1 golden `1758d7ab…dc694`（四轮全同）独立成立；即使 G3.5 口径由「字面 SHA == v4」改为「调用计数布局一致」使 G3.5 争议消解，G3 整体仍 FAIL。 |
| G4 BLOCKED / 真机 X-H2S NOT TESTED / 外部项目不可平移 | **不变** | 本轮纯静态只读，未触真机/SD/DAT/刷写路径。 |
| G3 历史 Pass 完成与否 | **不变（仍 NOT VERIFIED）** | docs/305 §3：终止态无最终帧写回已 VERIFIED；此前 26/52/19/108 次调用是否完成过一次 Pass 仍缺 `0x6001a08` 完成见证计数。 |

本更正**仅**修正 `0x1b000240`/`0x1b000244` 的计数器语义与 v4 combo G3 对照口径，并把 docs/304 未知量 6 的 SHA 差异归因落地；不改变 G3 失败事实、不改变静态 AF 门禁、不新增真机可行性主张。

## 5. 唯一下一步

待并行同步子智能体结束后，由总控按第 2–3 节清单执行 `AGENTS.md:19` 的「原文档标作废 → 更新双版 116 证据总表 → 更新任务清单」更正，并决定是否批准 docs/305 §4 的**一次**最小只读 `XT5_WATCH_ALL=1 --watch-pcs` 六见证 PC 观测跑以直接计数 `0x6001a08`；在此之前维持 222 排他 / 1 有界未证达、G3 FAIL、G4 BLOCKED、真机 NOT TESTED。

## 6. 证据文件清单

- 本轮只读脚本与输出：`E:/AIWorkspace/cache/tmp/wave_gui_v5/audit_counter_312/audit_312.py`、`audit_312.txt`、`audit_312.json`、`bridge_disasm.txt`。
- 复核输入：`E:/AIWorkspace/cache/tmp/wave_core_v5/bridge_v5/bridge_v5_combo_core.bin`；`E:/AIWorkspace/cache/tmp/wave_bridge/combo/run_g3_combo/analysis.txt` 与同目录 `dump-1b000240.bin`；`E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_b|run_g3_v5core_c|run_g3_v5core_d/dump-1b000240.bin`；`E:/AIWorkspace/cache/tmp/wave_gui_v5/runs/run_20261230_105218_9484/dump-1b000240.bin`；四轮 `dump-1b000100.bin`、`dump-1b000120.bin`、`dump-1b000180.bin`、`dump-6100000.bin`。
- 文档：`research-history/docs/305_G3_RUNTIME_TIMING_EVIDENCE_2026-12-30.md`、`304_G3_GRID_PROGRESS_TRIAGE_2026-12-30.md`、`301_G3_RUN_E_ISOLATION_2026-12-30.md`、`116_EVIDENCE_LEDGER_2026-12-23.md`；`AGENTS.md`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`；GitHub 仓库 `docs/internal/116_EVIDENCE_LEDGER_2026-12-23.md`。
