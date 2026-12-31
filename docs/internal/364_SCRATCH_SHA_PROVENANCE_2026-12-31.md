# 364 · `SCRATCH_FULL_SHA` 字面量溯源与生成口径核对（READ-ONLY / EMULATOR ONLY / v7.30 / 真机 NOT TESTED）

> **口径与红线**：只读文本溯源，**未改校验脚本/期望值/旧文档/`docs/116`/状态文件、未跑模拟器、未触真机/原件、未提交推送**。新建前已核对 `docs/364_SCRATCH_SHA_PROVENANCE_2026-12-31.md` 不存在；UTF-8 无 BOM / LF。证据分级：`VERIFIED（文本证据）` / `VERIFIED（静态字节/SHA）` / `STATIC INFERENCE` / `UNTESTED`。G3 字面门禁仍 **FAIL**，G4 **BLOCKED**，真机 **NOT TESTED**。
> **待溯源字面量**：`fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`（`E:/AIWorkspace/github/xh2s-inject/tools/check_g3_pass.py:34` `SCRATCH_FULL_SHA`；比对逻辑 `:309-312` 对 `dump-6300000.bin` 全量 `read_bytes()` 求 SHA）。

## §1 结论与分级

**`UNTESTED/基线未确证`**：限定本地项目/仓库/缓存文本中**未找到文本证据证明「期望 SHA 来自某次 v4/v5 运行对 `dump-6300000.bin` 前 238,592 B（hist-only）求 SHA」**，也**未找到生成该字面量的确切命令/脚本或确证的 716,708 B 全量基线文件**。

- `VERIFIED（文本证据）` 的字面来源时序：首次本地文本出现为 `run_g3_v5core_c/RESULT.md:32`（2026-12-29 17:28:14），当时即标注为 **716,708 B 全量 scratch 的 HOST 全网格预测/全量 SHA**，与「hist-only 238,592 B 求 SHA」的口径相反；后续 `docs/256:57`、`docs/258:53`、`docs/268:144`、`docs/304:42`、`check_g3_pass.py:34` 全部沿用「全量 / 全网格预测」表述。
- `VERIFIED（静态 SHA，docs/362 §2）`：r54 `dump-6300000.bin` 的 `[0,238592)` hist 区段 SHA256 精确等于该字面量；但这属于 2026-12-31 的**静态等价发现**，不能反推字面量的历史生成口径（不是 `VERIFIED（文本证据）`）。
- `docs/362 §1` 限定 410 文件按 SHA-256 检索期望值 **0 命中**，716,708 B 同长文件 4 个均非期望基线；238,592 B 仅 `tools/rust_v5_hist.bin`（SHA `4e3f8a0e…c1a6`）。故「确有 716,708 B 全量基线」亦 `UNTESTED/基线未确证`。**不得臆造生成过程或基线内容。**

## §2 三个缓存目录文本核对（README/RESULT/log/py）

| 目录 | 字面量命中（路径:行号） | 对应文件大小记录 |
|---|---|---|
| `E:/AIWorkspace/cache/tmp/wave_core_v4/` | 0 | 无该字面量记录；`tools/host_parity.py:36-37` 仅定义 `SCRATCH_BYTES_V4 = 716,708` |
| `E:/AIWorkspace/cache/tmp/wave_core_v5/` | `run_g3_v5core_c/RESULT.md:32,44`；`run_g3_v5core_d/RESULT.md:33,46`；`tools/check_g3_pass.py:34` | `RESULT.md` `:31` / `:32` 明记 `dump-6300000.bin, 716708 B` 与 `full scratch SHA256 782e9184…` vs `prediction fa112332…`；`:44` 简写 `scratch SHA 782e9184... vs fa112332...`；`run_d` `:32` / `:33` 明记 `716708 B`、`full scratch SHA256 2dc1c5b3…` vs `prediction fa112332…`；`:46` 简写对照；`tools/check_g3_pass.py:34` 与 `:309-312` 全量比对 |
| `E:/AIWorkspace/cache/tmp/wave_bridge/combo/` | 0 | 无该字面量记录 |

**关键判读**：`wave_core_v5` 的 5 处命中全部把 `fa112332…` 与 **716,708 B 全量 scratch 的预测值**配对；三个目录内**无任何 README/RESULT/log/py 文本**把该 SHA 与 `238,592 B`、`hist-only` 或前 `[0,238592)` 切片关联。

## §3 首次出现与仓库/项目文档时序

| 时间（本地） | 路径:行号 | 原文口径 |
|---|---|---|
| 2026-12-29 17:28:14 | `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_c/RESULT.md:32` | 最早文本命中：`full scratch SHA256 782e9184… (prediction fa112332…)`，实测 716,708 B（`RESULT.md:31`） |
| 2026-12-29 17:31:47 | `docs/256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md:57`（git `57ba8a9` 17:35:50，仓库 `docs/internal/256…:57`） | `scratch dump 全量 SHA 782e9184…；预期全量 fa112332…` |
| 2026-12-29 17:44:10 | `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_d/RESULT.md:33` | `716708 B`；`full scratch SHA256 2dc1c5b3… (prediction fa112332…)` |
| 2026-12-29 17:46:01 | `docs/258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md:53` | `716,708 B`；`全量 SHA256 2dc1c5b3…（全网格预测 fa112332…）` |
| 2026-12-30 09:06:29 / 09:10:30 | `wave_core_v5/tools/check_g3_pass.py:34`；`E:/AIWorkspace/github/xh2s-inject/tools/check_g3_pass.py:34`（git `0da5e48`） | `SCRATCH_FULL_SHA = "fa112332…"`；`:309-312` 对全量 `read_bytes()` 判等 |
| 2026-12-30 09:22:00 | `docs/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md:144` | `hist_sum=16711632`（host 全网格）、`全量 SHA fa112332…` |
| 2026-12-30 14:26:41 | `docs/304_G3_GRID_PROGRESS_TRIAGE_2026-12-30.md:42` | `scratch 全量 SHA 必为 fa112332…` |
| 2026-12-31 12:56–12:57 | `docs/362_SCRATCH_BYTE_DIFF_2026-12-31.md:8,16,21,22`；`docs/361_G3_LITERAL_GATE_DIFF_2026-12-31.md:13,26` | 事后静态等价：`r54 [0,238592)` SHA == `SCRATCH_FULL_SHA`；成因 `STATIC INFERENCE`，基线未找到 |

- `git log --all -S "fa112332…"` 首次入库提交为 `57ba8a9`（2026-12-29 17:35:50）；`git log -S "SCRATCH_FULL_SHA" -- tools/check_g3_pass.py` 唯一引入提交为 `0da5e48`（2026-12-30）。上述仓库提交均未附带生成该 SHA 的命令或基线文件文本。
- `docs/116_EVIDENCE_LEDGER_2026-12-23.md:440` 亦仅转述 `预期 fa112332…`（`VERIFIED-RUN + VERIFIED（host 对照）`），未给出生成口径。

## §4 门禁影响

**门禁无变化**：未改 `check_g3_pass.py` 的 `SCRATCH_FULL_SHA` 与任何判据，G3 字面门禁维持 **FAIL**（`PASS=15 FAIL=4 NOT_FOUND=1 OVERALL=FAIL`），G4 **BLOCKED**，222 排他 / 1 有界未证达（`0x1803ba0` 运行期 x0 UNTESTED）、AF 归属未证与补丁冻结、真机 X-H2S **NOT TESTED** 均不变；不写真机可用/可刷建议，不输出补丁地址。

## §5 唯一下一步

由总控决定是否提供/核验确证的 716,708 B 全量基线文件或生成 `fa112332…` 的原始命令文本，以定案字面量生成口径；在此之前不改 `check_g3_pass.py` 期望值、不进 G4、不写真机建议、不触真机或原件。

## §6 只读脚本与输出

- `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r56_sha_provenance/r56_provenance_grep.py`、`provenance_grep.json`（只读文本 grep：475 个文本文件、13 处字面量命中，按 mtime 排序）
