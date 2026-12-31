# 361 · G3 字面门禁 4 FAIL + 1 NOT_FOUND 只读逐项对照（EMULATOR ONLY / v7.30 / 真机 NOT TESTED）

> **口径与红线**：只读对照既有产物与只读校验脚本，**未改校验脚本/门禁阈值、未重跑模拟器、未生成补丁/图片/打包、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径、未改旧文档/`docs/116`/状态文件**。新建前核对同名不存在，UTF-8 无 BOM / LF。证据分级：`VERIFIED（只读脚本输出/静态字节）` / `VERIFIED-RUN（模拟器，见 docs/359）` / `UNTESTED` / `CONFLICT`。G3 字面门禁仍 **FAIL**，G4 **BLOCKED**，真机 **NOT TESTED**。
>
> **对照输入**：`E:/AIWorkspace/out/sdtest/runs/run_g3_six_witness_20261231_r54`（docs/359 唯一有界补跑产物）、`E:/AIWorkspace/github/xh2s-inject/tools/check_g3_pass.py`（359 行）、`E:/AIWorkspace/cache/tmp/wave_core_v5/tools/analyze_v5_g3.py`（90 行）、`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r53_six_witness/analysis_r54.txt`。实测复跑 `check_g3_pass.py` 得 `PASS=15 FAIL=4 NOT_FOUND=1 OVERALL=FAIL`（exit 1）；`analyze_v5_g3.py` 为 10 项中 9 PASS / 1 FAIL，其唯一 FAIL 即下表第 2 项。

## §1 逐项拆解

| # | 校验项 | 实测 vs 字面判据 | 判定性质 | 依据与处置方向（本轮不改脚本） |
|---|---|---|---|---|
| 1 | `stop_reason` | `wall-clock-limit` vs `guest-time-limit` | **口径/环境造成的预算差异**（字面 FAIL 成立） | 补跑把内部 `--wall-seconds 720→600`，使模拟器 `wall-clock-limit` 先于外层 `timeout 720` 触发并完成 `post_mortem` 落盘；guest 7.800028205 s 距 8 s 差 0.199972 s，但 `scratch hist_sum=16711632`（100% 全网格）与 `G3.1 canvas=1758d7ab…dc694` 均 PASS。属宿主高负载扰动下墙钟预算配置差异，非 Pass 写回缺失；若需要字面 PASS，须在轻负载下让 guest 先达 8 s（或由总控决定是否认可全网格等价判据）。 |
| 2 | `G3.5 dump-1b000240.bin`（连带 `G3.5 合计` 与 `analyze_v5_g3.py` 唯一 FAIL） | `322adc488b5e16c6b1fe20309c19a8c8e3a4bbefab665d706289247545fdbe59` vs v4 combo 基线 `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`；`v4_combo_G3_byte_equal=False`，48 B | **过时字面期望（计数型 dump 与 v4 基线不等价）/ 业务语义未闭合** | 实测首 8 B `69000000 69000000`=105/105，与 docs/359 §4 的 105 次 combo 桥调用一致；docs/305 §1.2 与 docs/312 已把该字段判读为**调用计数而非初值异常**，v4 B 基线对应 27 次。故以 v4 固定 SHA 作功能判据与当前 105 次调用不具等价性；但「105 次是否属预期、是否影响 G3 功能」**UNTESTED**，不得自行改写期望值。其余 5 个侧 dump 与 v4 逐字节相等且 SHA PASS。 |
| 3 | `scratch 全量 SHA` | `f3df843adef8fd5fd6c7b4cdac0a57f45a0af8bd058781ca49f00c6fd982b1e6` vs `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`（`dump-6300000.bin` 716,708 B） | **真实字节差异 / 未解释（VERIFIED 差异，原因 UNTESTED）** | 同一 dump 的 `scratch hist_sum=16711632`（100% 全网格）与 `edges SHA=a89eeceb…bfc` 均 PASS，故差异不在 hist/edges 有效区，而在其余字节（如尾区/状态区/填充），**不能仅归因于字面口径过时**。须对基线做只读逐字节 diff 定位首个差异偏移后再定性。 **【2026-12-31 12:57 由 docs/362 标作废上述「真实字节差异/未解释」归类】**：更正为哈希覆盖长度/口径不一致（STATIC INFERENCE），详见 docs/362 §2；G3 字面 FAIL 仍成立。 |
| 4 | `RESULT.md 自报结论`（NOT_FOUND） | missing vs `RESULT: PASS/FAIL` | **产物缺失（信息性一致性检查，非功能缺口）** | r54 独立产物仅含 `stdout.log`/`precondition.txt`/`dump-*.bin`，未生成 `RESULT.md`（docs/359 §3）。补写符合结论的自报文件即可消除该 NOT_FOUND，但不改变 4 项 FAIL 与 G3 判定。 |

`analyze_v5_g3.py` 的 1 项 FAIL 完全等同于上表第 2 项（`G3.5 dump-1b000240.bin == v4 combo G3`）；其 G3.1/G3.2/G3.3/G3.4 与其余 5 个侧 dump 共 9 项 PASS。

## §2 门禁与口径结论

- **G3 字面门禁不变**：`check_g3_pass.py` `15 PASS / 4 FAIL / 1 NOT_FOUND`、`OVERALL=FAIL`；`analyze_v5_g3.py` `9 PASS / 1 FAIL`。四项 FAIL 中第 1/2 项可归因于运行预算与计数型判据口径差异，第 3 项为未解释的真实字节差异，均**未被本轮修复或豁免**。
- **G4 维持 BLOCKED**；**222 排他 / 1 有界未证达（`0x1803ba0` 运行期 x0 UNTESTED）不变**（docs/359 §5.3）；AF 归属未证、AF 补丁冻结不变；真机 **NOT TESTED**，不写真机可用/可刷建议、不输出补丁地址。
- docs/359 §4 的 `VERIFIED-RUN` 结论保持：105 次调用、唯一完整 Pass 在第 0 次（0.035622083 guest s / 35,466,221 指令）、`dump-6100000.bin=1758d7ab…dc694`；H1「从未完成 Pass」CONFLICT，H2「后续入口恢复覆盖」在本轮终态未复现。

## §2b 更正记录

- **VERIFIED 静态字节/SHA（docs/362 §1–§2）**：限定目录 410 文件按 SHA 未找到 716,708 B 期望基线 `fa112332…cda4ea`；但 r54 `dump-6300000.bin` 的 hist 区段 `[0,238592)` SHA256 精确等于 `SCRATCH_FULL_SHA=fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`，`[238592,715776)` 477,184 B 与 `[716242,716708)` 466 B 全零，edges 有效区 `[715776,716242)` 466 B SHA `a89eeceb…bfc` PASS；hist/edges 两功能区判据均 PASS，无未知/污染字节。
- **定性更正**：§1 第 3 行原「真实字节差异 / 未解释」归类作废，改为**哈希覆盖长度/口径不一致（STATIC INFERENCE）**——期望 SHA 等价 hist-only 238,592 B 前缀，而 `check_g3_pass.py:309-312` 对 716,708 B 全量求 SHA；差异范围 `[238592,716708)` 478,116 B 含 466 B 功能 edges 区，**不是纯非功能尾区**。
- **不变项**：基线文件未找到、原因终验 `UNTESTED`，**不改写期望值**；G3 字面 FAIL、G4 BLOCKED、其余 FAIL/NOT_FOUND 行与 §3 均不变（详见 docs/362 §4）。

## §3 唯一下一步

对 `dump-6300000.bin` 与 `fa112332…cda4ea` 对应基线做**只读逐字节 diff**，定位首个差异偏移并判定是否仅属非功能尾区；同时按 docs/305 §1.2 / docs/312 明确 `dump-1b000240` 计数型判据的适用口径。在此之前不修改 `check_g3_pass.py` 与 `analyze_v5_g3.py` 的期望值、不进入 G4、不写真机可用/可刷建议、不触真机或原件。
