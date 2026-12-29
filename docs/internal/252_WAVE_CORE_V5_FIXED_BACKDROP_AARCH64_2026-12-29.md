# 252 — wave_core v5 固定底图幂等 AArch64 核心与桥绑定（2026-12-29）

> 证据等级：**源码 + 静态字节/反汇编 + host overlay 逐字节对照**。
> 适用范围：**离线 host / 静态构建产物**；**模拟器未运行（NOT_RUN）**、**真机未测（NOT_RUN）**、**未生成/未测试卡镜像**。
> 本文件不是可刷机包，也不是真机可用或安全可刷的结论。原件只读。

## 0. 本轮目标与结论

承接 `docs/250`（G3 画布 47 px 差异归因）与 `docs/251`（固定底图快照 C 在 host overlay 上 pass1..30 严格幂等），把 C 方案落地为纯整数 `no_std` 的 `wave_core v5` AArch64 核心，并给出最小桥绑定改动清单。

- **已证（host + 静态）**：v5 Rust 核心默认在 `0x6100000` 持久画布上连续跑 30 遍，逐字节等于 docs/251 C pass1 golden（SHA `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`），严格幂等；编译产物 7086 B（≤ 7114 B 槽位，余 28 B），1682 条指令全解码、0 FP/SIMD、0 reloc、0 undef；桥变体与 v4 桥仅 1 字节不同。
- **未证**：AArch64 目标二进制在模拟器中的实际运行、真实相机显示/format/control 字/MMIO 读安全性、启动与回滚；均 `NOT_RUN`。

## 1. 设计（源码 VERIFIED + host overlay VERIFIED）

源码目录：`E:/AIWorkspace/cache/tmp/wave_core_v5/`（独立新目录，未覆盖 v4）。

1. **快照状态放在调用方 scratch 尾部，无全局/静态可变状态**：
   - `SNAPSHOT_MAGIC = 0x57415635`（"WAV5"）、`SNAPSHOT_HEADER_WORDS = 4`，头为 `[magic, w, h, config]`；面板矩形 `(ox,oy,ow,oh)` 由 `waveform_panel_rect(cfg.layout, w, h)` 确定性推出，不另存。
   - 布局 `need = ow*256*3 + ow` u32 直方图/边沿区之后：`4` u32 头 + `ow*oh` u32（`ow*oh*4` B）面板快照。layout4 / 1062×281 / `cfg=0x400069`：`ow=233, oh=50`，`need=179,177`、快照 46,600 B、合计 190,831 u32 = 763,340 B；桥给 `0xc7626 = 816,678` u32，余量 **2,503,388 B**。
   - 首调（头不匹配）：按 `src*55/100` 压暗面板、再按 `src*40/100` 压暗标签区，保存进快照；渲染时标签只画字不二次压暗（`ink_only=true`）。后续同画布/同 cfg 调用：先恢复快照面板，再采样/绘制/画边/画字，逐帧一致。
   - 头匹配由 `wave_render_rgba` 判定；scratch 不足 `need + 4 + ow*oh` 时回退 v4 无状态路径（保持旧 ABI 语义与 rc=1/2/3）。
2. **精确整数压暗（源码 VERIFIED）**：`dim_rect(..., mul_q16)` 用 `BACKDROP_KEEP_Q16=36045`、`LABEL_KEEP_Q16=26215`，对 v∈0..=255 有 `(v*36045)>>16 == v*55/100`、`(v*26215)>>16 == v*40/100`，避免 `/100` 常量除法在 LLVM 内联后放大代码体积。`draw_label` 与快照初始化复用 `dim_rect`；`panel_snapshot` 用 `core::ptr::copy_nonoverlapping`；`src/payload_entry.rs` 补裸机 `memcpy`/`memset`（LLVM 把拷贝循环降级为 `memcpy`）。
3. **关键顺序（已修复的回归）**：快照恢复必须在 `sample_wave_grid` **之前**。初版在采样之后才恢复，导致 layout4 面板列 158..209（canvas x 881..932）的采样窗落在面板自身，Rust pass1 与 golden 差 2361 px；修复后 30 遍全等 golden。

## 2. 产物、哈希与静态门禁（VERIFIED）

| 产物 | 大小 | SHA-256 | 说明 |
|---|---|---|---|
| `E:/AIWorkspace/cache/tmp/wave_core_v5/wave_core.bin` | 7086 B | `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402` | ≤7114，余 28 B，补零至 7114 |
| `E:/AIWorkspace/cache/tmp/wave_core_v5/wave_core.elf` | 49696 B | — | `EM_AARCH64`=183，`e_entry=0x5E1A000` |
| `E:/AIWorkspace/cache/tmp/wave_core_v5/bridge_v5/bridge_v5_combo_core.bin` | 468 B | `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f` | 相对 v4 桥仅 1 字节改动 |
| `E:/AIWorkspace/cache/tmp/wave_core_v5/tools/golden_v5_c_pass1.rgba` | 1,193,688 B | `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694` | docs/251 C pass1 golden |

`E:/AIWorkspace/cache/tmp/wave_core_v5/tools/verify_v5_static.py` **V5.1..V5.9 全 PASS**：
- V5.1 ELF64/EM_AARCH64/e_entry=`0x5e1a000`；V5.2 0 reloc / 0 undef。
- V5.3 7086 B ≤ 7114、core SHA 一致；V5.4 1682 条指令全解码、0 FP/SIMD（G1.1..G1.9 亦全 PASS）。
- V5.5 `wave_render_rgba` 符号 `O=0x17a8`（6056）、size 620 ⇒ v5 卡布局入口 **`0x60017a8`**（v4 桥布局为 `0xF4B7A8`）。
- V5.6 快照预算与 scratch 余量；V5.7 core 槽 `0x6000000..0x6001BCA` 距 scratch `0x6300000` 3,138,614 B，`replaces=null`。
- V5.8 桥 468 B、SHA、与 `E:/AIWorkspace/cache/tmp/wave_bridge/combo/bridge_v5_combo.bin`（SHA `a5cd33f09a8cb4fc78f7ccfdfbfb561fef4f8ebddd11231195c37e3e61c70aab`）**仅 1 字节不同**：偏移 `0x15D` `0xE1→0xF5`。
- V5.9 桥 ABI 绑定：`mov x16,#0x17a8` @`0x15c` + `movk x16,#0x600,lsl#16` @`0x160` ⇒ `0x60017a8`，`blr x16` @`0x164`；`x0=0x6100000`（画布）、`x3=0x6300000`（scratch）、`x4=0xc7626`（u32 words）、`x5=0x400069`（config）。

Host 侧：`cargo test --offline -j 2` **11/11 PASS**，含 `v5_fixed_backdrop_idempotent_g3_seed`（30 遍持久画布逐字节等于 golden，并核对快照头 magic/w/h/config）。`build_v5.sh` 使用 `FLAGS="-C relocation-model=pic -C panic=abort -C llvm-args=-vectorize-loops=false -C llvm-args=-vectorize-slp=false -O"`，`ld.lld.exe -T link.ld --gc-sections`，`rust-objcopy.exe -O binary`。

## 3. 最小改动清单（仅文档，未打包、未运行）

1. core 槽 `0x6000000` 放 7086 B v5 `wave_core.bin`（余 28 B 补零至 7114）；入口 `0x60017a8`。
2. 桥体 468 B 使用 `bridge_v5_combo_core.bin`，相对 v4 桥仅 `0x15D` 一处 `0xE1→0xF5`；`x3/x4/x5/x0` 与 frame 桥/画布地址不变。
3. scratch `0x6300000` 保持 816,678 u32 容量；快照自动写入 `0x6300000 + 179177*4 = 0x6300000 + 716708 = 0x63AEFA4` 起 16 B 头 + 46,600 B 面板快照，不外增内存区；无额外 cache 维护要求（仍沿用既有桥的 icache/dcache 清理流程，实际覆盖范围需模拟器阶段复核）。**订正**：本文件早前写作 `0x630AF024` 系十六进制加法笔误（多 640 B），以 `0x63AEFA4` 为准。
4. **两处桥入口必须同步改**：combo 桥 `0x9000000` 与 frame 桥 `0x9001000` 均含 `mov x16,#0x1708`（v4 `wave_render_rgba` 入口）。v5 核心入口移到 `0x17A8`，两个桥的 `mov x16` 立即数低半字都必须由 `0xE1` 改为 `0xF5`（分别在 `0x900015D` 与 `0x9001101`）；只改 combo 桥会令 frame 桥跳入 v5 核心内部 `0x6001708` 的非入口代码，破坏画布/快照。
5. 门禁（未满足前不打包/不模拟/不上机）：新卡镜像先过静态绑定与 `host_parity` 逐字节对照；模拟器 G3 通过后再按 `docs/115` 独立真机门禁评估；`7.30` 与 `7.31` 地址不可平移，外部机型地址不可搬用。

## 4. 证据边界与后续

- 本轮**无新模拟器运行、无真机证据、无卡镜像**；模拟器与真机栏均为 `NOT_RUN`。
- 真机显示可见性、format/control 字、MMIO 读安全性、启动与回滚路径全部 `未测`；不得把离线产物写成真机可用或安全可刷。
- 唯一建议下一步：在门禁满足时，以本轮静态绑定的 v5 core + 桥变体跑一次新模拟器 G3 验证（结果标 `EMULATOR ONLY`），并与 pass1..30 幂等逐字节对照；AF/追焦主线仍以 `docs/249` 状态链接续。
