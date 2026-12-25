# 233 — L4：`wave_core_v4` 的 `Parade` / `Vector` / `Histogram` 模式与极端帧补测（host 复刻）

> **HOST REPLICA ONLY（未编译、未上设备、未跑模拟器）**
> 本轮只写 E 盘：新增 `cache/tmp/wave_core_v4/tools/mode_coverage.py`、其运行输出 `mode_coverage_out.txt` 与本文；**未改 `host_parity.py`、未改 `src/lib.rs`、未跑 `cargo/rustc`（本机无 cargo/rustc）、未跑模拟器、未联网、未 git、未动 `CONTINUOUS_TASKS.md`、未删任何文件**。
> 结论等级统一为 **L3 `VERIFIED` / host 复刻（Python 语义等价）**；真机/AArch64 二进制行为一律 **L7 `未测`**。`L1 VERIFIED-DEVICE = 0`，`L2 VERIFIED-RUN = 0`。

复跑命令（约 1 分 54 秒，纯 stdlib，只读仓库、只写自身 stdout）：

```bash
cd E:/AIWorkspace/cache/tmp/wave_core_v4/tools
python -B mode_coverage.py --selftest > mode_coverage_out.txt 2>&1   # 退出码 0=全过, 1=有 FAIL
```

基线未变：同轮内先 `import host_parity` 并重跑其 `selftest()` → `28/28 assertions`，参考画布 sha 仍为 `a1be0ba7d0fdb8ac93e5a6e4561dc3cf11ef2fee54a1a66abea8ed6b5aa0fca3`（断言 `BASE.host_parity_selftest_28_of_28_still_passes` / `BASE.reference_canvas_sha_unchanged` 均 PASS）。

---

## 0. 一句话（三模式 + 极端帧是否都过）

**功能断言（按 `src/lib.rs` 语义、即 Rust 截断除法口径复刻）**：`Vector`(mode 4) 与 `Histogram`(mode 5) 全过；`Parade`(mode 3)/`ParadeWhite`(mode 2) 的亮度桶、`rhist`/`bhist` 逐桶、`edges`、画布重建全过，**但"R/G/B 各自的能量与输入一致"这一条对红段为 FAIL**——核把 `g` 写进了 `rhist`（`src/lib.rs:407`），红段画的是 luma（`src/lib.rs:806-817`），**R 通道在整个 Parade 路径从未被采样**（缺陷 **F1**，继承自 legacy `display.rs:821/828`）。

**极端帧**：16 种帧型/几何 × 5 模式 = 80 个子用例 + 1 个垃圾 config 用例，**81/81 PASS**（`rc` 符合预期、输出长度不变、面板外面板字节 0 改动、alpha 0 改动、不抛异常）。

**总账**：断言 **560 PASS / 7 FAIL / 567**；用例 **92 PASS / 4 FAIL / 96**（FAIL 的 4 个用例 = `P1`、`P2` 由 F1 引起；`V1h`、`V2h` 是 `host_parity.py` 原样输出、受 F2 影响）。
**7 条 FAIL 全部对应 3 个缺陷**：F1（核的 Parade 红段语义，1 问题 × 2 个模式断言）、F2（`host_parity.py` Vector 色度除法 floor ≠ Rust 截断，4 条断言）、F3（`host_parity.py` Vector scratch 回读恒为 0，1 条断言）。**未改任何预期值去迁就实现**。

---

## 1. 用例矩阵（表：用例/输入/输出 sha/关键统计/判定）

配置字（`Config::from_bits` 位域见 `src/lib.rs:168-198`；layout 4 @1062×281 → 面板 `(723,182,233,50)`）：
`luma=0x400069`、`paradeWhite=0x40006A`、`parade=0x40006B`、`vector=0x40006C`、`histogram=0x40006D`（均 `matrix=Rec709, scope_v2=1, envelope=1`）；`P3` 用 `0x400003`（Rec601, v2=0, env=0）；`V4` 用 `0x40000C`（Rec709, v2=0）。

### 1.1 模式用例（15）

| 用例 | 输入 | 输出 sha 前 12 位 | 关键统计 | 判定 |
|---|---|---|---|---|
| `P1` | synthetic_rgba(1062x281) | `dbdc9c2a86c8` | rc=0; weight=56 sampled=295893 skipped=2529 energy=16570008 per_seg_samples=[3653, 3934] edges_first_l... | FAIL |
| `P2` | synthetic_rgba(1062x281) | `b7b8218a082a` | rc=0; energy=16570008 | FAIL |
| `P3` | synthetic_rgba(1062x281) | `c9857c540904` | rc=0; weight=1 energy=295893 | PASS |
| `PARADE.black_probe` | all-black 1062x281 | `f2e2f2c5ab6a` | rc=0; lane_draw_calls=[77, 77, 79] mism=0 | PASS |
| `PARADEWHITE.black_probe` | all-black 1062x281 | `323271238754` | rc=0; lane_draw_calls=[77, 77, 79] mism=0 | PASS |
| `V1` | 10-band palette 1062x281 | `ea03a1c08567` | rc=0; vhist_sum=298422 nonzero_bins=8 centre_cnt=89358 miscl=0 | PASS |
| `V1h` | 10-band palette 1062x281 (as-shipped harness) | `6f21499e186e` | rc=0; note=harness floor-div bug VEC-HARNESS-01; do not use | FAIL |
| `V2` | synthetic_rgba(1062x281) | `b3ec6eb55b38` | rc=0; vhist_sum=298422 nonzero_bins=7105 max_cnt=257 max_alpha=230 miscl=0 | PASS |
| `V2h` | synthetic_rgba(1062x281) (as-shipped harness) | `6b3d5df97402` | rc=0; vhist_sum=None note=floor-div chroma; scratch readout broken | FAIL |
| `V3-1hit` | gray 128 + 1 cyan px | `a872403a7fe8` | rc=0; cyan_bin_cnt=1 alpha=3 centre_cnt=298421 | PASS |
| `V3-2hit` | gray 128 + 2 cyan px | `67a1437b8489` | rc=0; cyan_bin_cnt=2 alpha=6 centre_cnt=298420 | PASS |
| `V3-8hit` | gray 128 + 8 cyan px | `099da70c4cc2` | rc=0; cyan_bin_cnt=8 alpha=22 centre_cnt=298414 | PASS |
| `V4` | gray 128 + 1 cyan px (non-v2) | `0c11ef6f34fb` | rc=0; alpha=12 | PASS |
| `H1` | synthetic_rgba(1062x281) | `4e56d29c914d` | rc=0; peak=1167 sum_r=298422 sum_g=298422 sum_b=298422 miscl=0 | PASS |
| `H2` | R/G/B-separated sparse 1062x281 | `a293a2f41c39` | rc=0; bins_decoded=132 sum_decoded_bh=3084 sum_expected_bh=3084 max_bh=48 nonzero_cols=132 miscl=0 | PASS |

> 说明：`V1h` / `V2h` 是**同一个输入帧**交给 `host_parity.py` **原样**（未替换 `chroma_uv`）渲染的结果，列出仅为量化 F2 的偏差；`Vector` 的核语义基准取带 Rust 截断除法的 `V1`/`V2`。`P1`/`P2` 的 `FAIL` 仅来自 F1 那一条按位比较断言（其余子断言均 PASS，见 §2）。
> `P1` 统计中 `weight=56, sampled=295893, skipped=2529, energy=16570008`；`P3`：`weight=1, energy=295893`。

### 1.2 极端帧用例（16 帧型 × 5 模式 = 80，+1 个垃圾 config = 81；单元格 = `判定 sha前12位 rc`）

| 帧型 | 输入 | luma | paradeW | parade | vector | hist | 组判定 |
|---|---|---|---|---|---|---|---|
| `Eblack` | all-black (0,0,0,255) | PASS `19c16ff98ddf` rc=0 | PASS `323271238754` rc=0 | PASS `f2e2f2c5ab6a` rc=0 | PASS `38552c015290` rc=0 | PASS `f06b2c7df232` rc=0 | 5/5 PASS |
| `Ewhite` | all-white (255,255,255,255) | PASS `40747c763937` rc=0 | PASS `f883a4a8e21c` rc=0 | PASS `a383073d0d6a` rc=0 | PASS `bc46947ae0a5` rc=0 | PASS `22d9a67a6fcf` rc=0 | 5/5 PASS |
| `Ezero` | zero frame (0,0,0,0) alpha=0 | PASS `6aa7e045b506` rc=0 | PASS `678821755500` rc=0 | PASS `4bf9257abc57` rc=0 | PASS `7a1356987746` rc=0 | PASS `a1bafdb419c7` rc=0 | 5/5 PASS |
| `Esingle` | single lit pixel (white at centre) | PASS `6821f60fcd33` rc=0 | PASS `eaadf15d18f2` rc=0 | PASS `98f7fc6cb46b` rc=0 | PASS `898434574bc7` rc=0 | PASS `34b17e37ea56` rc=0 | 5/5 PASS |
| `EallFF` | all-0xFF bytes (max u8 incl. alpha) | PASS `40747c763937` rc=0 | PASS `f883a4a8e21c` rc=0 | PASS `a383073d0d6a` rc=0 | PASS `bc46947ae0a5` rc=0 | PASS `22d9a67a6fcf` rc=0 | 5/5 PASS |
| `Ew0` | width 0 (degenerate) | PASS `e3b0c44298fc` rc=1 | PASS `e3b0c44298fc` rc=1 | PASS `e3b0c44298fc` rc=1 | PASS `e3b0c44298fc` rc=1 | PASS `e3b0c44298fc` rc=1 | 5/5 PASS |
| `Eh0` | height 0 (degenerate) | PASS `e3b0c44298fc` rc=1 | PASS `e3b0c44298fc` rc=1 | PASS `e3b0c44298fc` rc=1 | PASS `e3b0c44298fc` rc=1 | PASS `e3b0c44298fc` rc=1 | 5/5 PASS |
| `Ew1` | width 1 (degenerate, ow=0) | PASS `368ff42ae6b3` rc=2 | PASS `368ff42ae6b3` rc=2 | PASS `368ff42ae6b3` rc=2 | PASS `368ff42ae6b3` rc=2 | PASS `368ff42ae6b3` rc=2 | 5/5 PASS |
| `Eh1` | height 1 (degenerate, h<8) | PASS `3720f1e9b109` rc=1 | PASS `3720f1e9b109` rc=1 | PASS `3720f1e9b109` rc=1 | PASS `3720f1e9b109` rc=1 | PASS `3720f1e9b109` rc=1 | 5/5 PASS |
| `Eh7` | height 7 (below h<8 gate) | PASS `3742be35d78e` rc=1 | PASS `3742be35d78e` rc=1 | PASS `3742be35d78e` rc=1 | PASS `3742be35d78e` rc=1 | PASS `3742be35d78e` rc=1 | 5/5 PASS |
| `Eh44` | height 44 (oh=7 <8 gate) | PASS `87e48ca84f56` rc=2 | PASS `87e48ca84f56` rc=2 | PASS `87e48ca84f56` rc=2 | PASS `87e48ca84f56` rc=2 | PASS `87e48ca84f56` rc=2 | 5/5 PASS |
| `Ew5` | width 5 (ow=1 minimal panel) | PASS `e4c2c2d084a3` rc=0 | PASS `c1f1746050b5` rc=0 | PASS `e49a725a7409` rc=0 | PASS `839a3a12dda8` rc=0 | PASS `66b7c754a3a6` rc=0 | 5/5 PASS |
| `Eh45` | height 45 (oh=8 minimal panel) | PASS `8dd1d6dc6430` rc=0 | PASS `0b20cb5a4202` rc=0 | PASS `769499273474` rc=0 | PASS `9e316cae2179` rc=0 | PASS `ad0f64a98c1a` rc=0 | 5/5 PASS |
| `Ew1061` | width 1061 (not 4-aligned) | PASS `52029199259f` rc=0 | PASS `cdcdb1585359` rc=0 | PASS `494072c15896` rc=0 | PASS `5e39a1bd3843` rc=0 | PASS `dd4b63243969` rc=0 | 5/5 PASS |
| `Eh279` | height 279 (odd height) | PASS `1e68475759ee` rc=0 | PASS `6df337a011e1` rc=0 | PASS `5c69104909a7` rc=0 | PASS `f19fff4ff3fc` rc=0 | PASS `3206a7f43d25` rc=0 | 5/5 PASS |
| `Ew1061h279` | width 1061 x height 279 (both) | PASS `39fa02daf7a6` rc=0 | PASS `179ae82e59fc` rc=0 | PASS `c38eccb16cf5` rc=0 | PASS `f786b54129ca` rc=0 | PASS `85d220faa4b4` rc=0 | 5/5 PASS |
| `E-cfg` | config=0xFFFFFFFF (all bits set) luma-ish fallback | PASS `7c05ff842b7c` rc=0 | 单用例；mode 回退 Luma / matrix 601 / layout 15，`ow=881` | 1/1 PASS |

> 所有 `rc=0` 的极端用例均另断言：`canvas_len_unchanged`（输出字节数 = `w*h*4`）、`alpha_preserved`（alpha 改动 0 px）、`outside_panel_untouched`（面板外改动 0 px）、`scratch_words`（`3*cells*256+cells`，`cells=parade_seg(ow)` 对 parade/white，否则 `ow`）；`rc≠0` 的用例断言 `canvas_byte_identical_to_input` 且 `scratch_none_on_error`。`Ezero/*` 额外断言 alpha 全画布保持 0（标签字模仍写 RGB、不改 alpha，`rgb_nonzero_px=646`）。`EallFF/*` 与 `Ewhite/*` 五模式画布逐字节相等（`all-0xFF == all-255` 自洽检查）。
> 错误返回：`w=0`/`h=0`/`h=1`/`h=7` → `rc=1`；`w=1`（`ow=0`）、`h=44`（`oh=7<8`）→ `rc=2`，均与 `src/lib.rs:863-871` 的闸门一致。

---

## 2. Parade 断言

对象：`src/lib.rs:344-428`（`sample_wave_grid`，`parade=true`）、`:783-838`（合成）。`ow=233, seg=parade_seg(233)=77, 3*seg=231, ow%seg=2`。

**2.1 逐桶能量（P1：mode 3 synthetic 1062×281 Rec709 v2）**

- 独立重算（`parade_expected_arrays`）：对每个源像素 `px=x*233//1062; px3=px//3; px3>=77` 丢弃；`weight=column_weight_q8(1062,233)=56`；luma 走 Q8 双桶插值（`low+high=weight`），G/B 经 `g<<8`/`b<<8` 整值落单桶。
- `hist == luma_exp`（`sum=16570008`）、`rhist == G_exp`（`16570008`）、`bhist == B_exp`（`16570008`）**逐元素全等**（各 77×256 桶）。
- 能量守恒：三数组总和均 `= weight × sampled = 56 × 295893 = 16,570,008`。
- **`rhist == R_exp` 为 False → FAIL（F1）**；`rhist == G_exp` 为 True，且 `hist(luma) != R_exp`。
- `edges == 独立 min/max luma`（`edges[0]=(0,249)`、`edges[-1]=(6,249)`；全 77 格全等）。
- 分段抽样数：每格 281 行 × 13 或 14 个源列 → 每格 3653 或 3934 个样本（`per_seg` 仅这两种值）；`skipped=2529 = 9 源列 × 281 行`（源列 `px*∈{231,232}`，对应 x≈1053..1061 的 9 列，占 0.85%）。
- `P3`（Rec601, `scope_v2=0, envelope=0`）：三数组逐桶全等、和 `295,893`（`weight=1`），说明非 v2 的整值累加路径同样对；该用例 `rhist==G` 也是真。

**2.2 画布（从核 scratch 回读字重建）**

- 用 `wave_render_rgba` 返回的打包字（`hist|rhist|bhist|edges`，59,213 u32）独立重建 `dim_backdrop → 边框 → 点云 → (标签除外)`，与核画布在标签矩形外 **0 像素不一致**（P1、P2、P3 与两个探针均 `mismatch_px=0`）。
- 233 列全部被点亮：每列非零桶数 `min=241, max=256`；三条 lane 的绘制次数（非零桶计数）`[luma 18753, G 19712, B 20224]`（P1）。
- 标签覆盖左上角 `(ox..ox+96, oy..oy+12)`，重建对比时显式排除该矩形（其正确性由既有 28 条 `--selftest` 覆盖）。

**2.3 分区域/边界与颜色（受控背景探针）**

- 背景：synthetic 帧底层不同，半透明 `a<=230` 下"主导色"判定会被背景污染，故颜色断言改在**纯黑帧**（dim 背景=0，point 落在底边框行 `yr=49`）上做；这也是 luma=0 的极端帧 `Eblack/parade` 的画布（sha `f2e2f2c5ab6a`）。
- `PARADE.black_probe`（sha `f2e2f2c5ab6a`）与 `PARADEWHITE.black_probe`（sha `323271238754`）：重建 0 失配；强迹像素每 lane `good=[76,77,78], bad=0`。
  - 红段样例 `(ox+20, oy+49)` = `(244,75,70)`（底色 `(255,70,70)` 叠琥珀边框）；绿段 `(ox+100,…,)` → `(77,220,106)`；蓝段 `(ox+160)` → `(86,139,236)`。
  - ParadeWhite：`(226,224,218)`（`235,235,235` 叠边框，max-min=8 中性）；`P2 != P1` 的 sha（`b7b8218a082a` vs `dbdc9c2a86c8`），且两者 scratch 三数组完全相同——**仅 lane 颜色不同**。
- **尾部岛（ow=233=3·77+2）**：`x=231` → `(seg_idx,src_x)=(2,0)`、`x=232` → `(2,1)`，与 `x=154→(2,0)`、`x=155→(2,1)` 同映射；纯黑底上**画布列 `ox+231` 与 `ox+154` 逐字节相同**（`PARADE.tail_column_231_identical_to_154_on_black` PASS）。`ox+232` 同时是右边框列（边框先画、点云后叠），故不与 `ox+155` 逐字节相同；synthetic 底上因烘焙背景不同两列最终字节也不同。结论：第 231/232 列是蓝段 `src_x=0,1` 的**重复显示岛**，不是独立数据列（观察 O1，非崩溃）。

**2.4 判定**：`P1` FAIL（仅 F1 一条）、`P2` FAIL（仅 F1 一条，白模式与 RGB 共用同一采样）、`P3` PASS、两个探针 PASS。其余全部子断言 PASS。

---

## 3. Vector 断言

对象：`src/lib.rs:677-726`（渲染）、`:446-486`（`VECTOR_ALPHA_LUT`/`vector_alpha`/`chroma_uv`）。scratch 需求 `hist.len() >= ow*oh = 233×50 = 11650`（实际 scratch `233×256=59648`，足）。

**3.1 `vector_alpha` 单调性与命中数（LUT 直接 + 画布像素双重验证）**

`cnt→alpha`：`0→0, 1→3, 2→6, 3→8, 4→11, 8→22, 16→44, 32→78, 64→125, 128→183, 192→230, 254→230, 255→230`。
- `alpha(0)=0`；**`alpha(1)=3 ≤ 3`**（既有单测口径 `vector_alpha_monotonic_and_single_hit_at_most_3`，`src/lib.rs:1031-1044`）；1..255 全程非降；上限 230 且 `alpha(255)=230`；`alpha(256)==alpha(255)==alpha(0xFFFF)==230`；`alpha(64)=125 > alpha(4)=11`。
- 画布侧（灰 128 帧，青 `(0,255,255)` 命中落在 bin `(vx=142,vy=49)`→像素 `(865,231)`；其余全落中心 `(116,25)`）：
  - 1 命中：`vhist[cyan]=1, centre=298421`；像素 `(70,71,71) == blend(dim=70, (80,230,180), a=3)`。
  - 2 命中：`vhist=2, centre=298420`；像素 `(70,73,72) == blend(..., a=6)`。
  - 8 命中：`vhist=8, centre=298414`；像素 `(70,83,79) == blend(..., a=22)`；`alpha(1) ≤ alpha(2) ≤ alpha(8)` 且 `3<6<22` 严格递增。
  - 非 v2（`scope_v2=0`）：1 命中旧口径 `alpha=min(1,20)*12=12`，像素 `(70,77,75)` 与公式一致（`src/lib.rs:710-714`）。
  - 三张稀疏帧与独立期望画布 **0 像素差**；四张帧 `sum(vhist)==298422`。

**3.2 色度落点象限（Rec709 6 原色/间色，`chroma_uv_rust`）**

| 颜色 | rgb | y | u | v | (vx,vy) | 期望象限 sign(u-128,v-128) | 实得 | 落点计数 |
|---|---|---|---|---|---|---|---|---|
| red | (255,0,0) | 53 | 100 | 255 | (91,0) | (-1,+1) | (-1,+1) | 30067 |
| yellow | (255,255,0) | 236 | 1 | 140 | (0,23) | (-1,+1) | (-1,+1) | 29786 |
| green | (0,255,0) | 182 | 30 | 13 | (27,47) | (-1,-1) | (-1,-1) | 29786 |
| cyan | (0,255,255) | 201 | 157 | 1 | (142,49) | (+1,-1) | (+1,-1) | 29786 |
| blue | (0,0,255) | 19 | 255 | 117 | (232,27) | (+1,-1) | (+1,-1) | 29786 |
| magenta | (255,0,255) | 71 | 226 | 244 | (205,3) | (+1,+1) | (+1,+1) | 30067 |
| white/black/gray128/skin | 见脚本 | — | 128/128 | 128/128 | (116,25) 中心 | 中心 | 中心 | 合并 89358；skin (100,170)→(91,17) 29786 |

- 10 段色带帧（每段 1062/10 列宽 × 281 行；红/洋红段 107 列=30067 px，其余 106 列=29786 px）：`vhist` 8 个非零 bin，**和各 = 298,422**；`white/black/gray128` 三色精确合并到中心 bin `count=89,358 = 3×29786`（`VEC.palette_white_black_gray_merge_at_centre` PASS）。
- 逐色断言 `vhist[idx]==band_px` 全 PASS；渲染像素与 `blend(dim, (80,230,180), vector_alpha(cnt))` 逐 bin 全等（7 个可见 bin；红 bin `(91,0)` 被标签矩形遮住，单独由画布整幅 0 差与重建覆盖）。
- 象限规则对 3 矩阵 × 15 色：`sign(u-128)=sign(b-y)`、`sign(v-128)=sign(r-y)`、差值 0 恰为 128（`VEC.chroma_sign_rule_45_colours` PASS）。
- 整幅画布与独立期望（`expected_vector_canvas`，Rust 截断口径）**0 像素差**：palette `diff_px=0/298422`，synthetic `diff_px=0/298422`（`V2` sha `b3ec6eb55b38`，`vhist sum=298422, nonzero=7105, max_cnt=257, alpha(max)=230`）。

**3.3 判定**：`V1`、`V2`、`V3-1hit/2hit/8hit`、`V4` 均 PASS；`V1h`/`V2h`（host_parity 原样）FAIL，原因见 F2/F3，属对拍器缺陷而非核。

---

## 4. Histogram 逐桶断言

对象：`src/lib.rs:727-779`。注意该分支用**栈上局部数组** `hr/hg/hb`（不在 scratch 内），故"逐桶"只能从渲染出的柱高反推 + 独立整幅期望双重验证。

**4.1 混合帧 H1（synthetic 1062×281, mode 5）**

- 独立 `expected_hist_canvas`（重数 3 通道直方图 → `dim → 逐通道逐桶柱 → label`）与核画布 **整幅 0 像素差**（1,193,688 B，含标签区）；
- 输入桶和：`sum(hr)=sum(hg)=sum(hb)=298,422=N`，`peak=1167`；`bar_w=(233+255)//256=1`，`levels=oh-2=48`；`bh=count*48//peak`。
- 列映射观察：256 桶落入 `ow=233` 列 → 233 列中 23 列是**两桶共列**（`256-233=23`，后者在后者之上再次 `a=190` 混色），210 列一对一（观察 O2）。

**4.2 通道分离稀疏帧 H2（逐桶解码自画布）**

构造：`R/G/B` 各自独立携带 44 个桶（互不重叠共 132 个唯一列，`T=301`，桶计数 `301·i`，`i=1..44`，`i=44` 再吸收余数 `432`）；`peak=13676 = 301×44+432`；每通道桶和 `= N = 298,422`（输入重数核对 `HIST.sparse_input_histograms_equal_designed` PASS）。
- 列分配：`bx>=96` 的可见区（标签永不重叠）取 30 桶/通道；`bx<96` 的隐藏区取小计数 14 桶/通道，实测 `bx<96` 最大柱高 `bh=14 ≤ 36`（顶行 `yr≥34`，远在标签 `yr<12` 下方）。
- `peak` 柱 `bh=48` 顶到面板 `yr=0`；每通道柱高取值 44 个互异值 `1..48`。
- **画布解码**：对 233 列自底向上以"像素 ≠ 输入×55//100"计连续柱高（跳过标签区），结果：
  - 132 个被用列全部命中；**逐桶 `decoded_bh == floor(count×48/13676)`，mismatch=0**；101 个未用列柱高全 0；
  - `sum(decoded bh)=3084 == sum(expected bh)=3084`。
  - 抽样 `(bin,count,bx,exp_bh,decoded_bh)`：`(2,301,1,1,1) (8,2107,7,7,7) (16,3913,14,13,13) (110,5719,100,20,20) (118,7525,107,26,26) (126,9331,114,32,32) (132,11137,120,39,39) (140,12943,127,45,45)`。
- **通道归属**：每个被用列底行像素精确等于 `blend(dim, ch_color, 190)`，`colour_mismatches=0`（红 `(255,70,70)`/绿 `(70,230,110)`/蓝 `(80,140,255)`，按 `ch=0,1,2` 顺序）；132 列无一串色 → 三通道各自桶数据独立、逐桶落列正确。
- `H2` 与独立期望整幅 `diff_px=0`。

**4.3 判定**：`H1`、`H2` 及其全部子断言 PASS。限制：柱高只有 `oh-2=48` 级、"相对峰值归一化"，单靠画布无法唯一反解任意计数值；本测用"44 个互异高度映射 + 132 桶逐桶公式等式 + 通道颜色归属 + 整幅独立重算"覆盖，未夸称可反解任意输入。

---

## 5. 极端帧结果

**范围**：5 种满帧像素极值（全黑/全白/零帧 `alpha=0`/单像素亮/全 0xFF）× 5 模式；11 种退化或非对齐几何 × 5 模式；1 个垃圾 config `0xFFFFFFFF`。**81/81 PASS**。

- 尺寸与越界：所有 `rc=0` 用例 `len(canvas)==w*h*4`、面板外改动 `0 px`、alpha 通道改动 `0 px`、scratch 字数符合 `3*cells*256+cells`；所有 `rc≠0` 用例画布字节与输入完全相同且 `words=None`。
- 退化几何：`(0,281)`、`(1062,0)`、`(1062,1)`、`(1062,7)` → `rc=1`；`(1,281)`（`ow=0`）、`(1062,44)`（`oh=7`）→ `rc=2`；最小可用面板 `(5,281)`→`ow=1, oh=50`、`(1062,45)`→`ow=233, oh=8` 均 `rc=0` 且五模式正常；非 4 对齐宽 `1061`（`ox=722,ow=233`）、奇高 `279`（`oy=181,oh=50`）及 `1061×279` 五模式全部 `rc=0`、`outside=0`、`alpha_diff=0`。
- 全白 luma：`px(843,182)=(56,242,88)` = `blend(边框(150,130,70), #2EFF5A, a=230)`（`l=255` 落在顶边框行并覆盖之；envelope edge 提亮 230）；`energy=56×298422=16,711,632`，`bin255_col0=78680`。
- 全黑 luma：`px(843,231)=(56,242,88)` 同式（`l=0` 落底边框行），`bin0_col0=78680`。
- 单像素亮/零帧：`rc=0`、尺寸不变；零帧画布 alpha 全 0（`rgb_nonzero_px=646`，标签底框/字模仍按 `src*40/100` 与 `a=255` 写 RGB）。
- Vector 极值均另与 `expected_vector_canvas` 整幅比对 `diff_px=0`：全黑/全白/零帧/单像素 → 中心 bin `count=298422`（全部灰等值）、`nonzero=1`；synthetic 极值 `nonzero=7105, max_cnt=257`。
- 0xFFFF 夹取（helper 级，三矩阵均试）：`wave_luma(0xFFFF,…)=255`；`wave_luma_q8=65280=255×256`；`chroma_uv_rust(0xFFFF,…)=(255,255)`（饱和到 255，不回落中心）；`ire_row(…,1000,255)=182`（夹到 255）、`ire_row(…,0,255)=231`；`add_u32` 饱和到 `4294967295`；`vector_alpha(0xFFFF)=230`；`wave_alpha_q8(0xFFFF,210,edge=False/True)=210/230`。注：RGBA 输入为 `u8`，真实帧只能到 255，0xFFFF 仅作为 helper 级过范围输入测试。
- 垃圾 config `0xFFFFFFFF`：解码 `mode=1(Luma 回退), matrix=0(Rec601), layout=15, scope_v2/envelope/broadcast_ire=1`、`log_profile=0`，与 `ColorMatrix::from_code`/`WaveMode::from_code` 的 `_` 回退一致；渲染 `rc=0, len=1193688, ow=881, sha=7c05ff842b7c`，无异常。`mode=6/7 → Luma` 亦一致。
- 部分统计原样（其余见 §1.2 表）：

- `Eblack/luma` rc=0 sha=`19c16ff98ddf`: mode=luma rc=0 sha=19c16ff98ddf inside=646 outside=0 alpha_diff=0 energy=16711632 sampled=298422 skipped=0 bin0_col0=78680 bin255_col0=0 sum_bins_nonzero=233
- `Eblack/vector` rc=0 sha=`38552c015290`: mode=vector rc=0 sha=38552c015290 inside=85 outside=0 alpha_diff=0 vhist_sum=298422 vhist_nonzero=1 max_cnt=298422 centre_cnt=298422 vector_miscl=0
- `Ewhite/luma` rc=0 sha=`40747c763937`: mode=luma rc=0 sha=40747c763937 inside=11650 outside=0 alpha_diff=0 energy=16711632 sampled=298422 skipped=0 bin0_col0=0 bin255_col0=78680 sum_bins_nonzero=233
- `Ewhite/vector` rc=0 sha=`bc46947ae0a5`: mode=vector rc=0 sha=bc46947ae0a5 inside=11650 outside=0 alpha_diff=0 vhist_sum=298422 vhist_nonzero=1 max_cnt=298422 centre_cnt=298422 vector_miscl=0
- `Ezero/luma` rc=0 sha=`6aa7e045b506`: mode=luma rc=0 sha=6aa7e045b506 inside=646 outside=0 alpha_diff=0 energy=16711632 sampled=298422 skipped=0 bin0_col0=78680 bin255_col0=0 sum_bins_nonzero=233
- `Ezero/vector` rc=0 sha=`7a1356987746`: mode=vector rc=0 sha=7a1356987746 inside=85 outside=0 alpha_diff=0 vhist_sum=298422 vhist_nonzero=1 max_cnt=298422 centre_cnt=298422 vector_miscl=0
- `Esingle/luma` rc=0 sha=`6821f60fcd33`: mode=luma rc=0 sha=6821f60fcd33 inside=646 outside=0 alpha_diff=0 energy=16711632 sampled=298422 skipped=0 bin0_col0=78680 bin255_col0=0 sum_bins_nonzero=234
- `Esingle/vector` rc=0 sha=`898434574bc7`: mode=vector rc=0 sha=898434574bc7 inside=85 outside=0 alpha_diff=0 vhist_sum=298422 vhist_nonzero=1 max_cnt=298422 centre_cnt=298422 vector_miscl=0
- `EallFF/luma` rc=0 sha=`40747c763937`: mode=luma rc=0 sha=40747c763937 inside=11650 outside=0 alpha_diff=0 energy=16711632 sampled=298422 skipped=0 bin0_col0=0 bin255_col0=78680 sum_bins_nonzero=233
- `EallFF/vector` rc=0 sha=`bc46947ae0a5`: mode=vector rc=0 sha=bc46947ae0a5 inside=11650 outside=0 alpha_diff=0 vhist_sum=298422 vhist_nonzero=1 max_cnt=298422 centre_cnt=298422 vector_miscl=0
- `Ew0/luma` rc=1 sha=`e3b0c44298fc`: mode=luma rc=1 sha=e3b0c44298fc note=error return, buffer untouched
- `Ew0/vector` rc=1 sha=`e3b0c44298fc`: mode=vector rc=1 sha=e3b0c44298fc note=error return, buffer untouched
- `Eh0/luma` rc=1 sha=`e3b0c44298fc`: mode=luma rc=1 sha=e3b0c44298fc note=error return, buffer untouched
- `Eh0/vector` rc=1 sha=`e3b0c44298fc`: mode=vector rc=1 sha=e3b0c44298fc note=error return, buffer untouched
- `Ew1/luma` rc=2 sha=`368ff42ae6b3`: mode=luma rc=2 sha=368ff42ae6b3 note=error return, buffer untouched
- `Ew1/vector` rc=2 sha=`368ff42ae6b3`: mode=vector rc=2 sha=368ff42ae6b3 note=error return, buffer untouched
- `Eh1/luma` rc=1 sha=`3720f1e9b109`: mode=luma rc=1 sha=3720f1e9b109 note=error return, buffer untouched
- `Eh1/vector` rc=1 sha=`3720f1e9b109`: mode=vector rc=1 sha=3720f1e9b109 note=error return, buffer untouched
- `Eh7/luma` rc=1 sha=`3742be35d78e`: mode=luma rc=1 sha=3742be35d78e note=error return, buffer untouched
- `Eh7/vector` rc=1 sha=`3742be35d78e`: mode=vector rc=1 sha=3742be35d78e note=error return, buffer untouched
- `Eh44/luma` rc=2 sha=`87e48ca84f56`: mode=luma rc=2 sha=87e48ca84f56 note=error return, buffer untouched
- `Eh44/vector` rc=2 sha=`87e48ca84f56`: mode=vector rc=2 sha=87e48ca84f56 note=error return, buffer untouched
- `Ew5/luma` rc=0 sha=`e4c2c2d084a3`: mode=luma rc=0 sha=e4c2c2d084a3 inside=50 outside=0 alpha_diff=0 energy=71655 sampled=1405 skipped=0 bin0_col0=102 bin255_col0=0 sum_bins_nonzero=239
- `Ew5/vector` rc=0 sha=`839a3a12dda8`: mode=vector rc=0 sha=839a3a12dda8 inside=50 outside=0 alpha_diff=0 vhist_sum=1405 vhist_nonzero=46 max_cnt=79 centre_cnt=79 vector_miscl=0
- `Eh45/luma` rc=0 sha=`8dd1d6dc6430`: mode=luma rc=0 sha=8dd1d6dc6430 inside=1864 outside=0 alpha_diff=0 energy=2676240 sampled=47790 skipped=0 bin0_col0=56 bin255_col0=0 sum_bins_nonzero=44293
- `Eh45/vector` rc=0 sha=`9e316cae2179`: mode=vector rc=0 sha=9e316cae2179 inside=1864 outside=0 alpha_diff=0 vhist_sum=47790 vhist_nonzero=1195 max_cnt=211 centre_cnt=190 vector_miscl=0
- `Ew1061/luma` rc=0 sha=`52029199259f`: mode=luma rc=0 sha=52029199259f inside=11650 outside=0 alpha_diff=0 energy=16695896 sampled=298141 skipped=0 bin0_col0=112 bin255_col0=0 sum_bins_nonzero=54844
- `Ew1061/vector` rc=0 sha=`5e39a1bd3843`: mode=vector rc=0 sha=5e39a1bd3843 inside=11650 outside=0 alpha_diff=0 vhist_sum=298141 vhist_nonzero=7105 max_cnt=257 centre_cnt=191 vector_miscl=0
- `Eh279/luma` rc=0 sha=`1e68475759ee`: mode=luma rc=0 sha=1e68475759ee inside=11650 outside=0 alpha_diff=0 energy=16592688 sampled=296298 skipped=0 bin0_col0=112 bin255_col0=0 sum_bins_nonzero=54846
- `Eh279/vector` rc=0 sha=`f19fff4ff3fc`: mode=vector rc=0 sha=f19fff4ff3fc inside=11650 outside=0 alpha_diff=0 vhist_sum=296298 vhist_nonzero=7105 max_cnt=257 centre_cnt=183 vector_miscl=0
- `Ew1061h279/luma` rc=0 sha=`39fa02daf7a6`: mode=luma rc=0 sha=39fa02daf7a6 inside=11650 outside=0 alpha_diff=0 energy=16577064 sampled=296019 skipped=0 bin0_col0=112 bin255_col0=0 sum_bins_nonzero=54844
- `Ew1061h279/vector` rc=0 sha=`f786b54129ca`: mode=vector rc=0 sha=f786b54129ca inside=11650 outside=0 alpha_diff=0 vhist_sum=296019 vhist_nonzero=7105 max_cnt=257 centre_cnt=183 vector_miscl=0

---

## 6. 发现的缺陷（若有，给复现与该改哪里）

### F1（核语义，severity 中；继承自 legacy，非 v4 新引入）Parade 的红色段显示 luma，`rhist` 实际存的是 G，R 通道从未被采样

- **证据**：`PARADE.synthetic.rhist_equals_input_R_per_bin` FAIL、`PARADEWHITE.synthetic.rhist_equals_input_R_per_bin` FAIL：`rhist == G 直方图` 逐桶全等（和 16,570,008），`rhist == R 直方图` 为 False；`hist(luma) == luma` 逐桶全等；`edges` 是 luma 的 min/max。渲染段 `seg_idx=0` 取 `hists[0]=hist`（luma）着红色 `(255,70,70)`（`src/lib.rs:806-817`）；`P3`（非 v2）同样只在 `rhist[cell+g]` 写 G。
- **根因行**：`src/lib.rs:407` `accum_interp_q8(rhist, cell, g << 8, weight);`、`:413` `add_u32(rhist, cell + g as usize, weight);`（`r` 变量读了但未进入任何直方图数组）。legacy 同：`display.rs:821/828`（`rhist ← g`）、`display.rs:1584-1586`（`seg_idx 0 → &hist`）。
- **复现**：`python -B mode_coverage.py --selftest | grep rhist_equals_input_R`。任何 mode 2/3 帧都触发；输入三通道不等时必现。
- **影响**：Parade RGB 的"红/绿/蓝"实际是"亮度/G/B"，R 分量信息缺失；White 模式因共用采样同样三份为 luma/G/B（仅颜色变白）。对既有测试无影响（`lib.rs:1107` 把 `r_hist` 与 `display_ref` 对比，而参考自身也写 `g`，故"自洽通过"掩盖了语义偏差）。
- **该改哪里（三选一，需 lead 拍板）**：① 若产品要 R/G/B Parade：`:407/:413` 改为写 `r << 8` / `r`，并把 `:806-817` 的 `seg_idx 0` 改为读 `rhist`（`hists` 元组同步改名 `rhist` 名副其实；luma 仅保留给单通道 Luma/Envelope 用途）；② 若产品要"亮度+G+B"类 Parade：不改行为，但把 `rhist` 改名 `ghist`，并在 `WAVE_CORE_V4_SPEC.md`/头注释声明红段=luma，避免下游按名取 R；③ 若保持 legacy 兼容：至少在文档中标注该偏差，测试预期改为显式 `rhist==G`。本轮不擅自改核（禁止编译/改仓库）。

### F2（`host_parity.py` 保真缺陷，severity 中）`chroma_uv` 用 Python 地板除，与 Rust `i32` 向零截断不一致

- **位置**：`host_parity.py:253-260`，具体 `:258` `u = max(0, min(255, 128 + (b - y) * cb_num // cb_den))`、`:259` 同行 `v`；对照 `src/lib.rs:483-484`（`(b as i32 - y) * cb_num / cb_den`，Rust `/` 截断向零）及 `display.rs:923-924`。差只在被除数为负时（`b<y` 或 `r<y`）发生 1 个码值。
- **量化**（`VEC-HARNESS.*` 4 条 FAIL）：调色板 6/10 色不一致，如 red `host=(99,255) vs rust=(100,255)`、yellow `(0,140) vs (1,140)`、green `(29,12) vs (30,13)`、cyan `(157,0) vs (157,1)`；synthetic 输入 **212,986 / 298,422** 像素色度坐标不同（首例 `(1,0,(37,13,7)) host=(122,140) rust=(123,140)`）；因此 Vector 画布：palette `diff_px=6/298422`、synthetic `diff_px=4813/298422`；sha：`V2h` `6b3d5df97402`（原样）≠ `V2` `b3ec6eb55b38`（Rust 语义）；`V1h` `6f21499e186e` ≠ `V1` `ea03a1c08567`。
- **复现**：`python -B mode_coverage.py --selftest | grep VEC-HARNESS`；或对 `(255,0,0)`：`hp.chroma_uv(1,255,0,0)` 得 `(99,255)`，Rust 应 `(100,255)`。
- **影响**：凡用 `host_parity.py` 作 Vector 的参考画布/`--compare`，会与真机（Rust 截断口径）系统性偏差，**不可作为设备对拍基准**；现有 28 条 selftest 未覆盖 Vector，故此前未暴露。
- **该改哪里**：`host_parity.py` 的 `chroma_uv` 两行改为向零截断整数除法（如 `def _tdiv(a,d): q=abs(a)//abs(d); return -q if a<0 else q`，或 `int(...)` 经整数实现），并补一条 `(255,0,0)→(100,255)` 的回归用例；符号规则可复用于 601/2020。**本轮按要求未改 `host_parity.py`**，`mode_coverage.py` 用 `chroma_uv_rust` 计算基准并显式量化偏差。

### F3（`host_parity.py` 保真缺陷，severity 高——若做 scratch 对拍）Vector 的 `vhist` 写入落在切片副本上，打包返回的 scratch 恒为 0

- **位置**：`host_parity.py:390` `vhist = hist[:ow * oh]` 随后 `:392 vhist[i]=0`、`:402 add_u32(vhist, …)`——Python 列表切片是副本，写入永不进入 `scratch.hist`；`:404-408` 的绘制读的是局部副本，故**画布正确但打包字错误**。对照 `src/lib.rs:681` `let vhist = prefix_mut(scratch.hist, ow * oh);` 写入就是 scratch 本体（打包字 `words[0:ow*oh]` 应为真实 vhist）。
- **复现**：1 命中稀疏帧：`VEC-HARNESS.vector_scratch_readout_nonzero` FAIL——`words[0:ow*oh] max=0, cyan_bin(word 11559)=0, sum=0`；Rust 语义应 `cyan_bin=1, sum=298422`（独立期望 `expected_vector_canvas` 的 vhist 即此值）。
- **影响**：任何以 `host_parity.py` 输出的 packed words 做 Vector scratch parity 的比对都会 100% 失败（即便设备端核完全正确）；也会误判"Vector 没写 scratch"。画布比对不受影响（除 F2）。
- **该改哪里**：`host_parity.py:390` 不要切片，直接以 `hist` 索引（`hist[vy*ow+vx]…`）清零/累加；或在渲染结束前 `hist[:ow*oh] = vhist` 回写。**本轮未改该文件**。

### 观察项（非 FAIL，设计事实，供下游知情）

- **O1 Parade 尾部岛**：`ow=233` 不被 3 整除 → 末 2 列（`xr=231,232`）显示蓝段 `src_x=0,1`（=`xr=154,155` 的重复；`232` 又是右边框列），同时源像素 `px*∈{231,232}`（9 列×281=2529 样本、0.85%）被 `px3>=seg` 丢弃（`src/lib.rs:396-399`）。不崩不越界，但红/绿段少等效宽度、蓝段多 2 列重复。若要完全均匀可令 `seg=ow/3` 后把余列归并或 `ow` 取 3 的倍数。
- **O2 Histogram 列映射**：256 桶压进 `ow=233` 列 → 23 对桶共列（按桶号升序先后叠加，后面的桶在同列重复 `a=190` 混合，视觉上该列更亮/偏色且无法区分两桶）；标签矩形覆盖 `bx<96, yr<12`，`bh>36` 的矮列顶部会被标签遮住（86 个唯一桶位于 `bx<96`）。均不越界（`bh≤oh-2=48`，`top∈[oy,oy+oh-2]`）。
- **O3 其它**：`v3 non-v2 Vector` 的 `a=(min(cnt,20)*12)` 最大 240，而 v2 上限 230；Vector 颜色随 `layout%2` 取 `(255,190,70)`/`(80,230,180)`（layout4 为后者）。Histogram/Vector 分支不写 `edges`，Histogram 完全不用 scratch（ABI 文档仅保证长度足够）。

---

## 7. 证据边界（host 复刻 ≠ 设备字节）

1. **等级/作用域**：本文全部数值来自纯 Python 复刻（`host_parity.py` 只读导入 + `mode_coverage.py` 独立重算），属 **L3 `VERIFIED` / host 复刻**；脚本头部与输出首行均打印 `NOT compiled, NOT run on device, NO emulator`。**L1 `VERIFIED-DEVICE`=0，L2 `VERIFIED-RUN`=0**；AArch64 `wave_core_v4` 的真实分支行为、寄存器/栈、scratch 真实字节、显存可见性均为 **L7 `未测`**。
2. **未做**：本机无 `cargo`/`rustc`（`which` 为空），未编译、未 `cargo test`；未启动模拟器（宿主内存不足）；未生成/比对任何设备 RGBA dump。因此 §1 的 sha 是**host 复刻画布摘要**，只能用作未来 dump 对拍时的"期望侧候选"——且 Vector 必须用 `V1/V2`（Rust 截断口径 `b3ec6eb55b38`…），**不可用 `V1h/V2h`**（F2）。
3. **语言级差异**：Python 整数无限精度；Rust `u32` 饱和/截断语义仅通过镜像函数（`add_u32`、`wave_alpha_q8` 的 `saturating_mul`、`wave_luma_q8` 夹取）在数值上核对，真实机器码的溢出/移位行为未执行验证；`0xFFFF` 过范围测试仅对 helper 生效（Rust ABI 的 RGBA 是 `&[u8]`，输入字节天然 ≤255）。
4. **越界不可证**：host 的"不越界"体现为 `panel_bytes_diff outside==0`、`alpha_diff==0`、长度不变、`rc` 正确；Python 自身有边界检查，**不能证明编译后核无 OOB/无 panic**（`src/lib.rs:25-83` 的显式 range-check 仅作代码审阅依据）。
5. **几何/设备适配**：host 为紧致打包 `w*4` 行距；设备 `VG_stride=4248 B` 对应 `w=1062`，宽度 `1061`（行距 4244）不可能以现 VG 几何上板，其用例只验证核内坐标/索引算术，不代表设备可用。
6. **未覆盖的组合（如实列出）**：Vector 仅渲染验证 Rec709 + layout4（601/2020 只做 `chroma_uv` 符号/象限单测；layout1/3 的奇数布局颜色 `(255,190,70)` 仅代码阅读，未渲染）；Parade/Histogram 仅验证 layout4@1062×281 及极端几何下的 layout4；`broadcast_ire` 位在 v4 为 no-op 仅由既有 selftest 覆盖；Histogram 的逐桶反解受 48 级柱高/峰值归一化限制（见 §4.3）。
7. **工具纪律**：`mode_coverage.py` 仅 `open(...,'rb')` 读其自身目录脚本/源码语义，不联网、不写盘（输出由 shell 重定向落 `mode_coverage_out.txt`，位于 E 盘 `tools/`）；`host_parity.py` 未做任何改动，28/28 基线同轮复跑仍过。
