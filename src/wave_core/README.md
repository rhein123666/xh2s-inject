# src/wave_core · 波形核源码

这是那个 **7,114 B、0 FP/SIMD、0 重定位** 的 AArch64 `no_std` 波形核。它是"画什么"的部分，与"什么时候画/画到哪"（桥 + hook）解耦。

## 文件

| 文件 | 作用 |
|---|---|
| `src/lib.rs` | 全部绘制逻辑：直方图、列聚合、密度着色、Y 插值、广播 IRE 刻度、F-Log2C 标签、网格 |
| `src/payload_entry.rs` | 扁平二进制的入口 `payload_entry`，二进制的 offset 0 |
| `Cargo.toml` / `Cargo.lock` | `no_std`、`panic = abort`、无 `alloc` |
| `link.ld` | 链接脚本：单一 `.text.payload` 段，丢弃 GOT/PLT，保证 PIC 且无重定位 |
| `tools/disasm_check.py` | 反汇编自检：0 FP/SIMD、0 重定位、无未定义符号 |

## 构建

```bash
rustup target add aarch64-unknown-none
cargo build --release -j 2 --target aarch64-unknown-none
# 从 ELF 提取扁平二进制（入口 offset 0）
llvm-objcopy -O binary target/aarch64-unknown-none/release/wave_core wave_core.bin
```

**不要并行跑模拟器**：单实例模拟器可占数 GB 内存，与 `cargo` 同时跑会把宿主内存吃满，表现为"随机失败"。

## 硬约束（改了就会破坏注入契约）

1. **体积 ≤ 7,114 B**。桥里的常量和内存预算是按这个长度排的；超出会压到相邻区域。
2. **0 FP/SIMD**。目标环境不保证 FP 上下文可用，混入一条 `fmov` 就可能把别人保存的浮点状态踩坏。
3. **0 重定位**。核被复制到一个固定物理地址裸跑，没有加载器替它修地址。
4. **无 `alloc`、无 panic 展开**。所有内存来自调用方给的一块缓冲。
5. **确定性**。同样输入必须产出同样字节 —— 这是能拿 `sha256` 做验收的前提。

## 二进制布局（供桥对接）

| 偏移 | 内容 |
|---|---|
| `+0x0000` | 入口 `payload_entry` |
| `+0x1708` | 入口跳板（桥的落点参照） |
| `+0x183c` | `wave_render_rgba` 的 C ABI 入口（桥通过 `blr x16` 调用） |

函数签名与参数语义以 `src/lib.rs` 中 `extern "C"` 定义为准，本文不复述，避免两边不一致。

## 验收（缺一不可）

1. `cargo build` 后 `llvm-objcopy` 出来的 `wave_core.bin` **正好 7,114 B**；
2. `tools/disasm_check.py` 全项 PASS（0 FP/SIMD、0 重定位、无外部符号）；
3. **host 侧参考模型逐像素对拍**：同一输入在 host 上用等价算法渲染，与模拟器 dump 的画布比 `sha256`，必须完全相等；
4. 桥侧 `dc cvac` + `dsb` 存在（否则硬件读到旧像素）。

第 3 条是本项目抓出"重入"问题的关键手段 —— 当时画布差 3.70%，肉眼看起来像"算法不准"，实际是同一块画布被反复渲染 15 次、帧底按 `0.55^n` 指数消失。**没有逐字节对拍，这个 bug 永远定不到因。**

## 当前状态

- 编译、体积、指令集、重定位、host 对拍：`VERIFIED` / host
- 在模拟器里被钩子调用并产出正确画布：`VERIFIED-RUN` / 模拟器
- **真机：`未测`**。这套源码从未在任何一台相机上运行过。见仓库根目录 `WARNING.md`。
