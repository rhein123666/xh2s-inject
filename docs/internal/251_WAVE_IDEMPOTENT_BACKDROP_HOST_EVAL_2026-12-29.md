# 251 · 波形核幂等/固定底图改法：host overlay 对照评估

- 日期：2026-12-29
- 作用域：**`host overlay` 参考实现复算** ＋ **`EMULATOR ONLY` 既有 G3 dump 作为输入**
- 真机：**未测**。本文不形成 X-H2S 真机可用、安全可刷、波形可见或像素格式结论；未触碰相机、真实 SD 卡或固件/DAT 原件。
- 前文：`docs/250`（G3 47 px 差异归因：15 vs 26 次连续渲染）、`docs/136`（v4 视觉规格）、`HOST_PARITY_SPEC.md`、`src/lib.rs:548,575-590`（`dim_backdrop`）。

## 0. 一句话结论

在 `docs/250` 归因基础上，对三种改法做 host overlay 对照：**只把 `BACKDROP_KEEP_Q100`/`LABEL_KEEP_Q100` 改为 0（B1）或 1（B2）并不能使同缓冲重复调用幂等**，仍因信号采样包含面板自身而漂移，直到约第 26 次才收敛；**固定底图快照（C：一次性面板/标签压暗快照 46,600 B，每帧从原始输入恢复面板并跳过再次压暗）从第 1 次到第 30 次逐字节完全一致**（SHA `1758d7ab14952d5a…`）。证据等级 **`VERIFIED`（host overlay 逐字节复算）**；未编译 AArch64、未进模拟器/卡、未证真机显示。

由此订正 `docs/250` §3 的初步方向：非幂等有**两个**来源 —— ① `dim_backdrop` 每次读当前画布乘 55/100；② `sample_wave_grid` 的 `signal_band=(0,h)` 把面板自身也纳入直方图采样（面板 233×50 = 11,650 px，占全帧 298,422 px 的 3.90%）。仅消除 ① 不足以消除反馈。

## 1. 输入与方法

| 项 | 值 |
|---|---|
| seed 画布 | `1,193,688 B`，SHA256 `04df1e3cdb68bbc7811a30f24f3991f987ec437ccb1b1dc3fd1de4c328dc8306` |
| observe / combo dump | SHA `9d545b000413a9181ea5ad5b38fcf47366123e6e0bff0c3300735f74a735a8f9` / `0d8967b06b5ca3f98b10f883748d8c674c8ce21f5fe433344de7e5857ed7153d` |
| 宿主参考实现 | `E:/AIWorkspace/cache/tmp/wave_core_v4/tools/host_parity.py`（`render_reference` / `render_wave_core` / `draw_label` / `dim_backdrop`） |
| 本轮脚本 | `E:/AIWorkspace/cache/tmp/wave_bridge/combo/verify_idempotent_backdrop.py` |
| 本轮输出 | `E:/AIWorkspace/cache/tmp/wave_bridge/combo/idempotent_backdrop_result_2026-12-29.txt` |
| 产物哈希 | 脚本 SHA256 `657d5515cc722bd4c7808b381b67f5f49ed19f7ca5f651aa69a78974118c60a2`；输出 SHA256 `f9eec37e6dcaebedc268797dc8c046c3eef7e64b6e9f36f32fb6535f72d147d9` |
| 参数 | `config=0x400069`（mode=1 Luma、matrix=1 Rec709、layout=4、envelope=true）、1062×281、format 1、panel `(723,182,233,50)`、label `(723,182,96,12)` |

三种变体：

- **A 基线**：现行 v4，同一缓冲连续调用 `render_reference`（复现 docs/250）。
- **B1/B2**：仅改 `BACKDROP_KEEP_Q100=LABEL_KEEP_Q100=0`（或 `1`），无持久状态，其余逐字节不变。
- **C 固定底图**：初始画布一次性做面板 `src*55/100` 与标签 `src*40/100` 压暗，取面板 46,600 B 快照；每轮从 seed 拷贝全画布、恢复面板快照，随后 core 跳过 `dim_backdrop`、标签只画 `F-Log2C` 墨迹。宿主模型对应「46,600 B 持久面板快照 + core/bridge 改动」。

## 2. 结果（逐字节）

| 变体 | pass1 | pass2 vs pass1 | pass3 vs pass1 | pass15 vs pass1 | pass26 vs pass1 | pass30 vs pass1 | 说明 |
|---|---|---|---|---|---|---|---|
| A 基线 | — | — | — | 15 次 = observe dump | 26 次 = combo dump | — | 47 px/72 B（15 vs 26）；2 px/4 B（26 vs 27） |
| B1 keep=0 | `8f8d3708099a8c55` | 2410 px / 6781 B / Δ230 | 2409 px / 6763 B / Δ230 | 2409 px / 6761 B / Δ230 | 2409 px / 6762 B / Δ230 | 与 pass26 同 SHA **收敛** | 非幂等；约 26 次收敛 |
| B2 keep=1 | `832c11d79f565686` | 8368 px / 15895 B / Δ228 | 8370 px / 15901 B / Δ230 | 8370 px / 15905 B / Δ230 | 8370 px / 15904 B / Δ230 | 与 pass26 同 SHA **收敛** | 非幂等；约 26 次收敛 |
| C 固定底图 | `1758d7ab14952d5a` | **0 px / 0 B** | **0 px / 0 B** | **0 px / 0 B** | **0 px / 0 B** | **0 px / 0 B** | 1..30 次 SHA 全等，**严格幂等** |

C 相对 A 的视觉差异（仅在面板内，面板外 pass1 差异像素为 **0**）：

- pass1：3,328 px / 8,052 B，最大通道差 224（直方图采样从压暗后面板取值，低亮度 bin 分布变化）；
- pass26：11,163 px / 32,858 B，最大通道差 233（同时消除了 A 累积压暗漂移与波形反馈）。

## 3. 工程含义与门禁

1. **最小常量改法不成立（VERIFIED / host overlay）**：把两个 `KEEP_Q100` 归零会改变底图视觉（45% 暗化 → 纯黑），但仍无法阻止信号自采样反馈，重复调用要到约第 26 次才收敛；且收敛值依赖调用次数历史，不满足幂等。
2. **固定底图成立但需要状态（VERIFIED / host overlay）**：C 通过「恢复初始面板 + 跳过再次压暗」把重复调用化为同一固定点，需 46,600 B 持久面板快照及 core `dim_backdrop`/`draw_label` 与 bridge 的对应改动；若输入帧本身变化，快照语义（一次性锁定首帧面板 vs 每帧重新采样原始画面）仍需在真机帧链上确定。
3. **未做**，且不属于本轮结论：AArch64 重编译、桥体改动、G3 模拟器复跑、卡打包、真机显示与回滚。以上全部 `NOT_RUN` / `未测`。

**本轮只读 host overlay 参考复算 + 新建 1 个评估脚本与输出 + 本文；未改固件/DAT、未生成补丁/卡、未运行新模拟器、未触真机或真实 SD 卡。**
