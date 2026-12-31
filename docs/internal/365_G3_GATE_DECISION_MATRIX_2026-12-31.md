# 365 · G3 字面门禁现状与可选下一步决策清单（READ-ONLY / EMULATOR ONLY / v7.30 / 真机 NOT TESTED）

> **口径与红线**：`READ-ONLY / EMULATOR ONLY / v7.30 / 真机 NOT TESTED`。本文件为自包含汇总决策清单，**未改校验脚本/门禁阈值/期望值/旧文档/`docs/116`/状态文件、未跑模拟器、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径、未提交或推送 GitHub、未输出补丁地址或真机可用/可刷建议**。创建前已核对 `docs/365_G3_GATE_DECISION_MATRIX_2026-12-31.md` 同名不存在；UTF-8 无 BOM / LF。汇总时间：2026-12-31 13:05–13:16（+08:00）。
>
> **证据分级口径**：`VERIFIED-RUN`（模拟器进程实测，仅指 docs/359 受控观测；高负载受扰动，不作宿主性能基准）／`VERIFIED 静态字节`（只读 dump、区段 SHA、逐字节/逐词 diff、只读校验脚本输出）／`VERIFIED 文本证据`（本地 README/RESULT/log/py/docs 原文时序）／`INFERENCE`（含 `STATIC INFERENCE`，静态等价或语义推断，未经运行期/历史生成口径确证）／`UNTESTED`（本轮及既有产物未产生对应证据）。`CONFLICT` 仅在明确记有反证时标注。
>
> **只读复核输入**：`E:/AIWorkspace/out/sdtest/runs/run_g3_six_witness_20261231_r54/`（docs/359 唯一有界补跑产物）、`E:/AIWorkspace/github/xh2s-inject/tools/check_g3_pass.py`（359 行，SHA 前缀 `44ba0a73…`）、`E:/AIWorkspace/cache/tmp/wave_core_v5/tools/analyze_v5_g3.py`（90 行，SHA 前缀 `f8ba604d…`）；本轮只读复跑两脚本并复算区段 SHA/计数词，输出见 §6。

## §1 现状总览与引用基线

| 项目 | 当前事实 | 出处 |
|---|---|---|
| `check_g3_pass.py`（r54） | `PASS=15 FAIL=4 NOT_FOUND=1 OVERALL=FAIL`，20 项明细见 §2 | docs/359 §5.4、docs/361 §1–§2、docs/362 §4、docs/364 §4；本轮只读复跑 |
| `analyze_v5_g3.py`（r54） | `10 项中 9 PASS / 1 FAIL`，唯一 FAIL 为 `G3.5 dump-1b000240.bin == v4 combo G3` | docs/359 §5.4、docs/361 §1；本轮只读复跑 |
| 运行期关键实测 | 526 条六见证 PC 命中：`0x9000164`/`0x60017a8`/`0x60009a4`/`0x6000334`/`0x9000178` 各 105、`0x6001a08`=**1**；严格顺序 105 次调用；唯一完整 Pass 在第 0 次（`guest 0.035622083 s`、`ΔCPU0_instr=35,466,221`）；105 次 `0x9000178` `arguments[0]=0` | docs/359 §4（`VERIFIED-RUN`） |
| 宿主扰动与降级 | 首跑 `cpu_prelaunch=57`、补跑 `81`；启动前 CPU 64/65/44/51/36%（无连续 3 次 ≤40%，依 `m07826`/`m07836` 例外放行）；可用物理 1.82–2.26 GiB / 物理总量 7.85 GiB，空闲提交 10.94–12.38 GiB；真实运行峰值与轻负载吞吐均 `NOT TESTED` | docs/359 §1–§2；docs/352 §3.3；docs/356 §1.3、§2 |
| 门禁与状态 | **G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达（`0x1803ba0` 运行期 x0 UNTESTED）、真机 NOT TESTED、AF 归属未证与补丁冻结**；H1「从未完成 Pass」CONFLICT（被 `0x6001a08`=1 反证），H2「后续入口恢复覆盖」在本轮终态未复现 | docs/351 §4、docs/352 §1、docs/359 §4–§5、docs/361 §2、docs/362 §4、docs/364 §4 |

## §2 `check_g3_pass.py` 20 项逐项证据分级

### 2.1 15 项 PASS

| # | 校验项 | 实测字面值 | 证据分级 | 具体证据（docs/359/361/362/364 结论与 SHA/偏移） |
|---|---|---|---|---|
| P1 | `guest 推进` | `7.800028 s`（`<8 s` 但 `hist_sum=16711632` 全网格覆盖） | VERIFIED-RUN + VERIFIED 静态字节 | `check_g3_pass.py:177-198` 以 `guest>=8.0 ∨ hist_sum==16711632` 判 PASS；docs/359 §3–§4 guest `7.800028205 s`、105 次调用；docs/361 §1 第 1 行；`dump-6300000.bin` `[0,238592)` `hist_sum=16711632`（docs/362 §2） |
| P2 | `吞吐 wall_seconds/guest_seconds` | `74.8899696575 host s/guest s` | VERIFIED-RUN（高负载受扰动降级） | `wall=584.1438756 s`、`guest=7.800028205 s`、`ratio_to_101=0.741485x` ≤ 上限 `102.01`；docs/359 §1/§3 明确宿主高负载与重分页扰动下不作性能基准；`timing.elapsed_s=611` 不计入速率 |
| P3 | `G3.1 canvas SHA` | `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`（1,193,688 B） | VERIFIED-RUN + VERIFIED 静态字节 | 与 C pass1 golden 逐字节一致；docs/359 §4 第 0 次唯一 `0x6001a08` 写回，参数 `[0,1193688,1062,763]`，H1 反证；docs/361 §2 引用 |
| P4 | `G3.2 snapshot header` | `[0x57415635, 1062, 281, 0x400069] @0x63aefa4` | VERIFIED 静态字节 | `dump-63aefa4.bin` 46,616 B，SHA `4a595d9324f5b3b66f07a82867f6b53ff3109c31bfda0b32c310215be8e58505`（docs/359 §3 与 docs/352 §3.2 四轮同值） |
| P5 | `G3.3 payload SHA` | `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129` | VERIFIED 静态字节 | `dump-63aefa4.bin[16:46616]` 46,600 B，dimmed backdrop；docs/359 §4 相同快照头/载荷 |
| P6 | `G3.4 snapshot size` | `46616 B` | VERIFIED 静态字节 | `16 + 46600`，`check_g3_pass.py:24-25` 常数吻合 |
| P7 | `G3.5 dump-1b000100.bin` | `392d85dcfb766b34f8c90b681330a45b410439a853c04e5496067eaf34124bd6`（24 B） | VERIFIED 静态字节 | `v4_combo_G3_byte_equal=True`；docs/359 §3「其余 5 个侧 dump 与 v4 combo G3 一致」；docs/362 §3 计数型对照前提 |
| P8 | `G3.5 dump-1b000120.bin` | `66687aadf862bd776c8fc18b8e9f8e20089714856ee233b3902a591d0d5f2925`（32 B） | VERIFIED 静态字节 | 同上 |
| P9 | `G3.5 dump-1b000180.bin` | `6db65fd59fd356f6729140571b5bcd6bb3b83492a16e1bf0a3884442fc3c8a0e`（36 B） | VERIFIED 静态字节 | 同上 |
| P10 | `G3.5 dump-6800000.bin` | `374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb`（16 B） | VERIFIED 静态字节 | 同上 |
| P11 | `G3.5 dump-4fb6990.bin` | `af5570f5a1810b7af78caf4bc70a660f0df51e42baf91d4de5b2328de0e83dfc`（8 B） | VERIFIED 静态字节 | 同上 |
| P12 | `scratch hist_sum` | `16711632`（100.00% full grid，差 0） | VERIFIED 静态字节 | `dump-6300000.bin[0,238592)` 59,648 个 u32 求和；docs/362 §2、docs/361 §2b |
| P13 | `edges SHA` | `a89eeceb35dfdb9592352ea747079b97be7b62632f17b74c406ae3af013b8bfc` | VERIFIED 静态字节 | `dump-6300000.bin[715776,716242)` 466 B min/max 对；`EDGE_OFF=715776`、`EDGE_ACTIVE_LEN=466`（docs/362 §2:12,18） |
| P14 | `rc 0x1b00104` | `0x0` | VERIFIED 静态字节 + VERIFIED-RUN | `dump-1b000100.bin` 偏移 4 u32=0；docs/359 §4 全部 105 次 `0x9000178 arguments[0]=0` |
| P15 | `rc 0x1b00124` | `0x0` | VERIFIED 静态字节 + VERIFIED-RUN | `dump-1b000120.bin` 偏移 4 u32=0；同上 |

### 2.2 4 项 FAIL + 1 项 NOT_FOUND

| # | 校验项 | 实测 vs 字面判据 | 证据分级 | 具体证据（SHA/偏移与 docs/359/361/362/364 结论） | 差异性质 |
|---|---|---|---|---|---|
| F1 | `stop_reason` | `wall-clock-limit` vs `guest-time-limit`（`check_g3_pass.py:164-175`） | VERIFIED-RUN + VERIFIED 文本证据（脚本判据） | 补跑仅把内部 `--wall-seconds 720→600`，使模拟器 `wall-clock-limit` 先于外层 `timeout 720` 触发并完成 `post_mortem`；guest `7.800028205 s` 距 8 s 差 `0.199972 s`；但 P1/P3/P12/P13 均 PASS；docs/361 §1 第 1 行、docs/359 §3、docs/352 §4:62 | **可由宿主预算解释**；字面 FAIL 成立 |
| F2 | `G3.5 dump-1b000240.bin` | `322adc488b5e16c6b1fe20309c19a8c8e3a4bbefab665d706289247545fdbe59` vs v4 combo `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`（48 B，`v4_combo_G3_byte_equal=False`） | VERIFIED-RUN + VERIFIED 静态字节；「105 是否属预期」UNTESTED | docs/362 §3：12×u32 小端 r54=`[105,105,0,0,0,0,0,0,0,1,0,0]`、v4=`[27,27,0,0,0,0,0,0,0,1,0,0]`，**逐字节差异仅偏移 `0` 与 `4`**；docs/359 §4 `dump-1b000240` 计数 105 == 105 次 combo 桥调用；docs/305 §1.2 / docs/312 §1（docs/362 §3 引）已 VERIFIED 该字段为 combo 桥/`wave_render_rgba` 调用计数与 geometry-zero 计数，非「初值异常」；v4 固定 SHA 对应 27 次 | **可由计数型判据口径解释**；但 105 次的功能预期 UNTESTED |
| F3 | `G3.5 合计` | `5/6 PASS` vs `6/6 PASS`（由 F2 派生） | VERIFIED 静态字节（同 F2） | `check_g3_pass.py:281-283`；其余 5 个侧 dump 逐字节等于 v4（P7–P11） | 同 F2，非独立根因 |
| F4 | `scratch 全量 SHA` | `f3df843adef8fd5fd6c7b4cdac0a57f45a0af8bd058781ca49f00c6fd982b1e6` vs `SCRATCH_FULL_SHA=fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`（`dump-6300000.bin` 716,708 B 全量） | VERIFIED 静态字节（差异与区段布局）；INFERENCE（哈希覆盖长度/口径不一致）；UNTESTED（历史生成口径与确证基线） | docs/362 §2：`[0,238592)` hist 区段 SHA **精确等于** `fa112332…` 且 `hist_sum=16711632`；`[238592,715776)` 477,184 B 全零；`[715776,716242)` 466 B edges SHA=`a89eeceb…bfc` PASS；`[716242,716708)` 466 B 全零；**首个差异偏移 `238592`**，差异范围 `[238592,716708)` 478,116 B（含功能 edges 466 B，非纯非功能尾区）；`check_g3_pass.py:309-312` 全量 `read_bytes()` 求 SHA。docs/362 §1：限定 3 目录 410 文件按 SHA 匹配期望 **0 命中**，716,708 B 同长仅 4 个（`f7d62ad6…43fa`×2、`782e9184…61a3`、`2dc1c5b3…61a3`），238,592 B 仅 `tools/rust_v5_hist.bin`（`4e3f8a0e…c1a6`）。docs/364 §1–§3：`VERIFIED 文本证据` 显示首次出现 `run_g3_v5core_c/RESULT.md:32`（2026-12-29 17:28:14）及 `docs/256:57`、`docs/258:53`、`docs/268:144`、`docs/304:42`、`check_g3_pass.py:34`、git `57ba8a9`/`0da5e48` **全部**称「716,708 B 全量 scratch / HOST 全网格预测」，无生成命令或确证全量基线；docs/361 §1 第 3 行原「真实字节差异/未解释」已由 docs/362/364 标作废 | **半解释、真缺口未闭合**：静态等价≠历史生成口径；基线/生成命令缺失 |
| N1 | `RESULT.md 自报结论` | `missing` vs `RESULT: PASS/FAIL` | VERIFIED 静态字节/文本证据 | `check_g3_pass.py:329-341` 信息性一致性检查；r54 仅含 `stdout.log`/`precondition.txt`/`dump-*.bin`（docs/359 §3、docs/361 §1 第 4 行）；补写自报文件仅消 NOT_FOUND，不改变 4 FAIL 与 G3 判定 | **产物缺失，非功能缺口** |

### 2.3 `analyze_v5_g3.py` 10 项（9 PASS / 1 FAIL）

| 分组 | 项 | 证据分级与依据 |
|---|---|---|
| 9 PASS | `G3.1 canvas == C pass1 golden`、`G3.2 snapshot header`、`G3.3 snapshot payload == dimmed panel backdrop`（`first_diff=None`）、`G3.4 snapshot header+payload size`（46,616 B）、5 个侧 dump `dump-1b000100.bin`/`1b000120.bin`/`1b000180.bin`/`6800000.bin`/`4fb6990.bin` == v4 combo G3 | 同 §2.1 P3–P11；`VERIFIED-RUN + VERIFIED 静态字节`；全部对应 SHA 与 `analyze_v5_g3.py:43-82` 输出一致，无独立新证据 |
| 1 FAIL | `G3.5 dump-1b000240.bin == v4 combo G3` | 同 §2.2 F2（`322adc48…be59` vs `73142309…a904`），`VERIFIED-RUN + VERIFIED 静态字节`；docs/361 §1 末段明确指出该 FAIL 完全等同于上表 F2 |
| 覆盖边界 | `analyze_v5_g3.py` 不检查 `stop_reason`、guest/吞吐、`hist_sum`、`scratch 全量 SHA`、`edges SHA`、`rc`、`RESULT.md` | `VERIFIED 文本证据`（`analyze_v5_g3.py:42-86`）；故其 9/1 不能替代 `check_g3_pass.py` 的 15/4/1 |

## §3 「可解释字面差异」与「真缺口」划分，以及不应擅改的字面量

### 3.1 可由宿主预算或判据口径解释的字面差异（解释≠豁免，字面仍 FAIL）

1. **F1 `stop_reason`（宿主墙钟预算）**：docs/361 §1 第 1 行与 docs/359 §3 证明唯一差异是补跑 `--wall-seconds 720→600` 与高 CPU 负载（64/65/44/51/36%，`cpu_prelaunch=57/81`）；guest 少 `0.199972 s` 而全网格 100% 与 golden 画布已达成。属墙钟预算配置与宿主扰动差异；若需字面 PASS，须在轻负载窗口令 guest 先达 8.0 s 使 `guest-time-limit` 先触发，而非把 `guest-time-limit` 改为 `wall-clock-limit`。
2. **F2/F3 `dump-1b000240.bin` 与合计（计数型判据口径）**：docs/362 §3 与 docs/359 §4 证明 48 B 中仅偏移 `0`/`4` 的 u32 从 27 变 105，且 105 == 105 次 combo 桥调用；docs/305 §1.2 / docs/312 §1 已纠正旧「初值/异常」解读。固定 v4 SHA 与运行期调用次数不具字面等价性；但「105 次是否属预期/是否影响 G3 功能」仍 `UNTESTED`。
3. **N1 `RESULT.md` 缺失（产物口径）**：信息性一致性检查，r54 独立新 OUT 未生成自报结论文件；非功能缺口。
4. **F4 的可解释部分（仅静态等价）**：docs/362 §2 `VERIFIED 静态字节` 证明 `SCRATCH_FULL_SHA` 等于 r54 `[0,238592)` hist 区段 SHA，且 `check_g3_pass.py:309-312` 对 716,708 B 全量求 SHA，数学上必然 FAIL；差异范围含 466 B 功能 edges 区，不能归为「纯非功能尾区」。**该解释属 `STATIC INFERENCE`，并未获历史生成口径确证**（docs/364 §1）。

### 3.2 仍缺确证基线/运行期证据的真缺口

1. **SCRATCH 基线/生成口径真缺口（F4 核心）**：限定 410 文件 0 命中确证 716,708 B 全量基线（docs/362 §1）；docs/364 §1/§3 `VERIFIED 文本证据` 的全量口径与「hist-only 生成」相反，且生成命令从未落档；`UNTESTED/基线未确证`，不得臆造基线或反推历史过程。
2. **105 次调用与唯一完整 Pass 之后的运行期机制**：`0x6001a08` 仅第 0 次命中，其后 104 次止于 `0x6000334→0x9000178`；frame 桥触发周期、锁竞争/调度/截止对齐原因 `部分 VERIFIED-RUN / 部分 UNTESTED`（docs/359 §5.1 未知量 3–4）；105 次是否属预期 `UNTESTED`。
3. **轻负载字面 PASS 可达性与真实内存峰值**：CPU 例外放行下运行期吞吐/时序已按「高负载受扰动」降级；docs/356 §2 `VERIFIED` 未发现任何降低运行期宿主 RAM 峰值的开关（`*_CACHE_MAX` 仅磁盘缓存），7.85 GiB 物理总量下真实峰值与是否触发重分页/硬页错误 `NOT TESTED`；docs/356 §1.4 内存口径 A1/A2/A3 须用户拍板。
4. **H1/H2 终态机制闭合**：H1 CONFLICT（VERIFIED 反证），H2「后续入口恢复覆盖」在本轮终态未复现（docs/359 §4/§5），仅静态解释不足以闭合 G3 全部门禁。
5. **与 G3 字面链独立、仍不得借本轮动态结果闭合的缺口**：`0x1803ba0` 运行期 x0 与 222 排他 / 1 有界未证达（docs/359 §5.3、docs/351 §4、docs/352 §1）；`0x1fdd3/0x1fdd4` 运行时写入/持久化/菜单归属 `NOT VERIFIED`、业务命名 `INFERENCE`；`P=P2` INFERENCE 与 AF 归属未证（docs/351 §4）；`[0x28710c00]` 状态枚举解释与 2 级上层 BL `UNTESTED`（docs/351 §3）。六见证 PC 均属波形渲染链，未触及 `0x1803ba0`。

### 3.3 明确**不应**擅自修改的字面量与门禁常量（红线）

| 位置 | 字面量/判据 | 不改理由 |
|---|---|---|
| `check_g3_pass.py:22` | `GOLDEN_CANVAS_SHA=1758d7ab…dc694` | 已 PASS，且为唯一完整 Pass 写回证据（docs/359 §4） |
| `check_g3_pass.py:23-26` | `SNAP_HDR_EXPECT=(0x57415635,1062,281,0x400069)`、`SNAP_LEN_EXPECT=46616`、`SNAP_PAYLOAD_SHA=137b6d09…8129` | 已 PASS，功能快照判据 |
| `check_g3_pass.py:28-35` | `OW=233`、`HIST_END=238592`、`EDGE_OFF=715776`、`EDGE_ACTIVE_LEN=466`、`HIST_FULL_SUM=16711632`、`EDGES_ACTIVE_SHA=a89eeceb…bfc` | 已 PASS，布局与功能判据（docs/362 §2） |
| `check_g3_pass.py:34` | `SCRATCH_FULL_SHA=fa112332…cda4ea` | 虽与 hist-only 前缀静态等价，但 docs/364 `VERIFIED 文本证据` 全部指向「716,708 B 全量」，确证基线与生成命令 UNTESTED；**禁改、禁按 238,592 B 重写判据** |
| `check_g3_pass.py:43` | `SIDE_EXPECT["dump-1b000240.bin"]=73142309…a904` | 计数型 27→105 的功能预期未闭合（docs/362 §3）；**禁改为 r54 SHA 或计数字段豁免** |
| `check_g3_pass.py:50-52` | `THROUGHPUT_REF=101.0`、`THROUGHPUT_REL_TOL=0.01`、`GUEST_TARGET_S=8.0` | 宿主预算与性能门槛，不得放宽或以全网格等价替换字面 `guest-time-limit` |
| `check_g3_pass.py:149`、`analyze_v5_g3.py:81` | `OVERALL` 规则（FAIL/NOT_FOUND=0 才 PASS）与 v4 combo 逐字节基线 | 门禁规则本身；补写 `RESULT.md` 自报 PASS/FAIL 亦不得用于凑 PASS |
| 状态文件与文档体系 | `G3 FAIL`、`G4 BLOCKED`、222 排他/1 有界未证达（`0x1803ba0`）、真机 `NOT TESTED`、AF 补丁冻结 | 无新增运行期/基线确证前，任何字面解释均不构成状态变更；`docs/362 §2` 的口径不一致属 `INFERENCE`，不得升级为 `VERIFIED 历史口径` |

## §4 三个可选下一步方案（含耗时、授权与门禁影响）

| 维度 | **A：提供确证 716,708 B 全量基线/生成命令后只读定案** | **B：轻负载窗口令 guest 达 8.0 s 做一次受控观测** | **C：保持字面 FAIL 与 G4 BLOCKED，继续 AF/多主线静态线索** |
|---|---|---|---|
| 具体动作 | 由总控/用户提供 `fa112332…cda4ea` 对应的确证 716,708 B 全量基线文件路径或原始生成命令文本；随后只读 SHA/逐字节 diff 定案 F4，判断是否确属口径差异；不改脚本/期望值/旧文档 | 沿用与 B/C/D/E 完全相同的输入 SHA 与六见证 PC，仅在满足宿主门槛的轻负载窗口跑一次受控观测（`--wall-seconds`/外层超时配置使 `guest-time-limit` 先于墙钟触发，目标 guest ≥8.0 s），只读复核 `check_g3_pass.py`/`analyze_v5_g3.py` | 维持 STATIC ONLY 有界回溯：222 排他 / `0x1803ba0` 入口溯源、`[0x28710c00]` 门控、AF 多主线（`P=P2`/`0x4b1909e`/`0x4b190a8` 写者闭包）、既有 B/C/D/E dump 与计数语义分析 |
| 耗时估算 | 基线/命令立即可得：**5–15 min**（只读复核 + 新决策文档）；需外部检索/重建：数小时至数日且**超出本只读授权范围** | 门禁采样 CPU 连续 3 次 ≤40%（docs/352 §4 间隔 60 s ≈ 2–3 min）＋ 单次受控跑约 **10–13 min**（r54 wall 584–611 s、高负载，轻负载可能缩短）＋只读复核 5–10 min；合计 **≈20–30 min**，真实内存峰值 `NOT TESTED` | 每轮有界静态回溯（≤`0x400 B` 解码窗、≤2 级别名，docs/351 §1）约 **10–20 min**，可持续多轮；零动态等待 |
| 所需授权 | 总控/用户给出基线路径或生成命令文本 + 只读 diff 授权；若定案后要改判据/期望值，须**另行显式授权** | 用户显式拍板内存口径 A1/A2/A3（docs/356 §1.4，r53/r54 按 A1 与 `m07728`/`m07743`/`m07826`/`m07836` 放行）＋ 单次动态跑显式授权 ＋ CPU 例外是否继续适用需明确；docs/356 §2 已 VERIFIED **无低内存开关**，物理口径 A2/A3 下本机结构性 FAIL | 既有 STATIC ONLY 授权即可；不得扩窗无界 CFG、不改脚本/期望值/旧文档/`116`/状态文件、不触真机或原件、不提交推送 |
| 对 G3 门禁影响 | **仍 FAIL**（F1/F2/F3/N1 未消）；最多定案 F4 的归类，不产生 G3 PASS | 若 guest 达 8.0 s 且 `stop_reason` 转 `guest-time-limit`，仅消 F1；F2/F3/F4/N1 未消，**G3 仍 FAIL**；且 105 次计数与 `0x6001a08` 仅 1 次的原因仍未闭合 | **保持 FAIL 不变**（`15 PASS / 4 FAIL / 1 NOT_FOUND`），不修复也不豁免任一 FAIL |
| 对 G4 门禁影响 | **BLOCKED 不变** | **BLOCKED 不变**；G3 未过门禁不得进 G4，不写真机可用/可刷建议 | **BLOCKED 不变**；AF 归属未证与补丁冻结保持 |
| 对 222 排他 / 1 有界未证达（`0x1803ba0`）影响 | **不变**（`0x1803ba0` 运行期 x0 仍 UNTESTED） | **不变**（六见证 PC 不含 `0x1803ba0`，docs/359 §5.3） | **不变**；可继续静态线索但本轮不得声称闭合 222/1 |
| 主要风险/限制 | 若总控无法提供确证基线或生成命令，F4 继续保持 UNTESTED；禁止以静态等价反推历史口径 | 高负载扰动与 7.85 GiB 物理总量下真实峰值/硬页错误 NOT TESTED；CPU 与内存口径未决时**不合规**；即使跑成也无法改变 G3 字面 FAIL | 永远不能回答 F1/F2 的运行期预期、F4 的基线确证、H1/H2 终态闭合与任何真机行为 |

### 4.1 唯一下一步建议

**首选 A 的只读定案前置**：请总控提供/核验确证的 716,708 B 全量基线文件或生成 `fa112332…cda4ea` 的原始命令文本（对应 docs/362 §5、docs/364 §5 的唯一下一步），以便只读逐字节 diff 定案 F4；**在总控提供该输入前，维持 C 的零动态静态冻结状态，不启动 B**。理由：A 是当前唯一能消解 F4「口径差异 vs 未确证真缺口」二义性且不触碰宿主资源门禁的动作；B 需新的动态与内存口径授权且即使跑成仍无法使 G3 字面 PASS；C 完全合规但不能推进 F4 定案。无论选择哪项，本报告力范围内**均不修改校验脚本/期望值/旧文档/`116`/状态文件、不跑模拟器、不触真机**。

## §5 门禁边界确认（本文件不改变任何一项）

| 门禁/状态 | 值 | 本文件影响 |
|---|---|---|
| G3 字面门禁 | **FAIL**（`check_g3_pass.py` 15 PASS / 4 FAIL / 1 NOT_FOUND；`analyze_v5_g3.py` 9 PASS / 1 FAIL） | **不变**；四项 FAIL 与一项 NOT_FOUND 原样保留 |
| G4 | **BLOCKED** | **不变**；不进入 G4 |
| 222 排他 / 1 有界未证达 | **222 排他 / 1 有界未证达（`0x1803ba0` 运行期 x0 UNTESTED）** | **不变**；不得以六见证 PC 结果闭合 |
| 真机 X-H2S | **NOT TESTED** | **不变**；不写真机可用/可刷建议、不输出补丁地址、不触真机或原件 |
| AF 归属与补丁 | `P=P2` INFERENCE、AF 归属未证、补丁冻结 | **不变**；不命名 `0x4940588` 为 AF/追焦状态机 |
| 其他既有口径 | `0x1fdd3/0x1fdd4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE；CONFLICT 0（本口径内）；H1 CONFLICT 与 H2 终态未复现（docs/359） | **不变** |

## §6 只读脚本、输出与自检

- 新建文档：`E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/365_G3_GATE_DECISION_MATRIX_2026-12-31.md`（UTF-8 无 BOM / LF，创建前已核对同名不存在）。
- 本轮脚本与输出目录：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r57_gate_decision/`
  - `r57_verify.py` / `r57_verify.json`：只读复算 r54 各 dump SHA、scratch 四区段 SHA 与零字节数、`hist_sum`、首个差异偏移 `238592`、差异跨度 `478116 B`、`dump-1b000240.bin` 12×u32 逐词对照与差异偏移 `[0,4]`、`RESULT.md` 存在性。
  - `check_g3_pass_r54.txt`：只读复跑 `check_g3_pass.py` 的 20 项输出（`15/4/1 OVERALL=FAIL`）。
  - `analyze_v5_g3_r54.txt`：只读复跑 `analyze_v5_g3.py` 的 10 项输出（`9 PASS / 1 FAIL`）。
- 负结果声明：本轮未启动 `fujimod-emulator.exe`、未调用任何 CLI `--help`、未补丁/打包/写 SD、未触真机或固件/DAT 原件、未改旧文档/`docs/116`/`CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`、未提交或推送 GitHub、未生成图片；所有有界负结果均 `≠ 运行期不存在`。
