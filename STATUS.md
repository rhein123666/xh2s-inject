# STATUS · 活状态板

> 最后更新：**2026-12-29**（最新同步：G3 预算扩展 D 仍撞 wall-clock-limit、吞吐退化 2.66x、docs/258；AF Fix1 `P+0x169a0` 门控字段静态取证 docs/257；G3 预算扩展 C 撞 wall-clock-limit、docs/256 订正 docs/255；frame 桥尾部静态核对与本机查看器 docs/255、AF/追焦 `0x3328500` 状态路径静态复核 docs/254；wave_core v5 双桥同步与 G3 模拟器验证 docs/253；docs/252 `8f87f44`、docs/251 `2529f0a`、docs/250 `0f0dd8a`）
> 状态口径：`VERIFIED-RUN`（本机实测输出）> `VERIFIED`（亲读字节/反汇编）> `CODE` > `INFERRED` > `未测` > `已证伪` > `CITED`
> **口径（用户 2026-12-29 订正）**：当前不执行真机步骤是因为**目前没有真机**，并非永久禁止；后续具备指定机身与回滚条件后按 `docs/115` 独立门禁推进真机验证。**模拟器允许正常运行**，结果按 `EMULATOR ONLY` 标注且不等同真机。本项目目前没有任何 X-H2S 真机验证证据，见 [WARNING.md](WARNING.md)。

## 1. 当前结论（2026-12-29）
- **最新实证（docs/258，G3 预算扩展 D 8 s / 720 s 仍撞 wall-clock-limit）**：`VERIFIED-RUN`（`EMULATOR ONLY`）——仅 3 处替换预算参数（`OUT`→`_d`、`timeout 540`→`780`、`--seconds 5 --wall-seconds 480`→`--seconds 8 --wall-seconds 720`；补丁 `69052f04…e732`、core `1681869f…c402`、桥 `f0dcd7fe…500f` 与 G3.1 门禁未变）的 `run_g3_v5core_d` **仍 FAIL**：`stop_reason="wall-clock-limit"`、`guest_seconds=2.601`、`wall_seconds=698.6133843`、**268.5941500576701 host s/guest s**（较 run C 101.0354 退化约 **2.66x**，720 s 墙钟内 guest 进度反少于 run C 4.637 s）、T0=`1798536600`、T1=`1798537329`、`EXIT=0`、`elapsed_s=729`、CPU0 PC `0x60006b0`（`lr=0x6f`、`x0=0xe9`）。G3.1 画布 FAIL（`125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` == 恢复 dimmed 快照 ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`，`first_diff_vs_golden=776028`）；G3.2/3/4 PASS、G3.5 5/6 PASS（`dump-1b000240.bin` SHA `a4a833d2…12b4`，开头 `1400000014000000...`）；rc 字 `0x1b00104=0`/`0x1b00124=0`。scratch `hist_sum=13224232`（host `16711632`，~79.1%）、edges 前 466 B SHA `355c4433…2b14`、精确 cut = row 222（0-based）/ x=382（到该 cut 与 host_parity 增量 0 差异，较 run C row 131/x=576 推进）。**核心结论**：增加墙钟预算未解决，吞吐退化 2.66x 是主要变量（成因 INFERRED/未证）；本机查看器默认已改 8 s/720 s、timeout 780 并重启于 `49773`（PID 4408，仅本机工具状态，不宣称 G3 通过）。**唯一下一步**：隔离宿主 CPU 负载后在宿主吞吐 ≤~101 host s/guest s 条件下重跑完整 ≥8 guest s 网格，或先定位吞吐退化来源（17:58 截止本轮不执行）。**G3 仍 FAIL；`EMULATOR ONLY`；真机 X-H2S NOT TESTED。** 见 [`docs/internal/258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md`](docs/internal/258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md)。
- **AF/追焦静态实证（docs/257，STATIC ONLY / v7.30）**：Fix1 门控 `0x344835c cmp w1,#2; 0x3448360 b.eq 0x344837c` 读全局 u32 `0x4940588`（`u32[P+0x169a0]`，切片 `0x3448350..0x344837c` SHA `283b2440…d7aa`）；同字第二消费者 `0x3327828 ldr w0,[x0,#0x2dc8]` → `cmp w0,#4` → `strb w1=1,[x20,#0xc7a]`（切片 `0x3327754..0x332783c` SHA `78001e70…c427`），证明为多值状态/枚举而非布尔；业务命名/AF 归属 INFERENCE/未证；有界负结果（3,710,976 条线性追踪、1,050 个 ADRP 起点前向 `0x140` B 窗口 1 读 0 直接写）不能称「无写者」；工具链更正 Python 3.13.17 + Capstone 5.0.7，APP 切片 SHA `86c8c9f0…764f`。**无 AF 载荷/补丁/模拟器/真机证据**；唯一下一步有界追 `0x4940588` 写者（含 `0x49297c0+0x16dc8`）。见 [`docs/internal/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md`](docs/internal/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md)。
- **最新实证与口径订正（docs/256，订正 docs/255 §4/§5/§6）**：`VERIFIED-RUN`（`EMULATOR ONLY`）——仅把预算参数由 3 s/280 s 改为 5 s/480 s（`OUT`→`run_g3_v5core_c`、`timeout 360`→`540`，补丁 `69052f04…e732`、core `1681869f…c402`、桥 `f0dcd7fe…500f` 均未变）的 `run_g3_v5core_c` **仍 FAIL**：`stop_reason="wall-clock-limit"`、`guest_seconds=4.637`、`wall_seconds=468.5013613`、101.0354 host s/guest s、T0=`1798535860`、T1=`1798536344`、`EXIT=0`、`elapsed_s=484`、末态 CPU0 PC `0x60005e4`（`lr=0xdf`、`x0=0xff`）。G3.2 头 `[0x57415635,1062,281,0x400069]`、G3.3 payload SHA `137b6d09…f8129`、G3.4 46,616 B 全 PASS，G3.5 5/6 PASS（`dump-1b000240.bin` SHA `582b21f5…126cd3` 开头 `35000000...` vs v4 `1b000000...`），**G3.1 画布 FAIL**（`125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`）；scratch `hist_sum=7823144`（host `16711632`）、edges 前 466 B SHA `53e2118b…6bc278`、精确截断 row 131（0-based）/ x=576，rc 字 `0x1b00104=0`/`0x1b00124=0`。**订正**：docs/255 中「5 s/480 s 是正确最小修复」及查看器默认 `5 s/480 s` 已过时；查看器默认应由另一任务改为 `guest=8 / wall=720`（POST/外层 `timeout 780`），本轮不改查看器代码；按 ~101 host s/guest s 需放大墙钟预算（INFERRED），不改 core/桥二进制。**G3 整体仍 FAIL；真机 X-H2S NOT TESTED。** 见 [`docs/internal/256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md`](docs/internal/256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md) 与 [`docs/internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md`](docs/internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md)（§5/§6 订正注记）。
- **最新实证（docs/255，frame 桥尾部静态核对 + 本机查看器）**：`VERIFIED`（静态字节/反汇编，v7.30）——frame 桥 `0x9001000` 在 `rc==0` 后 `dc cvac` 刷 `0x6100000..0x62236d8`、`dsb ish`，再以 `x1=0x6100000`、`w2=0x1098`、`w3=1`、`w4=0`、`w5=0`、`w6=0x426`(1062)、`w7=0x119`(281)、`[sp]=0` 调 OS `0x18a2fd4`；后者置 `[x0+0x30]+0x8c=1` 并交给 `0x18b0ea4` 作显示/通知提交，**不写画布**，排除「core 返回后由提交函数恢复快照」。`0x18a2fd4` 全段仅 1 处精确 qword 引用 OS `0x1f94010`；下游业务语义 INFERENCE/UNTESTED。`g31-diag` 已逐字节证明 G3.1 画布停在恢复快照是 `--seconds 3` 的 `guest-time-limit` 在末次 core 57.67% 处截断（row=162,x=178，172042/298422，二进制无缺陷），最小修复为不改字节以 `5 s / 480 s` 重跑（子智能体 `g31-rerunner`，独立目录 `run_g3_v5core_c`；结果未出前 G3 仍 FAIL）。本机交互查看器 `E:/AIWorkspace/cache/tmp/wave_gui_v5/` 上线 `http://127.0.0.1:49773`（`GET /` 200，19,921 B），默认已修正 `5 s/480 s`（`timeout 540`），模拟器互斥 409 生效；瞬时预览为 HOST OVERLAY / 已验 Rust v5 输出。见 [`docs/internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md`](docs/internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md)。**真机 X-H2S NOT TESTED，不得声称可刷。**
- **AF/追焦最新实证（docs/254，STATIC ONLY / v7.30）**：`0x3328500` 全段 0 处 `bl` 调用者、不进入 dispatcher，订正 docs/248/249 的「父函数调用打印状态」为**无静态可见调用者的诊断快照读取/记录入口**（非状态转移边）。索引口径勘误：硬件表 `0x3787090 + b0*8` 锚点 P1[17]/[21]/[27]=`0x32c0b38`/`0x32c0c6c`/`0x32c10c0`，P2[18]/[22]=`0x32c2da0`/`0x32c2e84`（旧 14/18/24、15/19 差 2 不得混用）。caller1 `0x32e0a5c` 以 `u8[0x4c136cc]` 两处 `cmp w0,#2` 门控事件 `0x17d1` 发射，caller2 `0x33275b8` 为 row32 写 `w27=3` 后收尾判定；二者均不写 w19/w27 表。CFG 验证 w19 写者集中在 `0x32a6b8c`(row27)/`0x32a7468`(row32) 两个 switch，五 handler 最小可达 `(w19,w27)` 为 `(6,3)`、`(8,4)`、`(11,13)`、`(5,4)`、`(8,3)`，continuation `-b1` 不可产生大 w27；`mov w0,#2` 741 处调用点 0 处直接 `cmp w0,#2`，仅向上传播。**无 AF 载荷/补丁/模拟器/真机证据，无 AF 改善证据**；动态行为 untested。见 [`docs/internal/254_AF_FIX1_STATE_PATH_STATIC_VERIFY_2026-12-29.md`](docs/internal/254_AF_FIX1_STATE_PATH_STATIC_VERIFY_2026-12-29.md)。

- **最新实证（docs/253，波形主线，G3 整体 FAIL）**：双桥同步修复（静态字节/反汇编 VERIFIED）——旧 `E:/AIWorkspace/cache/tmp/wave_bridge/combo/patch_v51_combo_g3.toml` frame 桥 `0x9001000`（452 B）仍留 v4 `mov x16,#0x1708`，`tools/build_v5_patch.py` 将 frame 桥偏移 `0x101`（`0x9001101`）`0xE1→0xF5`（`10e182d2`→`10f582d2`），与 combo 桥 `0x9000000` 偏移 `0x15D` 同步；frame 桥 SHA `020f3121…`→`4944ecb2…`，新补丁 `E:/AIWorkspace/cache/tmp/wave_core_v5/patch_v51_combo_v5core_g3.toml` SHA `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`（4,807,786 B）。快照头地址订正 `need=179177` u32 = 716,708 B = `0xAEF24` ⇒ `0x63AEEFA4`（docs/252 旧 `0x630AF024` 差 640 B，已订正 §3 并补双桥同步为第 4 项）；`tools/verify_v5_static.py` V5.10 新增双桥校验，V5.1..V5.10 全 PASS。**模拟器运行 `EMULATOR ONLY`**：`run_g3_v5core_b`（T0=1798534641、EXIT=0、T1=1798534869、228 s、`guest-time-limit`），`tools/analyze_v5_g3.py` 修复行跨距后 G3.2 头 `['0x57415635','0x426','0x119','0x400069']` @`0x63aefa4`、G3.3 payload SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`、G3.4 46,616 B、G3.5 六侧 dump 全等于 v4 combo G3 均 PASS；**G3.1 画布 FAIL**（`dump-6100000.bin` SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`），面板外 0 px 异于 seed、面板逐字节等于快照 payload（无琥珀边框/绿波形墨迹/F-Log2C 标签）、rc word `0x6800000+4`=0。**G3 不得标 PASS，根因由 `g31-diag` 另案诊断，本轮不作根因断言**；真机显示/format/control 字/MMIO 读安全性/启动回滚全部 `未测`。见 [`docs/internal/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md`](docs/internal/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md)。
- **最新实证（docs/252，波形主线）**：docs/251 的固定底图快照方案已落地为纯整数 `no_std` AArch64 `wave_core v5`（独立目录 `E:/AIWorkspace/cache/tmp/wave_core_v5/`，未覆盖 v4）。scratch 尾部 `[magic=0x57415635,w,h,config]` 4 u32 + `ow*oh*4` B 面板快照（46,600 B，总 190,831 u32 ≤ 桥 816,678 u32），无全局/静态可变状态；采样前恢复快照，标签仅画墨迹。host `cargo test` 11/11 PASS，持久画布 30 遍逐字节等于 docs/251 C golden（`1758d7ab14952d5a…`）。**VERIFIED（host overlay + 静态字节/反汇编）**：`wave_core.bin` 7086 B ≤ 7114（SHA `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`）、0 FP/SIMD/reloc/undef、`wave_render_rgba` `O=0x17a8` ⇒ 卡布局入口 `0x60017a8`；v5 桥变体 468 B 相对 v4 仅 1 字节不同（偏移 `0x15D` `0xE1→0xF5`），V5.1..V5.9 静态门全 PASS。**无新模拟器运行、无卡镜像、无真机证据**；真机显示/format/control 字/MMIO 读安全性/启动回滚全部 `未测`。见 [`docs/internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md`](docs/internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md)（§3 已按 docs/253 订正快照头地址为 `0x63AEEFA4` 并补双桥同步要求）。
- **最新实证（docs/250，波形主线）**：`docs/242` 遗留的「combo G3 与 observe G3 画布差 47 像素」已完全归因并逐字节复现：同一 seed 送 `wave_core_v4` host 参考实现（`config=0x400069`，1062×281，format 1）连续渲染 **15 次 = observe dump**（SHA `9d545b000413a9181ea5ad5b38fcf47366123e6e0bff0c3300735f74a735a8f9`）、**26 次 = combo dump**（SHA `0d8967b06b5ca3f98b10f883748d8c674c8ce21f5fe433344de7e5857ed7153d`）；成因是 `dim_backdrop`（`src/lib.rs:548,575-590`）`src*55/100` 的累积非幂等调暗，combo 桥新增 18 条 ctrl 探针不改画布语义。证据等级 **`VERIFIED`（host overlay 逐字节 parity）**，输入为历史 `VERIFIED-RUN`/`emu` dump，非新模拟器运行；combo enter 计数 27 与 26 次有效渲染的差 1 原因未证。**真机仍完全未测**；工程风险（INFERRED）：高频调用会反复压暗底图，需评估幂等/固定底图改法。见 [`docs/internal/250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md`](docs/internal/250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md)。
- **最新实验候选**：`card_out_v51_combo`（ffboot SHA-256 `ec5d7436009cfc6f6a3add49aaec1e2b673d76e1e8e176be52858efa8509b3d5`）。它是 host 打包卡 + 模拟器运行时注入的运行证据，**不是真机可用卡**。
- **最新实证**：combo 探针的模拟器 G3 单次 `EXIT=0`（276 s，`guest-time-limit`）。证据文档：[`docs/internal/242_COMBO_G3_EMULATOR_2026-12-29.md`](docs/internal/242_COMBO_G3_EMULATOR_2026-12-29.md)。
- **当前优先级（用户 m01671）**：波形图 + 对焦/追焦优化。波形最新见 [docs/252](docs/internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md)（v5 AArch64 固定底图核心与桥静态绑定）、[docs/250](docs/internal/250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md)（47 px 差异归因）与 [docs/251](docs/internal/251_WAVE_IDEMPOTENT_BACKDROP_HOST_EVAL_2026-12-29.md)（幂等/固定底图 host 对照）；AF 近期只读静态工作见 [docs/245](docs/internal/245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md)、[docs/246](docs/internal/246_AF_FIX1_EVENT_17D1_WRITER_CHAIN_2026-12-29.md) 、[docs/247](docs/internal/247_AF_FIX1_CALLER_CFG_CORRECTION_AND_PARENTS_2026-12-29.md)、[docs/248](docs/internal/248_AF_FIX1_DISPATCHER_TABLE_LINK_2026-12-29.md) 与 [docs/249](docs/internal/249_AF_FIX1_DISPATCHER_STATE_TRANSITIONS_2026-12-29.md)；**没有新增 AF 载荷、补丁、模拟器或真机证据，没有 AF 改善证据**。
- **波形幂等/固定底图（docs/251，最新）**：host overlay `VERIFIED` 逐字节复算表明，仅把 `BACKDROP_KEEP_Q100`/`LABEL_KEEP_Q100` 改为 0（B1）或 1（B2）**不幂等**（pass1→2 漂 2410/8368 px，约 26 次收敛，因 `signal_band=(0,h)` 把面板纳入直方图自采样）；固定底图快照 C（一次性面板/标签压暗 46,600 B 快照，每帧恢复面板并跳过再次压暗）pass1..30 SHA 全等 `1758d7ab14952d5a…`，严格幂等，相对基线 pass1 差 3328 px、pass26 差 11163 px/32858 B，面板外 pass1 差 0 px。订正 docs/250 §3 的初步方向：非幂等有两个来源（累积压暗 + 信号自采样）。**未编译 AArch64、未进模拟器/卡、真机未测。**
- **AF 线索**：外部仓库 `arrebolmedia/xh2s-cine-mod` 给出的 OS `0x17021fc/0x17024a0/0x17024c0` 与 APP `0x3448360` 原字，和本地 7.30 镜像逐字吻合；Fix1 被本地反汇编确认会绕过 `0x344837c..0x3448394` 的检查而落入 `[ctx+0x3408]` 计数路径。这仅是定位/控制流事实，**不证明 AF 改善**；外部传播的 15.9→24 次/秒是 X-S20 社区数字，不是 X-H2S。
- **静态追踪新进展（docs/245）**：`ctx` 基址为 `0x4b13620`，`[ctx+0x3408]=0x4b16a28`；`0x34470b4` 返回 1 iff `u8[P+0xc] <= u8[ctx+0x3408]`，`P=[ctx+0x3468]`。handler `0x3447c48` 的 event 0x17d1 把 `[ctx+0..0x28]` 六个 qword 复制到 `ctx+0x3458..0x3480`（`P=[ctx+0x3468]`、`Q=[ctx+0x3478]`、`R=[ctx+0x3480]`）；event 0x17de 与更新泵 `0x34476b8` 使用 P/Q/R。**仅是 host 静态 VERIFIED 指令 + INFERRED 数据流，未证 P/Q/R 业务名、`w1==2` 语义或 AF 效果。**
- **前一步直接访问扫描（docs/245 §6，解释已被 docs/246 补正）**：Capstone 单遍线性常量追踪在 APP 中捕获 `ctx[0..0x30)` 的 21 条直接访问（全为读、写 0；span `0x3500` 校准得 171 条并命中已知 `ctx+0x3468` 读取正例）；9 条常量调用实参候选位于 `ctx+0x2170..ctx+0x34c8`，无一位于头块；OS/lazy 同法均 0 条，三段镜像也没有指向头块的对齐 8-byte raw 字面量。该输出只按有限扫描口径保留，**不再表示写者未知或头块疑似只读/恒零**。
- **event 0x17d1 写者链（docs/246，入口归属按 docs/247 订正）**：全 APP 扫描找到发送 wrapper `0x345aeec`（event `0x17d1`/queue `0x65`/len `0x30`，x0..x5 六个 qword payload）；只有 3 个对齐直接 BL：`0x32e0e70`、`0x3327a9c`、`0x33f6250`，无 qword 字面量引用。handler `0x3447c48` 把消息 destination 设为 `ctx=0x4b13620`，OS 接收函数 `0x17eeee8` 调复制 helper `0x17f20c8(dest=ctx, src=消息内联 payload, len=0x30)`，随后 handler 把六 qword 复制到 `ctx+0x3458..3480`。六参数映射 x0→`ctx+0x3458`,x1→`+0x3460`,x2→`+0x3468=P`,x3→`+0x3470`,x4→`+0x3478=Q`,x5→`+0x3480=R`。**指令/寄存器方向为本地静态 VERIFIED；OS API/memcpy 语义为 INFERRED；未运行，业务角色、高层触发、字段语义与 AF 效果未证。**
- **调用者 CFG / 父调用（docs/247，最新）**：按直接分支可达性复核，三真实 caller 入口为 `0x32e0a5c`、`0x33275b8`、`0x33f5e24`；旧记 `0x332672c`、`0x33f5188` 是邻接别的函数，**入口归属作废**。caller1/2 的直接 CFG 中所有正常返回经过 wrapper 调用；caller3 入口要求对象 `+0x10/+0x14/+0x18` 均非零，且另有经 `0x47f54f8/0x47f5830` 与 `0x345e1bc` 的旁路返回。另找到 7 个直接父调用（3/2/2）：caller1 前写 `u16[0x4b1909e]=6`，caller2 前写 `u16[0x4b190a8]=3`，caller3 两父点见证据表。**仅 host 静态 CFG/对齐直接引用；状态字、字段和常量业务语义未证。**
- **最重要限定**：G3 命令为 `fujimod-emulator.exe boot --camera … --patch combo/patch_v51_combo_g3.toml …`，是运行时 `--patch` 注入等价字节，**不是**从模拟器或相机加载 patched `ffboot.bin`。模拟器 `--patch` 还带一块合成画布 seed（1,193,688 B），卡内没有该 seed。
- **G4 真机：未开始（BLOCKED，无真机）**。像素 format/stride、控制字真值、页可写/可执行、OSD 可见性、加载器接受 +52,322,352 B 卡、回滚均未测。
- **41 行状态分发表（docs/248，因果按 docs/249 订正）**：`0x32a0b70` 是 41 行（0..40）并行表调度器：入口 `w0&0xffff` 为行索引，读 `x24=[0x3789c10+row*8]`（记录字节表）、`x25=[0x3789a70+row*8]`（主 handler 表）、`x23=[0x3789d58+row*8]`（续 handler 表）与三张 u16 表（`0x4af3f38` w19、`0x3789bb8` 只读步长、`0x4b19068` w27）；`bl 0x3328570` 经 docs/249 订正为**空操作 `ret` stub**（`c0035fd6`，x30 已由调度器保存），按 `u8[x24+2*((w19*w26+w27)&0xffff)]` 查主 handler，续索引 `i8[+1]>0` 查 x23，否则 `-w1` 写回 `u16[0x4b19068+row*2]`。P1=`x25[27]=0x3787090`、P2=`x25[32]=0x37846a8` 为第 27/32 行主 handler 表。**仅 HOST 静态 VERIFIED 指令/表项/字节，运行时命中、业务语义与 AF 效果未证。**
- **状态字写者与转移订正（docs/249，最新）**：w19/w27 表镜像初值全 0（BSS），步长表 row27=`0xf`/row32=`0x9` 只读；有界线性扫描找到 row27 w19 19 处/w27 68 处、row32 w19 15 处/w27 22 处 `strh` 写者（非 CFG），局部 VERIFIED 写者 `0x32a6c28..0x32a6c3c`（w19=18,w0=0x1b）、`0x32a74f4..0x32a750c`（w19=14,w0=0x20）证实 w0 为表行号。记录表反推：row27 `idx=0x5d/0x7c/0xb2` → P1[17]/[21]/[27]、row32 `idx=0x31/0x4b` → P2[18]/[22]，5 个 handler 均写回 `w27[row]` 且默认 `mov w0,#2`（提示 `2` 可能是状态机默认返回码，语义未证）；实际高 w19 写者组合走 `P1[44]/P2[29]` 占位 `mov w0,#3; ret`。**因果订正**：docs/248 的「5 个父调用点 +8 命中 P1/P2」只是代码布局相邻——写 `w27=6/3` 后调 caller1/2 的分支块以无条件 `b` 跳出，紧随其后的 `+8` 函数入口是状态机 handler；二者动态衔接未证。另见 `0x3328500` 状态快照读取路径。
- **当前下一步（用户 m01671 波形主线）**：把 docs/251 的 C 方案整理为最小 AArch64 core/bridge 改动清单（46,600 B 持久面板快照来源、`dim_backdrop`/`draw_label` 跳过条件、缓存维护），在门禁满足时编译并用 host parity 先校验再考虑新模拟器 G3；AF/追焦主线仍以 `docs/249` 的 `0x3328500` 状态快照与 `mov w0,#2` 返回码消费为静态接续点。模拟器允许运行（`EMULATOR ONLY`），真机待设备与回滚条件；原 ctrl format 复核与 F3 guides 保留为备选。详见 [`docs/internal/251_WAVE_IDEMPOTENT_BACKDROP_HOST_EVAL_2026-12-29.md`](docs/internal/251_WAVE_IDEMPOTENT_BACKDROP_HOST_EVAL_2026-12-29.md) 与 [`docs/internal/249_AF_FIX1_DISPATCHER_STATE_TRANSITIONS_2026-12-29.md`](docs/internal/249_AF_FIX1_DISPATCHER_STATE_TRANSITIONS_2026-12-29.md)。
- 本轮仅做只读 host 静态扫描与文档同步，未运行新模拟器/打包器，未改固件/DAT，未触相机或真实 SD 卡。

## 2. 最新一轮 combo 探针（docs/241、242）

| 项 | 实测值 |
|---|---|
| 桥 | 468 B（117 条），SHA-256 `a5cd33f09a8cb4fc78f7ccfdfbfb561fef4f8ebddd11231195c37e3e61c70aab`；rustc 独立复现同 SHA |
| core / frame 桥 | core 7,114 B @ `0x6000000`；frame 桥 452 B @ `0x9001000`；combo 桥 @ `0x9000000` |
| 检查 | G2 静态 6 PASS/0 FAIL/2 NOT_RUN；卡级 4/0/0；verify_card 34/0/0 |
| 卡差异 | 对 stock 仅两处 4 B hook（`0x179ef78`、`0x179f0e8`）与 core/VG/frame 三段 payload；`0x1705344` 保持 stock `0x79401660` |
| G3 运行 | EXIT 0；276 s；`guest-time-limit` |
| G3 读回 | magic `0xDEADBEEF`；rc 0；enter=27；geom_zero=27；ctrl0(`0x1B000260`)=0；ctrl1(`0x1B000264`)=1；both_zero(`0x1B000268`)=0 |
| 几何/画布 | `(w,h,stride)` 与 raw 8 B 全 0；画布相对 seed 差 11650/298422 px，bbox (723,182)–(955,231)；与 observe run 画布差 47 px，原因未定 |

**读回语义的诚实边界**：ctrl1=1 证明 `ldr [0xff9a0068]` 取到非零并写入槽；combo 段无分支，ctrl0 读指令此前已执行，但 `0x260=0` 本身无法区分“写 0”与“未写/初值 0”。`both_zero=0` 与 ctrl1=1 一致，不能当独立证据；ctrl0=0 不能外推到真机 MMIO 安全。画布差异也不是“与参考逐字节一致”，更不能称真机可见。

## 3. 四级门禁（当前口径）

| 级 | 当前结论 | 证据/作用范围 |
|---|---|---|
| G1 静态 | PASS（各代已审载荷） | `VERIFIED` / host；combo 桥 117 条 0 FP/SIMD、0 重定位、9 stp↔ldp 闭合 |
| G2 打包 | PASS（候选卡静态自洽） | `VERIFIED` / host；只证明镜像声明/逐字节/区间/哈希，不证明 loader/MMU/启动 |
| G3 模拟器 | v5 core `run_g3_v5core_b` **FAIL（G3.1 未过，G3.2–G3.5 PASS，docs/253）**；此前仅 combo 单次 `--patch` 运行与更早 observe/readout 实验 | `EMULATOR ONLY`；不是从 SD 启动卡 |
| G4 真机 | 零进度 | `未测` / 真机 X-H2S |

## 4. 主机候选的沿革（不要把历史称号当现状）

| 阶段 | 文档 | ffboot SHA-256 | 说明 |
|---|---|---|---|
| v5.1 plain | docs/214、217（12-25） | `155d6d3d…c0ed8` | 当时称“唯一可交付”；308 B 桥；最小回退基线；仍无真机验证 |
| observe | docs/239（12-28） | `e2613440…8fec` | 默认口称改为 observe：396 B 恒渲染 + 几何读回；G3 有记录；EMULATOR ONLY |
| combo | docs/241、242（12-28/29） | `ec5d7436…09b3d5` | 在 observe 上加 ctrl 读回（468 B）；最新实验档；**不是真机可用** |

- **贯穿始终：没有任何一款经真机验证的可用交付。** 旧 v4、guard/counter/frame_fixed、readout、AF observer、menu 等均是各自实验；`card_out_r2` 含未声明的 AF 污染补丁，已被 docs/211 标 SUPERSEDED，禁止使用。
- readout V2（F0 独立诊断卡）G2 41/0/0、G3 出现过 37,660 px 结构化读数块；但 alpha=0、读数语义、真机可见性未证，且它与波形桥/其他载荷有地址冲突，不能当可读诊断面板或直接叠加。

## 5. 关键地址与槽位（v5 布局 / 7.30）

- 钩子：`H_vg 0x179f0e8` stock word `0xF9406A61` → `0x95E183C6`（→ `0x9000000`）；`H_frame 0x179ef78` stock `0xB940CA60` → `0x95E18822`（→ `0x9001000`）。
- core `[0x6000000,0x6001BCA)`；画布 `[0x6100000,0x62236D8)`；combo 桥 `[0x9000000,0x90001D4)`；frame 桥 `[0x9001000,0x90011C4)`。
- `0x1B000100` magic/`+4` rc；`0x1B000120` frame 槽（同 magic 复用，按地址判来源）；`0x1B000240` enter；`0x244` observe/combo 中为 geom_zero 计数（counter 档同址才是 reject，不可混读）；`0x250/252/254` w/h/stride，`0x258` raw 8 B；`0x260/264/268` ctrl0/ctrl1/both_zero。
- 其他槽位与冲突、profile 不能容纳第 4 payload 的硬约束见 docs/243 与现有 `docs/11-slot-map.md`。

## 6. 未闭合（必须继续标 `未测`）

1. 真机 pixel format `(ctrl>>16)&3`；真机 ctrl0/ctrl1 真值及 MMIO `ldr` 是否安全；
2. OSD stride / 像素排布、OpenVG→OSD 是否真的消费画布、alpha 混合；
3. 0x6000000 / 0x6100000 / 0x9000000 / 0x9002000 等段在真机的归属、可写性或可执行性；
4. 真机几何 `0x4fb6990` 的运行期值与发布者；模拟器钩子时刻恒为 0；
5. 47 像素差原因、重入计数与逐帧时序；真机可见性与绘制正确性；
6. SD Slot2 启动、loader/CRC/watchdog、+52,322,352 B 的卡是否被接受、回滚恢复；
7. 7.31 地址基线未定位（不可从 7.30 平移）；外机/社区结果只算 CITED。

## 7. 其他路线图准备度与下一步

| 路线 | 实际准备度（仅审计） |
|---|---|
| F0 机内自诊断 | 最成熟但不是可读面板：telemetry core host/静态；readout V2 已 G2/G3 出读数块 |
| F1/F9 流水线/防错 | 旧原型与分散实验构建器，尚未统一；最稳的纯离线工程交付 |
| F2 peaking | 共享 overlay core host 对拍 + 旧 284 B 桥 G1；桥仍旧画布地址、无调用者、未进卡；依赖 RGBA 是否真实取景 |
| **F3 构图辅助** | 同一 overlay core 的 AArch64 入口已 host 对拍；**无专用桥、未进卡**；不依赖实时取景像素，列下一可见功能候选 |
| F4 遮幅 | 同一 core；默认无提示，依赖调用方给 fps/快门；无桥/未进卡 |
| F5 AF、F6 波形 | 既有两条主线，不属于“其他功能” |
| F7 desqueeze | 仅旧 FujiMod host 扫描原型；X-H2S 无实现；曾 EXIT=9，高风险 |
| F8、F10–F18、F21 | 基本为设计；缺字段/寄存器/像素源或安全依据，暂不启动 |
| F19 F-Log2C | 官方 7.10 起支持；不是本项目植入成果；LUT 注入未实现 |

**唯一下一步（2026-12-29 后续，m01671 优先级）**：波形主线——隔离宿主 CPU 负载后在宿主吞吐 ≤~101 host s/guest s 条件下重跑完整 ≥8 guest s 网格，或先定位 run D 吞吐退化（268.5942 vs run C 101.0354 host s/guest s，约 2.66x）来源；因 17:58 截止本轮不执行，G3 仍 FAIL，`EMULATOR ONLY`，真机 X-H2S NOT TESTED。AF 主线有界追 `0x4940588` 写者（含 `0x49297c0+0x16dc8` 等价编码），仅 STATIC ONLY，无补丁/模拟器/真机动作。

## 8. 来源入口

- 最新：[docs/258](docs/internal/258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md)（8 s/720 s 仍撞 wall-clock-limit 与吞吐退化 2.66x）、[docs/257](docs/internal/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md)（AF Fix1 门控字段静态取证）、[docs/256](docs/internal/256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md)（订正 docs/255 的 5 s/480 s 口径）、[docs/255](docs/internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md)（§5/§6 已订正）、[docs/254](docs/internal/254_AF_FIX1_STATE_PATH_STATIC_VERIFY_2026-12-29.md)、[docs/253](docs/internal/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md)、[docs/252](docs/internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md)、[docs/246](docs/internal/246_AF_FIX1_EVENT_17D1_WRITER_CHAIN_2026-12-29.md)、[docs/245](docs/internal/245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md)、[docs/244](docs/internal/244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md)、[docs/242](docs/internal/242_COMBO_G3_EMULATOR_2026-12-29.md)、[docs/241](docs/internal/241_COMBO_PROBE_CARD_2026-12-28.md)、[docs/243](docs/internal/243_FULL_AUDIT_AND_NEXT_CANDIDATE_2026-12-29.md)
- 前史：[docs/239](docs/internal/239_OBSERVE_BRIDGE_2026-12-25.md)、[docs/236](docs/internal/236_GEOMETRY_PUBLISHER_STATIC_2026-12-28.md)、[docs/219](docs/internal/219_DAILY_INDEX_2026-12-25.md)、[docs/214](docs/internal/214_CARD_V51_PREP_2026-12-25.md)（如仓库收录）
- 公开整理版：`docs/01-overview.md` → `docs/02-progress.md` → `docs/03-architecture.md` → `docs/04-roadmap.md`
- **历史状态**：本文件 2026-12-25 版可在 git 历史查看；本文已按 2026-12-29 的只读审计与最新证据替换，不再保留旧的“默认交付/可上机”措辞。
