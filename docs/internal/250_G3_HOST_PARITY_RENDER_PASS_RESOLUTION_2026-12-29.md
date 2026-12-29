# 250 · G3 画布宿主逐字节 parity：47 像素差异归因与重复渲染累积效应

- 日期：2026-12-29
- 作用域：**`host overlay` 静态参考实现复算** ＋ **`EMULATOR ONLY` 既有 G3 dump 作为输入**
- 真机：**未测**。本文不构成 X-H2S 真机可用、安全可刷、波形可见或像素格式结论；未触碰相机、真实 SD 卡或固件/DAT 原件。
- 前文：`docs/242`（combo 档 G3 模拟器闭环；遗留「与 observe G3 差 47 像素，原因未查」）、`docs/241`（combo 设计/G1/G2）、`docs/136`（v4 波形核视觉规格）、`HOST_PARITY_SPEC.md`（`E:/AIWorkspace/cache/tmp/wave_core_v4/HOST_PARITY_SPEC.md`）。

## 0. 一句话结论

`docs/242` 遗留的 47 像素差异**已完全归因并逐字节复现**：把两份 G3 patch 中完全相同的 seed 画布送入 `wave_core_v4` 的 host 参考实现（`config=0x400069`、1062×281、format 1），连续重复渲染：

- **15 次** → 与 `g3_184/run_observe3/dump-6100000.bin` **逐字节相同**（SHA256 `9d545b000413a9181ea5ad5b38fcf47366123e6e0bff0c3300735f74a735a8f9`）；
- **26 次** → 与 `combo/run_g3_combo/dump-6100000.bin` **逐字节相同**（SHA256 `0d8967b06b5ca3f98b10f883748d8c674c8ce21f5fe433344de7e5857ed7153d`）。

证据等级：**`VERIFIED`（host overlay 逐字节 parity）**，输入为 **`VERIFIED-RUN` / `emu`** 的既有 dump；**不是新的模拟器运行，更不是真机验证**。47 像素差异来自两次模拟器 run 的**有效渲染次数不同（15 vs 26）**，不是 combo 桥新增的 ctrl 探针、不是像素随机性、也不是桥体渲染体差异所致。

## 1. 复核输入与复现方法

| 项 | 值 | 来源 |
|---|---|---|
| seed 画布 | `1193688 B`（1062×281 RGBA），SHA256 `04df1e3cdb68bbc7811a30f24f3991f987ec437ccb1b1dc3fd1de4c328dc8306` | 从 `combo/patch_v51_combo_g3.toml` 与 `g3_184/patch_v51_observe_g3.toml` 的 `0x6100000` patch 解出，两份**逐字节相同**（`at_ms=0`） |
| core 二进制 | `7114 B @0x6000000`，SHA256 `3193df46f4d33ef8…` | 两份 patch 相同；`E:/AIWorkspace/cache/tmp/wave_core_v4/wave_core.bin` |
| 桥体 | observe `396 B @0x9000000` SHA `4086fbfc…`；combo `468 B @0x9000000` SHA `a5cd33f0…` | `docs/242` §1.2；两者渲染体 68 条指令相同，combo 仅多 18 条 ctrl 观测指令 |
| frame 桥 | `452 B @0x9001000`，SHA `020f312162c283c6e679f5c685af74bc859e94c6b23ea829ed755a855f4de6ae` | 两份 patch 相同 |
| 宿主参考实现 | `E:/AIWorkspace/cache/tmp/wave_core_v4/tools/host_parity.py`（`render_reference` / `wave_render_rgba`），`config=0x400069` | 1:1 镜像 `src/lib.rs`，见 `HOST_PARITY_SPEC.md` §2 |
| 复核脚本 | `E:/AIWorkspace/cache/tmp/wave_bridge/combo/verify_g3_host_parity.py` | 本轮新建，只读 patch/dump，输出 `host_parity_result_2026-12-29.txt`，退出码 0 |

方法：从 seed 拷贝可变缓冲，按 `wave_render_rgba` 的 C ABI（固定 1062/281、`scratch=0x6300000`、`config=0x400069`）迭代调用 `host_parity.render_reference`，每轮与两份 G3 dump 做全画布逐字节比对（1,193,688 B）。

## 2. 结果

| 连续渲染次数 | 相对 seed 的画布 SHA256（前 16 位） | 与 combo dump 差异字节 | 与 observe dump 差异字节 |
|---:|---|---:|---:|
| 1 | `a1be0ba7d0fdb8ac` | 32492 | 32492 |
| 5 | `8972b13f174b120f` | 17989 | 17987 |
| 10 | `ef97bc97ed92862a` | 615 | 605 |
| **15** | **`9d545b000413a918`** | **72** | **0（逐字节相等）** |
| 20 | `02104f5013ac7470` | 15 | 71 |
| **26** | **`0d8967b06b5ca3f9`** | **0（逐字节相等）** | **72** |
| 27 | `ebb1ec93eddf19eb` | 4 | 72 |

- 47 个差异 RGBA 像素（72 字节）位于 `bbox=(921,209)–(927,230)`，各通道差 −7..+9、alpha 恒 255；两次 G3 运行相对 seed 的差异计数恰都是 11650 像素（bbox `(723,182)–(955,231)`），与 `docs/242` §2.2 记录一致。
- 47 像素差异的**成因**：`wave_core_v4` 的 `dim_backdrop` 对面板 `(723,182,233,50)` 做 `src*55/100`（`src/lib.rs:548,575-590`），每次调用都读取**当前画布**并乘 0.55，因此输出逐次逼近固定点。15 次与 26 次尚未完全收敛，残余源像素集中在面板右缘 `x=921..927, y=209..230`，表现为 ±1..4 的小幅 RGB 差。两份 dump 都落在同一收敛序列上，并无独立随机源。
- 诚实边界：combo 桥 enter 计数为 **27**（`0x1b000240=27`），而逐字节 parity 对应 **26 次** seed 上的有效渲染；差 1 次的具体原因本轮未证（可能为停止时快照处于「计数已自增、渲染未完成」之间，或一次调用未以 seed 为输入），不作断言。无论差 1 的成因如何，26 次连续渲染的逐字节相等已足以解释 47 像素差异。

## 3. 工程含义（对波形主线）

1. **combo 桥的 ctrl 探针不改写画布语义**：在相同 seed、相同 core、相同 config 下，宿主参考序列逐字节覆盖两份真实模拟器 dump；18 条新增 ctrl 观测指令未引起任何像素差异。
2. **暴露一个设计风险（INFERRED，host 序列）**：当前 `wave_core` 的 `src*55/100` 背景调暗是**累积非幂等**的，连续帧调用会反复压暗面板底图并逐步逼近固定点；真机若以每帧频率反复调用，底图持久化与 UI 覆盖行为需重新评估。此项是 host 静态序列推出的风险，不是真机显示结论。
3. **下一步可验证产物方向**：若继续波形图主线，可在 host overlay 上验证「幂等/固定底图」改法（例如分离背景衰减与源像素采样，或引入一次性状态标记），再决定是否需要新的模拟器 G3 运行；AF/追焦主线仍以 `docs/249` 的 41 行分发表状态链为接续点。

## 4. 门禁与证据边界

| 门 | 结果 | 作用域 |
|---|---|---|
| 既有 G3 模拟器 run（observe / combo，各 1 次） | 历史 `VERIFIED-RUN`（本轮未重跑模拟器） | `EMULATOR ONLY` |
| 本轮 host overlay 逐字节 parity | **PASS**：15 次 = observe dump、26 次 = combo dump | `VERIFIED` / `host overlay` |
| 真机 control 字、format、MMIO 读安全性、显示可见性、加载/启动/回滚 | **未测 / NOT_RUN** | 真机 X-H2S |

**本轮只读 host 静态参考复算 + 新建 1 个复核脚本与本文；无固件/DAT 改动、无补丁/打包、无新的模拟器运行、无真机或真实 SD 卡操作。**
