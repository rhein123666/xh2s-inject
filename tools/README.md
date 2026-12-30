# tools · 门禁与工具清单

本项目所有"能不能进下一阶段"的判断都由脚本给出，不靠肉眼。这些脚本与本地路径、卡产物目录强耦合（数千行），**未直接入库**；这里记录它们的职责、判据与易错点，便于复现或重写。

## 1. 门禁脚本

| 脚本 | 阶段 | 判据 | 易错点 |
|---|---|---|---|
| `verify_card.py` | G2 | 整卡 < 256 MiB、与 stock 差异只允许出现在声明区间、`marble_init` 自洽、payload 逐字节 | 必须用 **stock** 镜像做基准，不能用已 patch 的镜像 |
| `verify_frame_card.py` | G2 | 同上 + v5 profile（允许 `replaces=null`） | 旧 profile 会强制 v4 的 `replaces` 摘要 → v5 误判 FAIL |
| `check_all.py` | G1+G2 | 四条腿全过：布局 / 预算 / 逐字节 / 常量解码 | 任一腿 FAIL 即整体 FAIL，不许"其余都过" |
| `check_placement.py` | G1 | 落点三类判定：全在 stock 内 → 必须 `replaces`；全在外 → 必须 `null`；**半内半外 → 默认 FAIL** | 半内半外是最容易被忽略的失败形态 |
| `check_dump.py` | G3 | 按**包布局**解析结果槽（`+0` magic，`+4` 可能是 rc 也可能是 ctrl0） | 槽语义随 payload 变，盲读 `+4` 必错 |
| `wave_pixel_formats_v2.py` | 设计 | format 0 的三种互斥编码必须显式命名；format 2/3 一律拒绝；输出强制标 `REAL-DEVICE-GATED` | 默认值会让人以为"已经知道真机格式" |
| `disasm_check.py` | G1 | 逐条反汇编：0 FP/SIMD、0 重定位、保存/恢复闭合 | 前导区在保存块之前覆写寄存器，是最隐蔽的一类缺陷 |
| `check_g3_pass.py` | G3 准出（离线只读） | 用法 `python tools/check_g3_pass.py <run_dir>`（只读、PASS=0/FAIL=1）：21 项核对 RESULT.md/stdout.log/timing.txt/dump-*.bin | 只读、不启动模拟器、不触真机/SD/固件 DAT；PASS 仅 `EMULATOR ONLY`，非 G4 真机证据 |

## 2. 差异工具

```bash
python check_card_diff.py --stock ffboot_stock.bin --card card_out/ffboot.bin
# 期望输出：仅声明区间（如 4 B hook + 308 B 桥 + 7,114 B 核）有差异
```

**为什么必须有它**：曾有一张卡把旧 AF 基线 `mov w0,#3000` 一起打进镜像（来自打包脚本的默认补丁表），波形卡会顺带改对焦目标码 —— 这个错误**不报错、不崩溃**，只有逐字节 diff 才能发现。

## 3. 运行纪律

- 模拟器**同一时刻只跑 1 个**（单实例内存占用可达数 GB）；
- 构建 `-j 2`，且**不与模拟器并行**；
- 单次模拟器运行 200–500 s，必须带 `--wall-seconds` 之类的上限，否则 `finish()` 永不写 dump；
- 所有路径用 ASCII、E 盘（本项目约定），中文路径喂原生二进制会出编码问题。

## 4. 判定口径（避免自欺）

| 想要的结论 | 需要的证据 |
|---|---|
| 钩子被执行 | 结果槽出现 magic，且 stock 该处为 0 |
| 核被执行 | 核驻留区未损 + 结果槽写回 |
| 画布正确 | 与 host 参考模型 `sha256` 相等（不是"看起来像"） |
| 渲染被开关 | A0/A1 或 B0/B1 两态像素数差异 |
| 事件发生 | 计数 0→1（不是"恒亮"） |
| 真机成功 | 屏幕上真的出现波形 —— 其余都不算 |
