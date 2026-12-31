# 362 · scratch 全量 SHA 差异只读定位与计数型判据口径（EMULATOR ONLY / v7.30 / 真机 NOT TESTED）

> **口径与红线**：只读定位与口径核对，**未改校验脚本/门禁阈值/期望 SHA/旧文档/`docs/116`/状态文件、未跑模拟器、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径、未提交推送**。新建前已核对 `docs/362_SCRATCH_BYTE_DIFF_2026-12-31.md` 不存在；UTF-8 无 BOM / LF。证据分级：`VERIFIED（静态字节/SHA 只读计算）` / `STATIC INFERENCE` / `UNTESTED`。G3 字面门禁仍 **FAIL**，G4 **BLOCKED**，真机 **NOT TESTED**。
> **依据**：`docs/361_G3_LITERAL_GATE_DIFF_2026-12-31.md` §3；`E:/AIWorkspace/github/xh2s-inject/tools/check_g3_pass.py`（布局与期望常量）；`docs/305_G3_RUNTIME_TIMING_EVIDENCE_2026-12-30.md` §1.2、`docs/312_COMBO_COUNTER_CORRECTION_2026-12-30.md` §1–§2；`docs/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md` §3.4；`docs/256` §2.3 / `docs/258` §2.3 的期望 SHA 来源记录。

## §1 基线文件只读检索

在限定的三个本地目录 `E:/AIWorkspace/cache/tmp/wave_bridge/combo/run_g3_combo/`、`E:/AIWorkspace/cache/tmp/wave_core_v4/`、`E:/AIWorkspace/cache/tmp/wave_core_v5/` 内只读遍历 410 个文件按 SHA-256 匹配期望 `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`：**0 命中**。其中 716,708 B 同长文件仅 4 个（`run_g3_v5core`、`_b`、`_c`、`_d` 的 `dump-6300000.bin`，SHA 分别 `f7d62ad6…43fa`、`f7d62ad6…43fa`、`782e9184…61a3`、`2dc1c5b3…61a3`），均非期望基线；238,592 B 仅 `tools/rust_v5_hist.bin`（SHA `4e3f8a0e…c1a6`）。结论：**基线文件未找到，仅按布局推断**（并结合区段 SHA 只读核对），未臆造基线内容，未做全盘扫描。

## §2 `dump-6300000.bin` 布局区段核对与首个差异

`check_g3_pass.py:28-35` 布局常数：`OW=233`、`HIST_WORDS=OW*256=59648`、`HIST_END=HIST_WORDS*4=238592`、`EDGE_OFF=((OW*256*3+OW)-OW)*4=715776`、`EDGE_ACTIVE_LEN=OW*2=466`；文件全长 716,708 B。r54 产物 `E:/AIWorkspace/out/sdtest/runs/run_g3_six_witness_20261231_r54/dump-6300000.bin` 实测 SHA `f3df843adef8fd5fd6c7b4cdac0a57f45a0af8bd058781ca49f00c6fd982b1e6`（716,708 B）：

| 区段 | 偏移范围 | 长度 | 实测结论 |
|---|---|---:|---|
| hist | `0..238592` | 238,592 B | `hist_sum=16711632`（PASS）；**区段 SHA256 = `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`，与期望 `SCRATCH_FULL_SHA` 逐字符精确相等** |
| 间隙 | `238592..715776` | 477,184 B | 全零（nonzero_bytes=0） |
| edges 有效区 | `715776..716242` | 466 B | SHA `a89eeceb35dfdb9592352ea747079b97be7b62632f17b74c406ae3af013b8bfc`（PASS） |
| 尾区 | `716242..716708` | 466 B | 全零（nonzero_bytes=0） |

- **首个差异偏移与差异范围**：`238592`；差异范围 `[238592, 716708)` 共 **478,116 B**（r54 相对期望 SHA 所覆盖的 238,592 B 前缀多出的字节），其中 `[238592,715776)` 477,184 B 全零、`[715776,716242)` 466 B 为 edges 有效区、`[716242,716708)` 466 B 全零。在 `0..238591` 内，期望 SHA 对应的字节序列与 r54 的 hist 区段一致（SHA-256 精确匹配，未发现功能字节差异；若按 SHA-256 抗碰撞性归因）。
- **是否仅非功能尾区**：**否**。多出的 478,116 B 并非纯非功能尾区，中间含 466 B 功能 edges 有效区（但其独立 SHA 判据 PASS）；其余 477,184 B 全零间隙与 466 B 全零尾区无功能字节。更准确的定性是**哈希覆盖长度/口径不一致**：期望 `fa112332…` 实测等价于 hist-only 238,592 B 区段 SHA，而 `check_g3_pass.py:309-312` 对 716,708 B 全量求 SHA，故全量 SHA 必然 FAIL；`hist_sum` 与 edges 有效区两项功能判据均 PASS，未出现未知/污染字节。基线文件未找到，上述成因属 `STATIC INFERENCE`，原因终验 `UNTESTED`，**不自行改写期望 SHA**。
- **布局旁证**：上述 4 个 v5 同长 716,708 B dump 的间隙 SHA 均为 `a50f5ca5…8d50e`、尾区 SHA 均为 `d47fec98…6f280`，与 r54 逐字节一致，仅 hist/edges 随采样进度变化，佐证 716,708 B 布局稳定。
**【2026-12-31 13:02 由 docs/364 补充限定】**：上述「期望 SHA 等价 hist-only 238,592 B」系 2026-12-31 静态等价发现（VERIFIED 静态 SHA），**不是**历史生成口径证据；docs/364 以 VERIFIED 文本证据确认首次记录 `run_g3_v5core_c/RESULT.md:32` 等均称「716,708 B 全量 scratch / HOST 全网格预测」，历史生成口径与确证基线仍 UNTESTED。

> **溯源引用**：期望 SHA 字面量历史生成口径核对见 `docs/364_SCRATCH_SHA_PROVENANCE_2026-12-31.md`（§1、§3）。

## §3 `dump-1b000240.bin` 计数型判据适用口径

- r54 `dump-1b000240.bin` 48 B，SHA `322adc488b5e16c6b1fe20309c19a8c8e3a4bbefab665d706289247545fdbe59`；首 8 B `69000000 69000000` = 105/105；12×u32 小端 = `[105,105,0,0,0,0,0,0,0,1,0,0]`。
- v4 combo 基线 `E:/AIWorkspace/cache/tmp/wave_bridge/combo/run_g3_combo/dump-1b000240.bin` 48 B，SHA `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`；12×u32 = `[27,27,0,0,0,0,0,0,0,1,0,0]`。逐字节差异仅偏移 `0` 与 `4`（前 2 个 u32，27→105），后 10 词全同。
- 语义（docs/305 §1.2 / docs/312 §1 已 VERIFIED）：`0x1b000240` 为 combo 桥/`wave_render_rgba` 调用计数（每次进入无条件 +1），`0x1b000244` 为 geometry-zero 计数（同值），与「初值异常」无关；v4 的 27 是 v4 运行期调用次数，与 r54 的 105 次不具字面 SHA 等价性。105 次是否属预期、是否影响 G3 功能 **UNTESTED**；字面 SHA 判据仍 FAIL，不自行改写 `check_g3_pass.py` 与 `analyze_v5_g3.py` 的期望值。

## §4 门禁影响

**门禁无变化**：`check_g3_pass.py` 仍 `PASS=15 FAIL=4 NOT_FOUND=1 OVERALL=FAIL`，`analyze_v5_g3.py` 仍 `9 PASS / 1 FAIL`；本轮仅定位差异与明确口径，未豁免或修复任一 FAIL。G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达（`0x1803ba0` 运行期 x0 UNTESTED）、AF 归属未证与补丁冻结、真机 X-H2S NOT TESTED 均不变；不写真机可用/可刷建议，不输出补丁地址。

## §5 唯一下一步

由总控决定是否基于 §2「期望 SHA 等价于 hist-only 238,592 B 区段」的只读证据，决定是否要求提供确证的 716,708 B 基线文件做最终逐字节 diff 或调整 `SCRATCH_FULL_SHA` 的判据口径；在此之前不改脚本/期望值、不进 G4、不写真机建议、不触真机或原件。

## §6 只读脚本与输出

- `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r55_scratch_diff/find_baseline.py`、`baseline_search.json`（716,708 B 定长 SHA 检索）
- `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r55_scratch_diff/find_sha_any_size.py`、`baseline_search_any_size.json`（410 文件不限大小 SHA 检索）
- `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r55_scratch_diff/analyze_diff.py`、`analysis.json`（区段 SHA/hist_sum、同长参照 diff、计数器逐词对照）
