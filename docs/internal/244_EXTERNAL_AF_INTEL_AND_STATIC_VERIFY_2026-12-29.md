# 244 · 外部 AF 情报与 X-H2S 7.30 静字节/反汇编复核（2026-12-29）

> 范围：本文件是**外部线索检索 + 本地静态复核**，没有运行模拟器、没有打包新卡、没有修改固件/DAT、没有触碰真机或真实 SD 卡。
> 证据口径：外部仓库与媒体叙述=CITED（未独立复现）；本地 SHA-256、原字与新字=VERIFIED（亲读本地已校验镜像）；控制流含义=INFERRED；X-H2S 的 AF 效果=未测。
> 触发：用户 m01671 要求把**波形图 + 对焦/追焦优化**重新作为优先主线，同时关注互联网/Git 上的 Fujifilm 最新项目和成果。F3 guides 降为备选，见文末。

## 0. 三分钟结论

1. **有一条以前项目没有收录的新外部 AF 线索**：`arrebolmedia/xh2s-cine-mod` 在 `docs/RE_AF.md`、`patches/FIX_SPEC_730.md` 中描述了 X-H2S 7.30 的两种字节改法（Fix1：APP `0x3448360` 的 `b.eq`→`nop`；Fix2：OS 三处 36000→32000 的 MOVZ），并明确说**效果未在模拟器/真机验证**。
2. **外部给出的四个本地地址原字与 X-H2S 7.30 镜像逐字吻合**：OS `0x17021fc`、`0x17024a0`、`0x17024c0`，APP `0x3448360`。这证明该线索确实落在我们手头的 7.30 字节上，**不证明补丁有效或安全**。
3. 我们首次亲自反汇编了 Fix1 所在块：`0x3448360 b.eq 0x344837c`；`0x344837c` 取得 `[ctx+0x3408]` 并判决，非零或另一条件不满足则走 `0x3448364` 的 `ldrb/add/strb` 计数路径再回泵循环。因此补丁把 `b.eq` 改成 NOP 后，会**绕过 `0x344837c` 的零/状态检查，直接落入计数路径**。外部文稿说它可能“不再丢弃测量”，但我们本地只看到它绕过该分支；**该状态位的真实语义、调用频率变化和 AF 输出都未验证**。
4. 外部传播中的 15.9→20.1→24 次/秒等 AF 数字来自 **X-S20 社区实验**（Fuji Rumors 2026-12-22/27 转述 Edvard 的说法），**不是 X-H2S 实测**。不能把 X-S20 数字搬到 X-H2S，更不能称为本项目成果。
5. **当前不提交任何 AF 补丁、不进入 G2/G3、不上机**。唯一下一步是纯静态地追踪 Fix1 分支的语义与调用者（仍然 host/静态，必要时应先建“只观测”门禁）。

## 1. 外部来源与时间（检索日 2026-12-29）

| 来源 | 时间/元数据 | 读到了什么 |
|---|---|---|
| [arrebolmedia/xh2s-cine-mod](https://github.com/arrebolmedia/xh2s-cine-mod) | GitHub API：created `2026-12-28T05:24:20Z`，pushed `2026-12-28T23:40:06Z`，main，0 star/0 fork，42 文件；无 license 字段 | 自述性 X-H2S 7.30 cine mod；含 AF/shutter/false-color 等文档与脚本 |
| repo `docs/RE_AF.md`、`patches/FIX_SPEC_730.md`、`tools/verify_fix1.py` 等 | 同仓，main 快照已下载到本机 `E:/AIWorkspace/cache/tmp/research_external_20261229/arrebolmedia/` | Fix1/Fix2 地址、原字、新字、自称验证状态与自述证据边界 |
| [Fuji Rumors 2026-12-22](https://www.fujirumors.com/ai-firmware-brings-autofocus-improvements-to-older-fujifilm-cameras-and-explains-whats-wrong-in-the-algorithm/) | 2026-12-22（页面快照在本机 `.../research_external_20261229/articles/`） | 转述 Edvard 的旧机型 AF 修改；数字来自 **X-S20** |
| [Fuji Rumors 2026-12-27](https://www.fujirumors.com/edvard-misquotes-fujirumors-and-shows-how-much-fujifilm-modders-have-improved-5th-gen-camera-autofocus/) | 2026-12-27 | 5 代机社区 mod 的 15→24 次/秒、AF 改进列表；非 X-H2S 验证 |
| [Fstoppers](https://fstoppers.com/gear/modders-claim-theyve-fixed-fujifilm-autofocus-906143)、[DigitalCameraWorld](https://www.digitalcameraworld.com/cameras/the-vibe-coding-trend-feels-like-a-camera-wish-list-the-latest-wish-autofocus-improvements-on-older-fujifilm-cameras) | 2026-12-22/23 检索到 | 同一话题的媒体转述；未当作技术证据 |

**外部仓库的自述证据边界**：其 `patches/FIX_SPEC_730.md` 写“地址/编码已定位校验、效果未在模拟器/真机验证”；`RE_AF.md` 自己标注 Fix1 的含义存在 polarity 疑点。仓库 0 star、建立时间很短，不能把其结论当权威。

### 1.1 外部给出的字节补丁（仅存档为待核实线索）

| 项目 | 流 | VA | 文件内 offset | 原字（外部） | 外部声称的新字 |
|---|---|---|---|---|---|
| Fix2-A | OS `stream_00` | `0x17021fc` | `0x2e11fc` | `0x52919415` | `0x528fa015` |
| Fix2-B | OS `stream_00` | `0x17024a0` | `0x2e14a0` | `0x52919415` | `0x528fa015` |
| Fix2-C | OS `stream_00` | `0x17024c0` | `0x2e14c0` | `0x52919400` | `0x528fa000` |
| Fix1 | APP `stream_01` | `0x3448360` | `0x77e360` | `0x540000e0` | `0xd503201f`（NOP） |

外部解释：Fix2 把相机→镜头命令发出时间从 36 ms 提前到 32 ms（一轮 42 ms），以增加一帧内的测量；Fix1 改 AF 任务状态处理里的一个分支。外部同时说前一条的“丢弃测量”因果仍待确认。

## 2. 我们的本地独立复核（仅字节与反汇编）

### 2.1 输入镜像与哈希

使用已经审计并按 SHA-256 校验过的 7.30 分段镜像（只读）：

| 文件（`E:/AIWorkspace/cache/tmp/f12_audit_730/`） | 大小 | 映射基址 | SHA-256 |
|---|---:|---:|---|
| `stream-00300274_os.bin` | 12,015,376 B | `0x1421000` | `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` |
| `stream-00840274_app.bin` | 14,843,904 B | `0x2cca000` | `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` |

7.30 DAT 原件的 SHA-256 前段为 `87c566c1…b13f731b`（110,302,568 B，外部 `FIX_SPEC_730.md` 写出的同一摘要/长度与本项目记录一致）。

**本轮亲读复核结果（VERIFIED，host）**：

```
0x17021fc: 0x52919415  (bytes 15 94 91 52)   ✓
0x17024a0: 0x52919415  (bytes 15 94 91 52)   ✓
0x17024c0: 0x52919400  (bytes 00 94 91 52)   ✓
0x3448360: 0x540000e0  (bytes e0 00 00 54)   ✓
```

即：外部给出的四个地址原字与本地 7.30 镜像一致。这是**定位正确性**的旁证；新字只是由指令编码与位移可算出（外部也给出），本项目尚未应用、打包、跑模拟器或验证效果。

### 2.2 Fix2 三个 MOVZ 的静态含义

本地反汇编确认 OS `0x17021fc`、`0x17024a0` 处为 `mov w21,#0x8ca0`，`0x17024c0` 处为 `mov w0,#0x8ca0`；`0x8ca0` 十进制 36000。三处按外部建议可改为 `#0x7d00`（32000），得到上面的新字。**只证明立即数编码变化，不证明时间窗、测量次数或改善。**

### 2.3 Fix1 分支的本地反汇编（INFERRED，非运行证据）

以 Capstone 读 APP 镜像，`0x3448324` 附近关键序列（地址/指令）：

```
0x3448324  add x0, sp, #0xa0
0x3448328  bl  0x3447114
...
0x3448340  cmp w0, #2
0x3448344  b.eq 0x3448350
0x3448348  add x0, x19, w0, uxtw #2
0x344834c  str wzr, [x0, #0x33ec]
0x3448350  ldr x0, [x19, #0x3468]
0x3448354  add x1, x0, #0x14, lsl #12
0x3448358  ldr w1, [x1, #0x29a0]
0x344835c  cmp w1, #2
0x3448360  b.eq 0x344837c
0x3448364  add x1, x19, #3, lsl #12
0x3448368  ldrb w0, [x1, #0x408]
0x344836c  add w0, w0, #1
0x3448370  strb w0, [x1, #0x408]
0x3448374  bl  0x34476b8
0x3448378  b   0x3447fdc
0x344837c  add x1, x19, #3, lsl #12
0x3448380  ldrb w1, [x1, #0x408]
0x3448384  cbnz w1, 0x3448364
0x3448388  ldr w0, [x0, #4]
0x344838c  cmp w0, #0
0x3448390  ccmp w0, #7, #4, ne
0x3448394  b.ne 0x3448364
...
```

**能落的判断**：如果把 `0x3448360` 的 `b.eq` 打掉（NOP），控制流会直接落入 `0x3448364`：把 `ctx+0x3408` 的字节加一并写入，再跳到 `0x3447fdc`。原分支则先到 `0x344837c`，读同一字节；非零或后续状态条件不满足时也回 `0x3448364`。也就是说补丁改变了“通过检查”的可能性，像是让这种状态也走计数/延迟路径；它是否等于“少丢弃”，**要看 `ctx+0x3408` 的命名、后续泵循环如何消费它，以及置位/清零者是谁**。项目的 `af_core` 第三方算法路线与这条原厂 AF 任务控制流之间尚未建立数据/控制映射。

## 3. 外部传播的数字（只作 CITED，不能写成 X-H2S 结果）

- Fuji Rumors 转述的 **X-S20** 24 fps 对比：有测量帧率约 `15.9 → 20.1（Fix1）→ 24.0（Fix1+Fix2）`；无测量帧约 `34% → 16% → 0%`；因镜头移动丢弃 `23–27% → 0 → 0`。来源为外部视频/页面，本项目未独立复现，机型不同。
- Fuji Rumors 所述社区功能列表：更快的主体搜索、5th-gen 两台/多台的 AF 点数/选项等；仍是社区叙述，且不是 X-H2S 验证。
- 因此我们对外只能说：**“7.30 上确实存在与这些外部补丁地址相吻合的原厂分支；其语义与效果是我们下一步要静态追踪的问题。”**

## 4. 同日的 X-H2S 相关社区动态（CITED，不影响本项目结论）

- [openfugaku/openfugaku-tools #1815](https://github.com/openfugaku/openfugaku-tools/issues/1815)（2026-12-27 关闭）：X-H2S 7.30 的 DRAM 声明从 `0x80004000` 改到 `0x80000000`，用于让 subject-detection 工作缓冲成为 RAM；有模拟器验证叙述，**不是真机**。
- 同仓 #1777（X-T5 的 sensor frame time/sharpness timing）、#635（X-H2S 录制模式对比/相位 AF 收敛观察）、#1721（X-H2S 模拟器静态拍照）等 X-H2S 条目是后续可读的社区线索；本项目尚未据此改任何门禁。
- 新出现/更新的 `xh2s-cine-mod` 还声称 shutter angle、false color、4K open-gate、grain/halation 等；它们没有进入我们的 docs/243 评定过的 F0–F21 候选队列，优先级在用户 m01671 之后。

## 5. 状态变更与下一步

- **已被用户覆盖的旧顺序**：docs/243 的“F3 构图辅助下一候选”已降为备选；combo `ctrl format` 的旧下一步也未被执行，保留为历史任务。
- **当前主线**：波形图与对焦/追焦优化（用户 m01671）；先处理这条新 AF 线索的语义可证伪性。
- **唯一下一步（仅静态）**：标记 `0x3448364..0x344837c` 的 `ctx+0x3408` 写者/读者与循环消费点，确认 `w1==2` 的含义；再把 Fix1/Fix2 作为**未验证的外部算法假设**放入下一版证据表/AF 路线图，不生成卡、不运行模拟器。
- **不做**：不 patch 本地 DAT/镜像；不生成 AF 实验卡；不引用外部 `verify_fix1.py` 为本地 PASS；不宣称 X-H2S 对焦提升。

## 6. 可复现检查命令（只读）

```powershell
# 从项目根或其父目录
python -c "import hashlib, pathlib; p=pathlib.Path(r'E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin'); print(len(p.read_bytes()), hashlib.sha256(p.read_bytes()).hexdigest())"
# capstone 5.0.9 在 E:/AIWorkspace/cache/pylibs；PYTHONPATH 指向它后按基址 0x1421000/0x2cca000 反汇编
```

外部文件快照与原始网页的下载路径（只读缓存，非交付物）：`E:/AIWorkspace/cache/tmp/research_external_20261229/`。本文件不提交任何外部二进制、密钥或原 DAT。
