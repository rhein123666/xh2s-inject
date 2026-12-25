# src · 载荷源码

这里放**可公开、可自证**的最小载荷。它们的共同约束：

- `#![no_std]`，`aarch64-unknown-none`
- **0 FP/SIMD 指令、0 重定位**（PIC），扁平二进制 offset 0 = 入口
- 汇编层显式保存/恢复用到的寄存器，返回前 `ret` 回原厂下一条指令

| 文件 | 产物 | 用途 |
|---|---|---|
| `payloads/control_dump.rs` | 48 B（12 条指令） | **探针**：只读 `0xff990060` / `0xff9a0068`，写到 `0x1B000100/+4`。真机第一轮就靠它拿 pixel format |
| `payloads/hook_magic.rs` | 104 B | **闭环验证**：写 `0xDEADBEEF` 到结果槽 + 读两个 control 字 + 模拟被替换的 `mov w0,#3000`。用于证明"钩子 → 载荷 → 写回"整链成立。**注**：`mov w0,#3000` 是当年**被污染**的补丁值（`0x1705344` 的 stock 实为 `ldrh`，`0x79401660`），该补丁已从卡中清除；此载荷只对旧污染卡成立，留作历史证据 |
| `payloads/link.ld` | — | 扁平二进制链接脚本（`.text.payload` 段，无 GOT/PLT） |

## 波形核

波形核源码已入库：[`wave_core/`](wave_core/) —— 7,114 B、`no_std`、0 FP/SIMD、0 重定位，含构建命令、二进制布局与四条硬约束。

## 未入库的部分

| 组件 | 大小 | 为什么暂不入库 |
|---|---|---|
| vg 桥 / frame 桥 / overlay 桥 | 308 / 452 / 284 B | 由生成器按布局参数产出（含 20 对 `movz/movk` 常量重映射），先公开布局表与规则，避免手改字节 |
| 卡构建器与门禁脚本 | — | 体积大且与本地路径耦合，见 `tools/README.md` |

## 构建（示例）

```bash
# 需要 rustup target add aarch64-unknown-none
cargo build --release -j 2 --target aarch64-unknown-none
# 链接后从 .text.payload 段导出扁平二进制（objcopy / llvm-objcopy）
```

**验收不是"编过了"**，而是：

1. `objdump -d` 逐条确认 **0 FP/SIMD、0 重定位、寄存器保存/恢复闭合**；
2. 常量逐字解码（BL 编码、`movz/movk` 对）；
3. 落点区间与内存预算无重叠；
4. 进卡后 `replaces` 规则正确（跨度内带 stock sha256，跨度外 `null`）。

这四步就是本项目 G1/G2 门禁的人工版。
