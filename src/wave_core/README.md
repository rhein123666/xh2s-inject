# src/wave_core · 波形核源码

这是那个 **6,862 B 实码（卡内 7,114 B 补零镜像）、0 FP/SIMD、0 重定位** 的 AArch64 `no_std` 波形核（v4，`src/lib.rs` 含 10 个 `#[test]`）。它是"画什么"的部分，与"什么时候画/画到哪"（桥 + hook）解耦。

## 文件

| 文件 | 作用 |
|---|---|
| `src/lib.rs` | 全部绘制逻辑（v4）：`src*55/100` 暗底、1 px 琥珀边框、波形点云（亮度 / Parade / 矢量，Q8 密度着色 + Y 插值 + envelope 边缘提亮）、RGB 直方图条（Histogram 模式）、`F-Log2C` 5×7 位图标签。**v4 已删除广播 IRE 刻度与网格**（`config` bit7 仍解码但为 no-op） |
| `src/payload_entry.rs` | 扁平二进制的入口 `_start`（`.text._start`，符号表 offset `+0x0000`）；ELF 里没有名为 `payload_entry` 的符号 |
| `Cargo.toml` / `Cargo.lock` | `no_std`、无 `alloc`、无外部依赖（crate `wave_core_v4` 0.4.0）；`payload` feature 才构建 `payload_entry` bin |
| `link.ld` | 链接脚本：基址 `0x5E1A000`，`_start` 置首（`KEEP(*(.text._start))`）→ `.text` → `ALIGN(16)` → `.rodata`，丢弃 `.eh_frame` / `.comment` / `.note` |
| `tools/disasm_check.py` | 反汇编自检：0 FP/SIMD、0 重定位、无未定义符号 |
| `tools/host_parity.py` | host 侧 1:1 参考模型 + 逐字节对拍器（纯 stdlib），见下文「对拍器」 |

## 构建

**推荐直接用 `bash build.sh`**（同目录，含全部 flag 与 PATH 处理）。手写命令等价于：

```bash
rustup target add aarch64-unknown-none
# host 单测（10 个 #[test]）
cargo test --offline -j 2
# AArch64 PIC object（v4 实编参数；0 FP/SIMD）
FLAGS="-C relocation-model=pic -C panic=abort -C llvm-args=-vectorize-loops=false -C llvm-args=-vectorize-slp=false -O"
rustc --crate-type=lib --target aarch64-unknown-none --emit=link $FLAGS src/lib.rs -o libwave_core_v4.rlib
rustc --crate-type=lib --target aarch64-unknown-none --emit=obj  $FLAGS src/lib.rs -o wave_core.o
rustc --crate-type=bin --target aarch64-unknown-none --emit=obj  $FLAGS --extern wave_core_v4=libwave_core_v4.rlib src/payload_entry.rs -o payload_entry.o
# 固定基址链接（0x5E1A000）→ 扁平二进制（入口 offset 0）
ld.lld -T link.ld --gc-sections wave_core.o payload_entry.o -o wave_core.elf
llvm-objcopy -O binary wave_core.elf wave_core.bin
```

**可复现性已实测（2026-12-25）**：`rustc 1.100.1 (20ddd0171 2026-11-25)`，同源同 flag 重建得
`wave_core.bin` **6,862 B**、sha256 `0c4f9226f96b8bb359506529cff3dc89e54d103c66e9c2187603b2e48746d3e9`
—— 与交付卡内**逐字节一致**。⇒ 后续改核有可比基线。

三个踩过的环境坑：
1. `PATH` 用 POSIX 形式（`/e/...`）；写 `E:/...` 时 Git Bash 解析不到，表现为 `command not found`
2. `ld.lld.exe` / `rust-objcopy.exe` 在 `rustlib/.../bin/gcc-ld` 子目录里，必须加进 `PATH`
3. **不要并行跑模拟器**：单实例模拟器可占数 GB 内存，与 `cargo` 同时跑会把宿主内存吃满，表现为"随机失败"

## 硬约束（改了就会破坏注入契约）

1. **体积 ≤ 7,114 B**。桥里的常量和内存预算是按这个长度排的；超出会压到相邻区域。
2. **0 FP/SIMD**。目标环境不保证 FP 上下文可用，混入一条 `fmov` 就可能把别人保存的浮点状态踩坏。
3. **0 重定位**。核被复制到一个固定物理地址裸跑，没有加载器替它修地址。
4. **无 `alloc`、无 panic 展开**。所有内存来自调用方给的一块缓冲。
5. **确定性**。同样输入必须产出同样字节 —— 这是能拿 `sha256` 做验收的前提。

## 二进制布局（供桥对接）

表内偏移取自 v4 实编产物 `wave_core.elf` 的 `.symtab`（ELF64 符号表，链接基址 `0x5E1A000`：`_start=0x5e1a000`、`wave_render_rgba=0x5e1b708`、`memset=0x5e1b950`）。本机没有 `nm`/`llvm-objdump` 时，可用 `tools/disasm_check.py` 的 `parse_elf()`（或任意 ELF64 符号表读取器）按 `value - 0x5E1A000` 复算：

| 偏移 | 内容 |
|---|---|
| `+0x0000` | `_start`（`src/payload_entry.rs` 的入口，60 B） |
| `+0x1708` | `wave_render_rgba` 的 C ABI 入口（584 B；桥通过 `blr x16` 调它。v3 的 `+0x183c` 作废） |
| `+0x1950` | `memset`（24 B） |
| `+0x1970` | `.rodata`（350 B：49 B `F-Log2C` 5×7 字模 + 查找表），至 `+0x1ACE` 结束 |

`+0x0000..+0x1708` 之间依次是 `draw_label`（`+0x003c`，644 B）、`blend_pixel`（`+0x02c0`，140 B）、`dim_backdrop`（`+0x034c`，228 B）、`render_wave_core`（`+0x0430`，3,704 B）、`sample_wave_grid`（`+0x12a8`，1,120 B）；`.text` 合计 6,504 B，扁平二进制 `wave_core.bin` 6,862 B（sha256 `0c4f9226…46d3e9`）。

函数签名与参数语义以 `src/lib.rs` 中 `extern "C"` 定义为准，本文不复述，避免两边不一致。

## 验收（缺一不可）

1. 链接出的 `wave_core.bin` **≤ 7,114 B**（v4 实编 6,862 B，sha256 `0c4f9226…46d3e9`；卡内 core 块是 7,114 B 补零镜像 = 6,862 + 252 个零）；
2. `tools/disasm_check.py` 全项 PASS（0 FP/SIMD、0 重定位、无外部符号）；
3. **host 侧参考模型逐像素对拍**：同一输入在 host 上用等价算法渲染，与模拟器 dump 的画布比 `sha256`，必须完全相等（`tools/host_parity.py`，见下一节）；
4. 桥侧 `dc cvac` + `dsb` 存在（否则硬件读到旧像素）。

第 3 条是本项目抓出"重入"问题的关键手段 —— 当时画布差 3.70%，肉眼看起来像"算法不准"，实际是同一块画布被反复渲染 15 次、帧底按 `0.55^n` 指数消失（`INFERRED`：N=15 为拟合结论，非 call-trace 直接观测）。**没有逐字节对拍，这个 bug 永远定不到因。**

## 对拍器（`tools/host_parity.py`）

`tools/host_parity.py` 是 `src/lib.rs`（`wave_render_rgba`）的 1:1 纯 Python 参考模型，同时是逐字节对拍器：只用标准库，无绝对路径，不联网，不写文件，不需要 Rust 工具链 / 模拟器 / 真机。

**怎么跑**（在仓库根目录）：

```bash
python src/wave_core/tools/host_parity.py --selftest
```

**期望输出**（退出码 0）：28 条断言全过，末尾为

```
reference_canvas_sha256=a1be0ba7d0fdb8ac93e5a6e4561dc3cf11ef2fee54a1a66abea8ed6b5aa0fca3
SELFTEST PASS: 28/28 assertions
```

即合成帧 `1062x281`、`config=0x400069`、面板 `(723,182,233,50)`、标签 `(723,182,96,12)` 下参考画布 1,193,688 B，sha256 前缀 `a1be0ba7`。

拿到一份 RGBA dump 后可逐字节对拍（默认即 `--frame 1062x281 --config 0x400069 --format 1`）：

```bash
python src/wave_core/tools/host_parity.py --compare <dump.rgba> --input <输入帧.rgba>
# 一致时：PARITY PASS: 0/1193688 bytes differ (0 pixels), scratch_words=179177
# 不一致时：PARITY FAIL + first_diff_offset / 期望与实际像素 / 面板内外差像素数
```

**它证明什么**：host 参考模型与 `src/lib.rs` 的算法一致（常量、面板几何、密度 alpha、标签字模逐一对应）；`--compare` 输出 `PARITY PASS` 时，证明被比对的 dump 与该参考模型**逐字节一致**（算法一致性）。它也是 3.70% 残差定因时用到的同一份复算工具。

**它不证明什么**：不证明真机可见。它不接触真机 OSD control 字、pixel format、stride、OpenVG→OSD 消费，也不证明核在模拟器或真机上被执行过；`--compare` 通过只说明"画布字节 == 参考字节"，"这些像素是否真被相机显示"仍只能由 G4 真机判据回答（`未测` / 真机 X-H2S）。`--format 0` 与 `2/3` 会被格式门直接拒绝，而不是猜测通过。

## 已知缺陷（2026-12-25，`L4` 覆盖测试发现）

**Parade 模式的 R 通道从未被采样。** `src/lib.rs:407/413` 把 `g` 写进 `rhist`，`:806-817` 的红段读的是 `hist(luma)` ⇒ 红段≠R，红/绿两段数据同源。

**当前处置：只文档化，不改字节。** 理由：
- 主交付功能是**亮度波形**，Parade 不是主线；
- 改核会让 `wave_core.bin` 变化 ⇒ 已发的所有卡 sha 全部作废，要重走 G1/G2/G3；
- 改法已在 `docs/internal/233` 写清（`r` 采样 + seg0 读 `rhist`），下一版连同性能优化一起做。

**使用建议**：在 Parade 模式下，把红段当"亮度"看，不要当 R 通道。

## 当前状态

- 编译、体积、指令集、重定位、host 对拍：`VERIFIED` / host
- 在模拟器里被钩子调用并产出正确画布：`VERIFIED-RUN` / 模拟器
- **真机：`未测`**。这套源码从未在任何一台相机上运行过。见仓库根目录 `WARNING.md`。
