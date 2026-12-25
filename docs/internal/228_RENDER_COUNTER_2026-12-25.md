# 228 · 波形桥「渲染计数 / 拒绝计数」（geom+counter，404 B）

- 日期：2026-12-25
- 作用域：**host / 静态字节变换 + capstone 逐指令审计 + 主机侧字节解释模拟**（`VERIFIED / host`）。
- **未跑模拟器、未上真机**：凡「运行期会怎样」一律 **`未测 / EMULATOR ONLY 未执行`**；真机 `L1 = 0`。
- 依据：槽位规范 `E:/AIWorkspace/github/xh2s-inject/docs/11-slot-map.md` §3（`0x1B000240` 起 32 B 归波形线：`+0` 渲染计数 / `+4` 拒绝计数 / 其余预留）与 §4（magic 与计数分开）；基线 `docs/223`（几何守卫 364 B，sha `944bdcc1…`）；动机 `docs/221` §3.2、`docs/226`（重入那次把 3.70% 残差归错因：只有 magic 无法回答"跑了 1 次还是 15 次"）。
- 新增文件（全部只在 `E:/AIWorkspace/cache/tmp/wave_bridge/card_v51/` 下）：
  `mk_counter_bridge.py`（生成器 + G1 十二项断言）、`bridge_v5_geom_counter.bin`（**404 B** 新桥）、`counter_disasm.txt`（103 行逐条对照）、
  `sim_counter.py`（主机字节解释模拟）、`check_counter_card.py`、`profile_v5_counter.json`、`stage_counter/`、`card_out_v51_counter/`、
  `gates/g1_counter_out.txt`、`gates/g2_geom_counter_out.txt`、`gates/check_placement_geom_counter_out.txt`、
  `gates/counter_sim.txt`、`gates/counter_card_diff.txt`、`gates/build_counter_out.txt`。
- 改动文件：**只** `card_v51/build_v51.py`（新增第 4 档 `geom_counter` + `guard_enabled` 对应键 + `--vg-bridge` 帮助文字；`plain`/`guard`/`geom` 三档行为一字未动）。
- 未改动：`card_v51/mk_geom_guard_bridge.py`、`bridge_v5_geomguard.bin`（sha 仍 `944bdcc1…`）、`sim_geom_guard.py`、`card_v5/*`、`card_out_v51_plain/`、`card_out_v51_guard/`、`card_out_v51_guard_geom/`、仓库 `github/xh2s-inject`、`CONTINUOUS_TASKS.md`、任何 git。

## 0. 一句话

以几何守卫桥（364 B）为基线生成新变体 **`geom+counter`**：**`bridge_v5_geom_counter.bin` = 404 B（101 条）**，sha256 `0037d9014480b8688ad03db3d54c96a594c8c1cfc4621cc5ee76f15e2859a20c`；在守卫通过之后、第一段 cache 维护之前插入 **5 条** `++[0x1B000240]`（渲染计数，32 位自然回绕），在 reject 块内、`b restore` 之前插入 **5 条** `++[0x1B000244]`（拒绝计数）；原 68 条体指令**逐字不变**（相对 plain 整体 `+0x34`、相对 geom 整体 `+0x14`），`ret` 由 `0x150` → **`0x164`**；G1 **12/12 PASS**、主机 5 组向量 **PASS**、G2 **`PASS=33 FAIL=0 SKIP=0`**、`check_placement` **3/0**；与 plain 卡差异 21 个 run **全部落在桥声明区间 `[0x9000000, 0x9000194)` 内**。新卡 `card_out_v51_counter/` 仅作离线候选，**未上机、未跑模拟器**。

## 1. 计数设计（地址 / 宽度 / 语义 / 回绕）

| 槽 | 地址 | 宽度/写宽度 | 写者（本桥） | 语义 | 证据 |
|---|---|---|---|---|---|
| 渲染计数 | **`0x1B000240`** | 4 B / `str w`（32-bit，4 字节对齐） | 守卫**通过**路径 0x044..0x054 | 本 boot 内「通过几何守卫、进入渲染路径」的**累计次数** | `VERIFIED / host`（字节 + G1.11/G1.12 + 主机向量）；**运行期 `未测`** |
| 拒绝计数 | **`0x1B000244`** | 4 B / `str w` | 守卫**拒绝**路径 0x17c..0x18c | 本 boot 内「被几何守卫拒绝」的**累计次数** | 同上 |

- **位置合法性（按 `11-slot-map.md` §3）**：`0x1B000240` 起 32 B 已划给波形线（`+0x00` 渲染计数、`+0x04` 拒绝计数、`+0x08`.. 预留「上次耗时」）。本桥**只**写 `+0x00` 与 `+0x04`，`0x1B000248..0x1B00025F` 24 B 一个字节都不碰；不与 `0x1B000100/104`（magic/rc）、`0x1B000120..0x140`（frame 桥）、`0x1B000180..0x1A4`（HUD）重叠。
- **每条指令形状**（5 条一组，见 §2 机器字）：
  `movz x9,#lo` + `movk x9,#0x1b00,lsl#16` → 地址；`ldr wR,[x9]`；`add wR,wR,#1`（**S=0，不写标志、不饱和**）；`str wR,[x9]`。渲染侧用 `w10`，拒绝侧用 `w11`；地址暂存统一用 `x9`。三者均已被 `stp` 保存、`ldp` 恢复 ⇒ 不改原厂任何可见状态；**不写 `x1`、不写 `x19`**（G1.9 / G1.11）。
- **计数语义边界（必须照这个读）**：
  - 渲染计数 = **进入渲染路径的次数**（自增发生在 3 段 cache 维护、`blr core`、publish、magic 写之前）。若 `wave_render_rgba` 随后返回 rc≠0（0/1/2/3）甚至中途异常，这次**仍计入**；「最近一次是否成功」看 `0x1B000104`（rc ∈ {0,1,2,3}）或 core 结果，不看计数。
  - 拒绝计数 = 几何守卫判定 `(w,h) ≠ (1062,281)` 的次数；每次拒绝同时仍写 `0x1B000104 = 0xFFFFFFFF`、复原 `x1=[x19,#0xd0]`、`b` 到恢复块（原 geom 拒绝行为逐字保留）。
- **回绕**：`add wR,wR,#1` 是 32 位模加，**自然回绕**：`0xFFFFFFFF → 0x00000000`，无饱和、无进位到相邻槽（`str w` 只写 4 B）。**期望回绕周期 = 2³² = 4,294,967,296 次**：即便按 1,000 次/秒不间断调用也要 49.7 天，按 10,000 次/秒也要 4.97 天 —— 对一块单次开机测试的卡**实际不可能到达**，故不为此加饱和分支（省 2 条/8 B，也避免"卡在 0xFFFFFFFF"反而丢掉"超过 4G 次"以外的信息）。
- **回绕后如何判读**：
  1. 两次 dump 之间一律用**模 2³² 差值**：`Δ = (c2 − c1) mod 2³²`，不要用 `c2 − c1` 的有符号结果。
  2. 若 `c2 < c1` 且**没有重启**（magic/其他槽仍在、HUD 持续在写）⇒ 唯一解释是**恰好回绕过**；按 1 的公式还原 Δ（4 GB 次量级）。
  3. 若计数器回到 0/小值且**伴随重启**（BSS 重新清零）⇒ 不是回绕，是重新计数；跨重启比较无意义。**未测项**：BSS 冷启是否确为全零（见 §7）。

**计数与 magic 的分工（本题核心）**

| 槽 | 回答的问题 | 局限 |
|---|---|---|
| `0x1B000100` magic `0xDEADBEEF` | 「**执行过**吗」（粗判：至少进入过一次 render 路径） | 只知有/无；被 AF 线等同址写者覆盖后失真；**不能回答 1 次还是 15 次** |
| `0x1B000104` | 最近一次调用：rc（成功路径）或 `0xFFFFFFFF`（被拒） | 只反映**最近一次** |
| `0x1B000240` 渲染计数 | 「**渲染路径进了几次**」（累计，单调 +1，模 2³²） | 不区分 success/rc；跨重启清零 |
| `0x1B000244` 拒绝计数 | 「**被几何守卫拒了几次**」（累计） | 同上 |

判读组合（同一次 dump）：`render=0, reject=0` → 本 boot 桥从未被调用（或刚清零）；`render>0, reject=0` → 每次都渲染；`render=0, reject>0` → 门一直拒（如模拟器里 `0x4fb6990` 为 `(0,0)` 时，见 `docs/223 §7`）；`render=N, reject=M` → 总调用 `N+M` 次，其中 N 次进渲染、M 次被拒。magic 仍是"整链是否执行"的粗锚点，但**次数量级的问题只由计数回答**。

## 2. 插入点与逐条新指令（表）

**布局（geom 364 B → counter 404 B；`+0x14` 插在守卫后，reject 块 `+0x14` 后移并加长 20 B）**

| 段 | 新地址 | 条数 | 与 geom 关系 |
|---|---|---|---|
| 9×`stp` 保存 | `0x000..0x020` | 9 | 逐字节相同 |
| 几何守卫 | `0x024..0x040` | 8 | 同模式；仅两条 `b.ne` 重编码（目标 `0x154→0x168`） |
| **渲染计数（新）** | **`0x044..0x054`** | **5** | 新增（`+0x14` 即由此来） |
| 原体 68 条（含恢复块 + `ret`） | `0x058..0x164` | 68 | `geom[0x044:0x154]` 整移 `+0x14`；**与 `plain[0x024:0x134]` 逐字节相同** |
| ↳ 恢复块 9×`ldp` / `ret` | `0x140..0x160` / **`0x164`** | 9 / 1 | geom 为 `0x12c..0x14c` / `0x150` |
| 拒绝块（前 5 条 + `b` 来自 geom） | `0x168..0x178` | 5 | 与 `geom[0x154:0x168]` 逐字节相同 |
| **拒绝计数（新）** | **`0x17c..0x18c`** | **5** | 新增，插在 `str w10,[x9]` 与 `b restore` 之间 |
| `b restore` | `0x190` | 1 | geom 的 `b` 从第 6 条挪到第 11 条；目标 `0x140` |
| 合计 | `0x000..0x190` | **101** | **404 B = 0x194**，`e_entry` 仍 `0x09000000` |

**新增 10 条（全部由 `mk_counter_bridge.py` 编码，机器字 = 产物字节，capstone 5.0.7 已逐条回读）**

| off | 机器字 | 指令（capstone） | 语义 | 组 |
|---|---|---|---|---|
| `0x044` | `d2804809` | `mov x9, #0x240`（movz） | x9 = 0x240（高位清零） | 渲染计数 |
| `0x048` | `f2a36009` | `movk x9, #0x1b00, lsl #16` | x9 = **`0x1B000240`** | 渲染计数 |
| `0x04c` | `b940012a` | `ldr w10, [x9]` | w10 = u32 计数（32-bit load） | 渲染计数 |
| `0x050` | `1100054a` | `add w10, w10, #1` | w10 += 1（mod 2³²，S=0） | 渲染计数 |
| `0x054` | `b900012a` | `str w10, [x9]` | 写回，只动 4 B | 渲染计数 |
| `0x17c` | `d2804889` | `mov x9, #0x244`（movz） | x9 原为 `0x1B000104`，movz 清零后重设 | 拒绝计数 |
| `0x180` | `f2a36009` | `movk x9, #0x1b00, lsl #16` | x9 = **`0x1B000244`** | 拒绝计数 |
| `0x184` | `b940012b` | `ldr w11, [x9]` | w11 = u32 计数 | 拒绝计数 |
| `0x188` | `1100056b` | `add w11, w11, #1` | w11 += 1（mod 2³²） | 拒绝计数 |
| `0x18c` | `b900012b` | `str w11, [x9]` | 写回 | 拒绝计数 |

**原有但重编码/移位的 3 个机器字**

| off（新） | geom off | geom 字 | 新字 | 说明 |
|---|---|---|---|---|
| `0x038` | `0x038` | `540008e1`（`b.ne #0x154`） | **`54000981`**（`b.ne #0x168`） | 宽 ≠ 1062 → 新 reject；imm19=76 |
| `0x040` | `0x040` | `540008a1`（`b.ne #0x154`） | **`54000941`**（`b.ne #0x168`） | 高 ≠ 281 → 新 reject；imm19=74 |
| `0x190` | `0x168` | `17fffff1`（`b #0x12c`） | **`17ffffec`**（`b #0x140`） | reject → 新恢复块；imm26=−20 |

**全部 7 条 PC 相对指令（G1.4，目标均 4 对齐且 ∈ `[0, 0x194)`）**

| off | 指令 | 目标 | 说明 |
|---|---|---|---|
| `0x038` | `b.ne` | `0x168`（reject） | 宽守卫失败 |
| `0x040` | `b.ne` | `0x168`（reject） | 高守卫失败 |
| `0x074` | `b.lo` | `0x068` | 画布 clear 循环（旧 `0x040→0x034`，同移不变） |
| `0x098` | `b.lo` | `0x08c` | scratch clear 循环（旧 `0x064→0x058`） |
| `0x0bc` | `b.lo` | `0x0b0` | core I-cache 循环（旧 `0x088→0x07c`） |
| `0x130` | `b.lo` | `0x124` | publish 循环（旧 `0x0fc→0x0f0`） |
| `0x190` | `b` | `0x140`（恢复块） | reject 末条 |

**插入点论证（G1.12）**

- **渲染计数**：守卫最后一条是 `0x040 b.ne reject`；通过时跌落到 `0x044`，正好是 **5 条计数**，`0x058` 起才是原体首条 `mov x10,#0`（旧 `0x024`）；原体第一段 cache 维护 `dc cvac,x10` 在 **`0x068`**（旧 `0x034`），计数在它之前。此时 `x9/x10` 本来就是守卫/原体的暂存（旧体 `0x024/0x028` 立刻重写 `x10`，`0x02c/0x030` 重写 `x9`），且两者都被 `stp x9,x10`（`0x010`）保存、`ldp x9,x10`（`0x150`）恢复 ⇒ 不污染原厂可见状态。
- **拒绝计数**：在 reject 块内 `0x178 str w10,[x9]` 之后、`b 0x140` 之前；执行序为 `0x038/0x040 → 0x168 ldr x1 → 0x16c/0x170 x9=0x1B000104 → 0x174 w10=-1 → 0x178 str → 0x17c..0x18c 拒绝计数 → 0x190 b → 0x140..0x160 ldp×9 → 0x164 ret`。用 `w11` 是因 `w10` 刚承担 `0xFFFFFFFF`，且 `x11` 在 `0x014 stp x11,x12` 保存清单里、`0x14c ldp x11,x12` 恢复。
- **⚠ 地址顺序 vs 执行顺序**：沿用 geom 的「reject 追加在 `ret` 之后」布局，静态地址上 `ret`（`0x164`）在 reject 块（`0x168` 起）**之前**；任务书的"拒绝路径的计数在 `ret` 之前"按**执行顺序**满足（`0x17c..0x18c` 在 `0x190 b → 0x140 ldp… → 0x164 ret` 之前，G1.12 用动态轨迹断言），不是静态地址先后。这不影响语义：进入 reject 只能由守卫两条 `b.ne` 跳入（G1.6）。

## 3. G1 十二项结果（`mk_counter_bridge.py`，`VERIFIED / host`）

命令：`python -B mk_counter_bridge.py`（`--selftest` 只打印不落盘；落盘版同断言后再写文件）。日志：`gates/g1_counter_out.txt`。注：`docs/223` 曾把主机模拟编为 G1.11；本轮按任务书重新编号 —— **G1.11 = 计数指令 W-only 且不触碰 x1/x19，G1.12 = 插入点**，主机模拟移到 §5。

| # | 项 | 结果 | 取证（产物字节 / capstone） |
|---|---|---|---|
| G1.1 | 长度/sha/指令数 | **PASS** | `len=404`，`insns=101` = 9 save + 8 guard + 5 rcnt + 68 body + 11 reject；`len*4==404`；sha16 `0037d9014480b868` |
| G1.2 | 0 FP/SIMD | **PASS** | 位 `[28:25]==1111` 命中 0 条；助记符 `f*` 0 条 |
| G1.3 | 0 重定位 / 0 字面量池 | **PASS** | 无 `.rela`（裸 blob）；`ldr/ldp/prfm/ldur` 无 `[` 形式 0 条；PC 相对恰 7 条（4 旧 `b.lo` + 2 守卫 `b.ne` + 1 `b`） |
| G1.4 | 所有分支目标落在桥内 | **PASS** | 7/7：`0x038→0x168`、`0x040→0x168`、`0x074→0x068`、`0x098→0x08c`、`0x0bc→0x0b0`、`0x130→0x124`、`0x190→0x140`，均 4 对齐、∈`[0,404)` |
| G1.5 | 寄存器保存/恢复闭合 | **PASS** | 9 `stp` @`0x000..0x020` 与 9 `ldp` @`0x140..0x160` 逆序一一对应；保存集 `x0,x2..x17,x30`（18 个，**x1 不在内**）；`sp` 净 0 |
| G1.6 | 控制流：所有路径止于 `ret`；reject 只从守卫进 | **PASS** | 101/101 可达；唯一 `ret` @`0x164`；写 `x30` 的指令 0 条；reject `0x168` 入边恰为 `{0x038, 0x040}`；无意外跌落（`0x164` 是 `ret`，`0x168` 只能被跳入）；reject 末条 `b 0x140` |
| G1.7 | 原体 68 条逐字相同（整移量重算） | **PASS** | `out[0x058:0x168] == plain[0x024:0x134] == geom[0x044:0x154]`（原字逐字节 272 B）；相对 plain 位移 **`+0x34`**、相对 geom **`+0x14`**；达 plain 增 24 条 / 96 B（guard 8 + rcnt 5 + reject +11） |
| G1.8 | 守卫/计数/拒绝常量（原字 + capstone 文本） | **PASS** | 守卫 `x9=0x4FB6990`（`d28d3209`/`f2a09f69`）、`ldrh w10,[x9]`=`7940012a`、`ldrh w11,[x9,#2]`=`7940052b`、`cmp w10,#0x426`=`7110995f`、`cmp w11,#0x119`=`7104657f`、`b.ne`=`54000981`/`54000941`；渲染计数 `x9=0x1B000240`，字 `d2804809 f2a36009 b940012a 1100054a b900012a`；reject `ldr x1,[x19,#0xd0]`=`0xF9406A61`（= stock `0x179f0e8` = geom 同字）前 5 字与 `geom[0x154:0x168]` 逐字节同；`slot=0x1B000104`、值 `0xFFFFFFFF`；拒绝计数 `x9=0x1B000244`，字 `d2804889 f2a36009 b940012b 1100056b b900012b` |
| G1.9 | `x19` 全程不写；写 `x1` 仅 4 处已知点 | **PASS** | 写 `x19`：无。写 `x1`：`0x0d0 mov x1,#0x426`（原体硬编码宽，保留）、`0x138 mov x1,#0` + `0x13c movk x1,#0x610,lsl#16`（收尾重建画布源）、`0x168 ldr x1,[x19,#0xd0]`（reject） |
| G1.10 | 布局：保存 → 守卫 → 渲染计数 → 原体 | **PASS** | `0x000..0x020` 9 `stp`；守卫 8 @`0x024..0x040`；rcnt 5 @`0x044..0x054`；原体首条 `0x058 mov x10,#0`（= plain `0x024`，助记符/操作数一致） |
| **G1.11** | **计数三条指令只用 `w` 寄存器、不触碰 `x1/x19`** | **PASS** | 渲染 `b940012a 1100054a b900012a`、拒绝 `b940012b 1100056b b900012b`：`ldr/str` 为 **W 形式**（`0xB94`/`0xB90`，非 X 形式 `0xF94`/`0xF90`）；`add` 为 **W 立即数、imm12=1、S=0**（`0x110`，非 `adds`，模 2³² 自然回绕、无饱和）；`rt/rd ∈ {10,11}`（≠1、≠19），基址 `rn=9`；10 条新指令写集合仅 `{x9, w10, w11}` |
| **G1.12** | **插入点：渲染计数在守卫通过之后、首段 cache 维护之前；拒绝计数在 reject 块内、`ret`（执行序）之前** | **PASS** | `RC_AT=0x044==GUARD_AT+8*4`，`BODY_AT=0x058==RC_AT+5*4`；首个 `dc/ic` 在 **`0x068`**（晚于计数）；通过轨迹 `0x024,028,02c,030,034,038,03c,040,044,048,04c,050,054` → 下一步 `0x058`；拒绝轨迹 `0x038,168,16c,170,174,178,17c,180,184,188,18c,190(b),140..160(ldp×9),164(ret)`：拒绝计数 5 条全在 reject 块内、在 `0x178` 之后、`0x190 b` / `0x140` 恢复 / `0x164 ret` 之前；两计数地址 `0x1B000240`/`0x1B000244` 不在 `{0x1B000100, 0x1B000104}` 且 ∈ `[0x1B000240, 0x1B000260)` |

`G1 SUMMARY: 12/12 PASS`（`gates/g1_counter_out.txt`）。

## 4. G2 结果（新卡 `card_out_v51_counter/`）

- 打包：`python -B build_v51.py --vg-bridge geom_counter` → `rc=0`，`MODE=geom_counter`，`PACK_EXIT=0`，`STATIC_OK=True`；7 项静态自检 C1..C7 全 `PASS`（C1 相对 stock 恰 2 条×4 B 钩子差异；C2 core 7114 B 逐字节；C3 vg 桥 404 B = 源文件；**C3b `0x9000000+404=0x9000194 ≤ 0x9001000`，余量 3,692 B**；C4 frame 452 B；C5 钩子字；C6 marble 自洽；C7 追加区非零只落 3 个 payload 内）。
- `verify_v51.py --profile-json profile_v5_counter.json` → **`PASS=33 FAIL=0 SKIP=0`，`RESULT: PASS`，rc=0**（与 plain/guard/geom 同数，不降）。
- `check_placement.py` → 3 payload，`PASS 3，FAIL 0`，rc=0（`gates/check_placement_geom_counter_out.txt`）。
- 独立比对（`check_counter_card.py` → `gates/counter_card_diff.txt`）：
  - counter 卡 `0x9000000..0x9000194` 与源文件逐字节相同；`0x9000194..0x9001000` 全零；`0x90011c4..` 全零；core 7114 B 与 frame 452 B 与 plain 卡逐字节相同；stock 区（钩子前）与 plain 逐字节相同。
  - **counter vs plain 差异 21 个 run：首 `0x9000024`、末 `0x9000194`，全部 ∈ 桥声明区间 `[0x9000000, 0x9000194)`**；`0x9000000..0x9000024` 的 9 条 `stp` 逐字节相同。
  - counter vs geom 差异 23 个 run，全部 ∈ `[0x9000024, 0x9000194)`；counter vs stock 差异恰 2 个 4 B run：`0x179ef78..0x179ef7c`、`0x179f0e8..0x179f0ec`。
  - shipped 桥原字复核：守卫与 geom 仅 `0x038/0x040` 两字不同（`54000981`/`54000941`）；rcnt/rjcnt 10 字与设计一致；body 68 字三桥同；reject 前 5 字与 geom 同；末字 `0x17ffffec`；`ret`=`d65f03c0`。
  - `ram-patches.json`：`words` 与 payload 地址/文件名与 plain 相同，仅 `wave_vg_bridge.bin` 的 sha 一行不同。
- 现有卡未被覆盖（round 后复核）：`card_out_v51_plain/ffboot.bin` `155d6d3d…`、`card_out_v51_guard/ffboot.bin` `925532a1…`、`card_out_v51_guard_geom/ffboot.bin` `624ad06d…`，与 `docs/223` 记录一致。

`gates/g2_geom_counter_out.txt` 末尾 5 行：

```
[PASS] ffboot.bin 整体 sha256 :: 942b57b1f34a411a7144f5e3c2af08ba039ff9582c01722efa04128e15046131  (150999492 B) <VERIFIED / host (静态字节)>
[PASS] marble_init.bin 整体 sha256 :: a15e1a7a5aeba2e75779edecb77a461dc2bedde310ccc92fef9440d275e55e62  (141824 B) <VERIFIED / host (静态字节)>
------------------------------------------------------------------------------
PASS=33  FAIL=0  SKIP=0
RESULT: PASS
```

## 5. 主机向量模拟结果（`sim_counter.py`，解产物字节，不是模拟器）

**作用域**：小解释器只解码 `bridge_v5_geom_counter.bin` 里实际存储的守卫 8 条 + 渲染计数 5 条 + reject 11 条机器字，在 mock 内存上按 AArch64 语义执行（`{0x4FB6990: w, 0x4FB6992: h, x19+0xd0: 0x27808000, 0x1B000104, 0x1B000240, 0x1B000244}`），到 `0x058`（首条原体指令）判 RENDER、到 `0x140`（恢复块）判 REJECT；**不执行原体**，不证明真机几何、不证明桥外行为。每组用独立内存，组内多次调用共享同一份内存以模拟累计。`SIM SUMMARY: PASS`（`gates/counter_sim.txt`）。

| 组 | 调用序列 (w,h) | 期望 | 实际观测（产物字节） | 判定 |
|---|---|---|---|---|
| **V1** | `(1062,281)` ×3 | 渲染计数 3、拒绝计数 0；每次只写 `0x1B000240`，`x1` 未动 | 3 次 `RENDER`；`render=3 reject=0 slot[0x1B000104]=0x00000000` | **PASS** |
| **V2** | `(1062,1062)` ×2 | 拒绝计数 2、渲染计数不变（0）；每次写 `0x1B000104=0xFFFFFFFF` + `0x1B000244`，`x1=0x27808000` | 2 次 `REJECT`；`render=0 reject=2 slot=0xFFFFFFFF` | **PASS** |
| **V3** | `(1062,281)` 后 `(1062,282)` | **两计数都动**：渲染 1、拒绝 1；`slot=0xFFFFFFFF` | `RENDER, REJECT`；`render=1 reject=1 slot=0xFFFFFFFF` | **PASS** |
| **V4** | `(1062,282),(1063,281),(281,1062),(0,0),(65535,65535)` 后 `(1062,281)` | 仅精确 `(1062,281)` 才渲染：拒绝 5、渲染 1 | 5×`REJECT` + 1×`RENDER`；`render=1 reject=5 slot[0x1B000104]=0xFFFFFFFF`（最后一次拒绝） | **PASS** |
| **V5** | 两计数预置 `0xFFFFFFFF`，序列 `(1062,281),(1062,280),(1062,281)` | 32 位回绕：`0xFFFFFFFF→0`，再 +1；渲染 1、拒绝 0 | 第 1 次后 `render→0 / reject=0xFFFFFFFF`（未动）；第 2 次后 `reject=0xFFFFFFFF→0`；第 3 次后 `render=1`；终值 `render=1 reject=0` | **PASS** |

V5 证实「自然回绕、无饱和、不串槽」：两槽各自模 2³²，单槽回绕不影响另一槽。

## 6. 新旧桥对照（大小 / sha / ret 偏移）

| 对象 | 大小 | 指令数 | sha256 | `ret` 偏移 | 说明 |
|---|---|---|---|---|---|
| plain `card_v5/bridge_v5.bin` | 308 B | 77 | `88bc1a1244af9d7703a8b36df6c7edea35085ccbd775ef11e303f4b945aae5d1` | `0x130` | 交付卡用；未动 |
| guard `g3_184/bridge_v5_guard.bin` | 336 B | 84 | `cc7d9198f617f37505fa19009e4f2d2f7f657c6a4a8b51b248efb9efb960c51d` | —（另案） | 未动 |
| geom `card_v51/bridge_v5_geomguard.bin` | 364 B | 91 | `944bdcc13487ee57d71e2930cbc8c26e50015f5d22cf8ba56d87ba9b8e667cde` | `0x150` | 基线；未动 |
| **counter `card_v51/bridge_v5_geom_counter.bin`** | **404 B** | **101** | **`0037d9014480b8688ad03db3d54c96a594c8c1cfc4621cc5ee76f15e2859a20c`** | **`0x164`** | 本轮新桥；`e_entry` 仍 `0x09000000`；恢复块 `0x140..0x160`；reject `0x168..0x190` |

| 新卡文件（`card_v51/card_out_v51_counter/`） | 大小 | sha256 |
|---|---|---|
| `ffboot.bin` | 150,999,492 B | `942b57b1f34a411a7144f5e3c2af08ba039ff9582c01722efa04128e15046131` |
| `marble_init.bin` | 141,824 B | `a15e1a7a5aeba2e75779edecb77a461dc2bedde310ccc92fef9440d275e55e62` |
| `FWUP0027.DAT` | 110,302,568 B | `87c566c1ff6343e4c7463a4ef968183f41d1f24cc63d610433d3a387b13f731b`（与 plain/guard/geom 同 sha） |

参照（未动）：plain 卡 ffboot `155d6d3d…0ed8`；guard 卡 `925532a1…5cd41`；geom 卡 `624ad06d…3404`。

## 7. 未测项

**未测（一律 `未测 / EMULATOR ONLY 未执行`）**：本轮**没跑模拟器、没上真机**，所以以下全部无运行期证据：
`0x1B000240` / `0x1B000244` 在真机或模拟器上是否**已映射、可读写**；冷启时初值是否为 0；每次调用是否真的按 §5 的语义自增；guard 通过/拒绝在真实 `0x4fb6990` 值下是否按预期发生；计数写入是否被 dump 工具如实读到（D-cache 一致性）；对原厂 UI 的影响与耗时。

**第一次上机/上模拟器时必须先看的一个 dump**：

| # | 地址/长度 | 期望 | 判读 |
|---|---|---|---|
| 1 | `0x1B000240:8`（跑若干帧前后各 dump 一次） | 前 4 B（`0x240`）= 渲染次数、后 4 B（`0x244`）= 拒绝次数；两值单调不减（未回绕时）；`Δrender + Δreject` ≈ 期间调用次数 | 若**全零**：要么未被调用，要么 `0x240` 不在 BSS/被清零；若**非零乱值且不变**：槽未初始化或写被丢弃（同页映射/权限），此时先做"预置 0 → 跑 1 次 → 读回"的对照 |
| 2 | `0x1B000100:8` | `+0=efbeadde`；`+4 ∈ {0,1,2,3}`（最近一次渲染）或 `ffffffff`（最近一次被拒） | 与 #1 联读：`render=0` 且 `+4=ffffffff` ⇒ 一直在拒（如模拟器里 `0x4fb6990=(0,0)`，见 `docs/223 §7`）；`render>0` 且 `+4=ffffffff` ⇒ 最近一次被拒但此前渲染过 |

**风险与保留（未见原桥功能性缺陷，但以下是本轮新引入/暴露、需主 agent 知道的点）**：

1. **计数槽地址是新的、未在设备上观测过**：`0x1B000240/244` 与已实测可写的 `0x1B000100/104/120…/180..1A4` 同在 `0x1B000000..0x1B000FFF` 这一 4 KiB 页内，同页映射 ⇒ 可用性为 `INFERRED`，非 `VERIFIED-RUN`；仍写不进去时表现为计数不动，不影响守卫/渲染本身（计数只是旁路 `str w`）。
2. **初值假设**：计数语义按「冷启 BSS 为 0」写；`0x4fb6990` 在 stock 里是 6 B 全零（`docs/223 §2.1`），但 `0x1B000240/244` 的冷启初值未单独取证。若首帧 dump 非零，按 §1 的**模 2³² 差值**判读即可，不必改桥。
3. **渲染计数 ≠ 成功帧数**：自增在 `blr core` 之前；`rc≠0` 仍计入。要"成功次数"需另在写 rc 后加计数（本轮未做，会再动原体，任务书未要求）。
4. **manifest 槽位声明未做**：`11-slot-map.md` §4.5 要求 manifest 声明 `(addr,len,perm,width,writer,magic)`；本卡 `ram-patches.json` 仍只声明镜像 payload（3 条），计数槽是运行期 BSS、不在镜像内，**G2 不校验槽位归属**（G2 只证明镜像相对 stock 的差异范围、payload 落点与 profile 一致）。是否给 packer/manifest 增字段属另一件事，本轮未改 packer 格式，避免动到 plain/guard/geom 三卡。
5. **reject 块地址在 `ret` 之后**（沿用 geom 布局）：任务书"拒绝路径计数在 `ret` 之前"按执行顺序满足（G1.12 动态轨迹）；若要求静态地址也在 `ret` 前，需重排整个尾块，属布局变更，本轮不做。
6. **原桥（plain/guard/geom）未发现新的功能性缺陷**：`mk_geom_guard_bridge.py`、`bridge_v5_geomguard.bin` 均未改；唯一顺带修的是 `build_v51.py` 的 `guard_enabled` 字典需为新档补键（否则 `KeyError`），已补 `"geom_counter": True`，旧三档取值不变。另：`docs/223` 已记录的「reject 不清 magic」在本轮由计数 + `+4==0xFFFFFFFF` 标记消歧（magic 仍是粗锚点，见 §1 分工表）。

**未证假设**：`0x1B000240/244` 所在页可写（同页推断）；冷启初值为 0；同一次 boot 内计数不被固件其他地方复用该地址（按 `11-slot-map.md` §3 分配，当前无其他写者登记）。
