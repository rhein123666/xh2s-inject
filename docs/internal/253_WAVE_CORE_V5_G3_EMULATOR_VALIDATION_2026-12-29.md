# 253 — wave_core v5 双桥同步与 G3 模拟器验证（2026-12-29）

> 证据等级：**静态字节/反汇编 + 源码 + 模拟器运行**；分级见下表逐项标注。
> 适用范围：**`EMULATOR ONLY; real X-H2S NOT TESTED`**。本文件不是可刷机包，不构成真机可用或安全可刷的结论；未触碰真机、真实 SD 卡、固件/DAT 原件、卡镜像或刷写路径。
> 日期：2026-12-29（Asia/Shanghai）。承接 `docs/252`，订正 `docs/252` §3 快照头地址并补齐双桥同步要求。

## 0. 本轮结论（诚实口径）

1. **双桥同步修复（本轮新增，静态字节/反汇编 VERIFIED）**：旧 `E:/AIWorkspace/cache/tmp/wave_bridge/combo/patch_v51_combo_g3.toml` 的 frame 桥 `0x9001000`（452 B）仍保留 v4 入口 `mov x16,#0x1708`，而 v5 入口为 `0x17A8`。`tools/build_v5_patch.py` 把 frame 桥偏移 `0x101`（卡布局 `0x9001101`）`0xE1→0xF5`（`10e182d2`→`10f582d2`），与 combo 桥 `0x9000000` 偏移 `0x15D` 一致；frame 桥 SHA `020f3121…`→`4944ecb2…`，新补丁 `E:/AIWorkspace/cache/tmp/wave_core_v5/patch_v51_combo_v5core_g3.toml` SHA `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`（4,807,786 B）。
2. **模拟器 G3 运行（模拟器运行 VERIFIED）**：`run_g3_v5core_b`（`T0=1798534641`、`EXIT=0`、`T1=1798534869`、`elapsed_s=228`、`stop_reason=guest-time-limit`）中 **G3.2/G3.3/G3.4/G3.5 全 PASS，G3.1 画布 FAIL**。因此 **G3 整体为 FAIL，不得标记 G3 PASS**。
3. **G3.1 精确诊断与本轮边界**：面板外 0 px 异于 seed；面板区与快照 payload 逐字节相同（即压暗底图，无琥珀边框、无绿色波形墨迹、无 F-Log2C 标签）；rc word（`0x6800000+4`）为 0。根因由子代理 `g31-diag` 另行诊断，**本文件不断言根因、不Apply修复、不重跑 G3**。

## 1. 双桥同步修复（VERIFIED / 静态字节与反汇编）

| 项 | 旧（v4/patch_v51_combo_g3.toml） | 新（v5/patch_v51_combo_v5core_g3.toml） |
|---|---|---|
| 补丁路径 | `E:/AIWorkspace/cache/tmp/wave_bridge/combo/patch_v51_combo_g3.toml` | `E:/AIWorkspace/cache/tmp/wave_core_v5/patch_v51_combo_v5core_g3.toml` |
| 补丁大小 / SHA-256 | — / `236422296982f3afd2b966e2c7d323c44e0fba6d06495728df9169f34e1caf91` | 4,807,786 B / `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732` |
| combo 桥 `0x9000000`（468 B） | 偏移 `0x15D` `0xE1`（`10e182d2`，`mov x16,#0x1708`） | 偏移 `0x15D` `0xF5`（`10f582d2`，`mov x16,#0x17a8`） |
| frame 桥 `0x9001000`（452 B） | 偏移 `0x101` `0xE1`（`10e182d2`，v4 入口） | 偏移 `0x101` `0xF5`（`10f582d2`，v5 入口）；SHA `020f3121…`→`4944ecb2…` |
| v5 core `0x6000000` | 7114 B v4 core | 7086 B v5 `wave_core.bin`，SHA `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402` |

两处桥静态核对一致：`cfg=0x400069`、`canvas=0x6100000`、`scratch=0x6300000`、`len=0xc7626`、目标 `x16=0x60017a8`；卡内两处 4 B hook 位于 `0x179f0e8` 与 `0x179ef78`。**若只改 combo 桥，frame 桥会跳入 v5 核心内部 `0x6001708` 的非入口代码**，因此两处必须同步。

## 2. 快照头地址订正（VERIFIED / 源码与算术）

`need=179177` u32 = 716,708 B = `0xAEF24`，故快照头地址为 `0x6300000 + 0xAEF24 = 0x63AEEFA4`（**不是** `docs/252` 旧版所写 `0x630AF024`，相差 640 B 的十六进制加法笔误）。头 16 B + 面板快照 46,600 B = 46,616 B（`0xB618`）。

- 已订正 `research-history/docs/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md` §3 第 3 项，并将「两处桥入口必须同步改」加为第 4 项、原第 4 项顺延为第 5 项；订正后的 docs/252 同步至 GitHub `docs/internal/`。
- 分析器 `tools/analyze_v5_g3.py` 的期望快照地址亦为 `0x63aefa4`，与本订正一致。

## 3. 静态门禁扩展（VERIFIED / 静态字节）

`E:/AIWorkspace/cache/tmp/wave_core_v5/tools/verify_v5_static.py` 新增 **V5.10**：以 v4 补丁 `patched_hex` 为对照，校验 combo 桥 `0x9000000` 偏移 `0x15D` 与 frame 桥 `0x9001000` 偏移 `0x101` 均从 `10e182d2` 改为 `10f582d2`（diff 均 `[(off,0xE1,0xF5)]`），防止双桥漂移。**V5.1..V5.10 全 PASS**。

## 4. G3 模拟器运行与逐项验证（模拟器运行 VERIFIED）

运行目录：`E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_b/`；`T0=1798534641`、`EXIT=0`、`T1=1798534869`、`elapsed_s=228`、`stop_reason=guest-time-limit`（`precondition.txt`：patch SHA `69052f04…e732`、core SHA `1681869f…c402`、bridge SHA `f0dcd7fe…050f`，PRECONDITION OK）。

`E:/AIWorkspace/cache/tmp/wave_core_v5/tools/analyze_v5_g3.py` 修复行跨距 bug：期望快照须按 **50 行 × 233×4 B** 拼接（每行取 233 像素宽），而非从 1062 像素全跨距画布直接截取连续 46,600 B。

| 门 | 结果 | 等级 | 实测值与依据 |
|---|---|---|---|
| G3.1 画布 | **FAIL** | 模拟器运行 VERIFIED | `dump-6100000.bin` SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694` |
| G3.2 快照头 | PASS | 模拟器运行 VERIFIED | `dump-63aefa4.bin` 头 `['0x57415635','0x426','0x119','0x400069']` @ `0x63aefa4` |
| G3.3 快照 payload | PASS | 模拟器运行 VERIFIED | SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`（46,600 B）== 压暗 pristine panel backdrop |
| G3.4 快照总长 | PASS | 模拟器运行 VERIFIED | 46,616 B（`0xB618`）= 16 B 头 + 46,600 B payload |
| G3.5 六侧 dump | PASS | 模拟器运行 VERIFIED | 全等于 v4 combo G3：`dump-1b000100.bin` `392d85dc…`、`dump-1b000120.bin` `66687aad…`、`dump-1b000180.bin` `6db65fd5…`、`dump-1b000240.bin` `73142309…`、`dump-6800000.bin` `374708ff…`、`dump-4fb6990.bin` `af5570f5…` |

## 5. G3.1 画布精确诊断（模拟器运行 VERIFIED；根因未定）

- 面板外像素 **0 px** 异于 seed；面板区与快照 payload **逐字节相同**（压暗底图）。
- 画布中 **无琥珀边框、无绿色波形墨迹、无 F-Log2C 标签**；rc word（`0x6800000+4`）为 0。
- 根因由子代理 `g31-diag` 独立诊断；本轮不推断根因、不修改核心或桥、不重跑 G3。

## 6. 作用域、门禁与下一步

| 门禁 | 当前结论 | 证据等级 / 作用域 |
|---|---|---|
| G1 静态 | PASS（V5.1..V5.10） | 静态字节/反汇编 / host |
| G2 打包 | 补丁静态自洽（4,807,786 B） | 静态 / host；不等于卡镜像启动 |
| G3 模拟器 | **FAIL（G3.1 未通过；G3.2–G3.5 PASS）** | `EMULATOR ONLY`；`boot --camera … --patch …` 等价字节注入，非从 SD 启动 patched ffboot |
| G4 真机 | 零进度 | `未测` / 真机 X-H2S |

**唯一下一步**：等待 `g31-diag` 给出 G3.1 根因后，按最小改动修复并由子代理重跑 G3 验证；真机显示/format/control 字/MMIO 读安全性/启动与回滚全部 `未测`。

**外部跟踪（CITED，2026-12-29 17:07 Asia/Shanghai，仅作数据，不作本地证据）**：官方 X-H2S 固件页 https://www.fujifilm-x.com/global/support/download/firmware/cameras/x-h2s/ 与日本新闻 https://www.fujifilm.com/jp/ja/news/list/14181 均列 7.31（2026-11-10）；https://github.com/openfugaku/openfugaku-tools/issues/1672 仍开放并对比 7.30/7.31；`iampaulc/fujifilm-x-h2s-firmware-tools`（https://github.com/iampaulc/fujifilm-x-h2s-firmware-tools、https://camfirmware.com/fujifilm/x-h2s/fujifilm-x-h2s-firmware-tools/）仍为 v7.49 只读解包 + 2 函数 Ghidra 反编译、明确不可安装；https://camerafirmwarehacks.com/fujifilm/x-h2s 标注“No installable hack yet”。无新真机/补丁证据，维持 7.30/7.31 地址不可平移口径。
