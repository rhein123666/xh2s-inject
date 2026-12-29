# 241 · combo 档：一张卡一次拿全（observe + Step 2 control 字 dump）

> **2026-12-29 状态订正（docs/242）**：本文记录的是 2026-12-28 当日状态。此后 rustc 已复现 468 B 同一 SHA；已打包 `combo/card_out_v51_combo/`；G2 静态 6/0/2 与卡级 4/0/0（verify_card 34/0/0）通过；G3 模拟器已执行一次并读回 ctrl0=0、ctrl1=1，但仍为 **EMULATOR ONLY，真机未测**。下文「rustc 编译、SD 卡打包、卡级 G2、G3 均 NOT_RUN / 卡目录不存在」等句子保留为历史，不再代表当前状态；详见 `docs/242_COMBO_G3_EMULATOR_2026-12-29.md`。

- 日期：2026-12-28
- 作用域：**`host / 静态离线 STATIC`**（桥字节变换 + capstone G1 + G2 静态校验）；`CARD` 打包/G3 模拟器/真机 `DEV` **全部 NOT_RUN**，本文不构成「真机已可见波形」的表述。
- 设计依据：`CONTINUOUS_TASKS.md` 17:1x、`docs/239`（observe 396 B）、`docs/11-slot-map.md` §6（预留 `0x1B000260..0x26B` + magic 复用风险）、`docs/115`（`0xff990060`/`0xff9a0068` 与 `0x5de38` 备选）、`docs/237`（`vgImageSubData` 越读风险）。
- 证据分级（7 级，沿用 `docs/110` §分级 + `docs/116`）：`VERIFIED`＝亲读静态字节/反汇编/验收输出；`VERIFIED-RUN`＝本机运行实测（含 host 脚本与模拟器）；`CODE`＝指令/源码语义；`CITED`＝他人/上游真机记载；`INFERRED`＝静态推断；`未测`＝无证据；`已证伪`＝被后续证据推翻。作用域标签：`host` / `host-run` / `CARD` / `emu` / `DEV`；`EMULATOR ONLY` 单列。

---

## 0. 一句话结论

combo 档桥 **468 B / 117 条**，在 observe 396 B（99 条）基础上插入 18 条 COMBO 指令，`ldr w` 读 `0xff990060→0x1B000260`、`0xff9a0068→0x1B000264`，并在两值均为 0 时 `0x1B000268++`；恒渲染体 68 条逐字节不变。G1 独立 capstone **16/16 PASS**（`VERIFIED` / `host`），G2 静态 **6 PASS / 0 FAIL / 2 NOT_RUN**（`VERIFIED-RUN` / `host`）。**rustc 编译与 SD 卡打包本轮 BLOCKED**（模拟器由另一条线持有且提交余量 < 10,000,000 KB），真机全程 `未测`。

| 产物 | 值 | 证据 |
|---|---|---|
| `combo/bridge_v5_combo.bin` | **468 B**，sha256 `a5cd33f09a8cb4fc78f7ccfdfbfb561fef4f8ebddd11231195c37e3e61c70aab` | `VERIFIED` / `host` |
| `combo/combo_bridge.rs` + `link_combo.ld` | Rust `global_asm!` 源；与 bin **117/117 条**一致（`check_rs_vs_bin.py`） | `VERIFIED` / `host` |
| `combo/profile_v5_combo.json` | `hframe-gate-profile/v1`，`vg_bridge.size=468` + `combo_slots` 声明 | `VERIFIED-RUN` / `host` |
| `combo/card_out_v51_combo/` | **不存在，NOT_RUN**（打包门未开） | `未测` / `CARD` |

---

## 1. 指令级设计（396 → 468 B，+72 B / +18 条）

布局（`VA base 0x09000000`，整体 4 B 对齐）：

| 偏移 | 条数 | 内容 | 证据 |
|---|---|---|---|
| `0x000..0x020` | 9 | 序言 `stp`，与 plain/observe 逐字相同 | `VERIFIED` / `host` |
| `0x024..0x078` | 22 | OBS 段，与 `docs/239` observe 396 B **逐字节相同** | `VERIFIED` / `host` |
| `0x07C..0x0C0` | **18** | **COMBO 新段**（线性、0 分支），见下表 | `VERIFIED` / `host` |
| `0x0C4..0x1D0` | 68 | 原 plain 渲染体逐字节不变（相对 plain `+0xA0`、相对 observe `+0x48`），末条 `ret @0x1D0` | `VERIFIED` / `host` |

COMBO 18 条原文（capstone 复核，`combo_disasm.txt`）：

| 偏移 | 指令 | 语义 |
|---|---|---|
| `0x07C/080` | `mov x9,#0x260` / `movk x9,#0x1b00,lsl#16` | `x9 = 0x1B000260`（新槽基址） |
| `0x084/088` | `mov x10,#0x60` / `movk x10,#0xff99,lsl#16` | `x10 = 0xFF990060`（bank0 ctrl0） |
| `0x08C` / `0x090` | `ldr w11,[x10]` / `str w11,[x9]` | ctrl0 → `0x1B000260` |
| `0x094/098` | `mov x12,#0x68` / `movk x12,#0xff9a,lsl#16` | `x12 = 0xFF9A0068`（bank1 ctrl1） |
| `0x09C` / `0x0A0` | `ldr w13,[x12]` / `str w13,[x9,#4]` | ctrl1 → `0x1B000264` |
| `0x0A4/0A8` | `cmp w11,#0` / `cset w14,eq` | `w14 = (ctrl0==0)` |
| `0x0AC/0B0` | `cmp w13,#0` / `cset w15,eq` | `w15 = (ctrl1==0)` |
| `0x0B4` | `and w14,w14,w15` | `w14 = (ctrl0==0 && ctrl1==0)` |
| `0x0B8/0BC/0C0` | `ldr w16,[x9,#8]` / `add w16,w16,w14` / `str w16,[x9,#8]` | `0x1B000268 += w14`（32 位自然回绕） |

- **寄存器闭合**：COMBO 仅写 `x9..x16`（`w9..w16`），全在 9 个 `stp` 的保存集 `x0,x2..x17,x30` 内；不写 `x1`、`x19`、`x30`。9 `stp` ↔ 9 `ldp` 逆序配对，sp 净零。
- **缓存维护**：渲染体保留 `blr x16 @0x164` 后的 `dc cvac @0x190` + `dsb sy @0x1a0`（`sy` 严格强于 `dsb ish`，为保持 68 条渲染体逐字节不变而沿用 `CODE`；满足「渲染后 `dc cvac + dsb ish`」的强度要求）。另含 3 段前置 `dc cvac/dsb sy` 与 `ic ivau/isb`。
- **恒渲染**：无拒绝分支、无 `movn(0xFFFFFFFF)`；`blr core` 每次调用必达；成功路径写 `0xDEADBEEF@0x1B000100` 与 `rc@0x1B000104`。

---

## 2. 逐槽偏移表（含 `docs/11` §6 预留区）

| 地址 | 宽度 | 语义（combo 档） | 证据 |
|---|---|---|---|
| `0x1B000100` / `+4` | w / w | magic `0xDEADBEEF` / core rc（仅成功路径写） | `VERIFIED` 静态 + `docs/239` |
| `0x1B000240` | w | 进入渲染路径次数（自然回绕） | `VERIFIED` 静态 + `docs/239` |
| `0x1B000244` | w | **几何为零次数**（`u16[0x4fb6990]==0`），**非拒绝次数** | `VERIFIED` 静态 + `docs/239` |
| `0x1B000250` / `252` / `254` | h / h / h | `0x4fb6990` 三元组 `(w,h,stride)` | `VERIFIED` 静态 |
| `0x1B000258` | 8 B | `0x4fb6990` 原始 8 B | `VERIFIED` 静态 |
| `0x1B000260` | w | `ldr w [0xff990060]`（bank0 ctrl0） | `CODE` + `VERIFIED` 静态（真机值 `未测`） |
| `0x1B000264` | w | `ldr w [0xff9a0068]`（bank1 ctrl1） | `CODE` + `VERIFIED` 静态（真机值 `未测`） |
| `0x1B000268` | w | 「两控制字均读到 0」次数（区分未读到与读到 0） | `CODE` + `VERIFIED` 静态 |

- 新增 3 槽合计 12 B，恰落在 `docs/11 §6` 预留的 `0x1B000260..0x26B`，与既有载荷/槽零重叠；4 B 对齐；`0x26C..` 与 `0x248..0x24F`、`0x256..0x257` 不写。
- 同 4 KiB 页（`0x1B000`），页可写性属 **`INFERRED`**（`0x240/244` 已在模拟器实测可写，`0x260..0x26B` 未实测）。
- `docs/11 §5 #3` 的「G2 自动校验槽归属」仍未实现；本轮以 `profile_v5_combo.json` 的 `combo_slots` 声明 + `mk_combo_bridge.py::check_slot_layout()` 硬断言替代（声明式，非独立表校验）。

---

## 3. hook 与 BL 字（与 observe 档一致，无新增 hook）

| hook | 地址 | stock 原字 | BL 新字（LE） | 目标 | BL 偏移 | 证据 |
|---|---|---|---|---|---|---|
| `H_vg` | `0x179F0E8` | `0xF9406A61` (`ldr x1,[x19,#0xd0]`) | `0x95E183C6` → `c683e195` | `0x9000000`（combo 468 B） | `−0xA8D160`（\|off\| < 128 MiB，%4=0） | `CODE` + `VERIFIED` 静态 |
| `H_frame` | `0x179EF78` | `0xB940CA60` | `0x95E18822` → `2288e195` | `0x9001000`（frame 452 B） | `−0xA8C1D8` | `CODE` + `VERIFIED` 静态 |

7 个 `old==new` 指纹基线词保持不变：`0x1705334=794073e0`、`0x1705338=52800ac1`、`0x170533c=331a2420`、`0x1705340=790073e0`、`0x1705348=790077e0`、`0x170534c=910183e1`、`0x1705350=52801100`；AF 位点 `0x1705344` 保持 `0x79401660`。

---

## 4. G1 / G2 结果与前置门

### G1（`VERIFIED` / `host`；`combo/gates/g1_combo_out.txt`）

capstone 5.0.7 全量反汇编 **16/16 PASS / 0 FAIL**：468 B / 117 条；0 FP/SIMD（raw bits[28:25]==0xF 为 0）；0 重定位 / 0 literal-pool；4 个分支全为渲染体原有 `b.lo`、目标全在桥内且 4 B 对齐；9 `stp` ↔ 9 `ldp` 闭合；OBS 22 条与 observe `4086fbfc…` 逐字节一致；渲染体 68 条与 plain/observe 逐字节一致；COMBO 18 条 raw word == capstone text == 设计意图；`x19` 未写、`x1` 仅 3 处既有写入；保存集覆盖写入集；OBS+COMBO 恰 9 条 store，无杂写。`combo_bridge.rs` ↔ `bridge_v5_combo.bin` 117/117 条一致（`VERIFIED` / `host`）。

### G2（`VERIFIED-RUN` / `host`；`combo/verify_combo_card.py --static`）

`PASS=6 FAIL=0 NOT_RUN=2`：S1 `verify_card.profile_from_json` 直接复用（**无需改冻结的 `verify_card.py`**，combo profile 沿用 `hframe-gate-profile/v1`，仅新增信息键 `regions.wave_combo_block` / `combo_slots`）；S2/S2b 桥尺寸与 sha；S3/S3b 两个 BL 字复算；S4 G1 报告 16/16。S5 卡级 `verify_card.py --profile-json` 与 S6 模拟器/真机 dump 均 **`NOT_RUN`**。

### 前置门与实际执行边界（诚实记录）

| 项 | 状态 | 实测/原因 |
|---|---|---|
| 模拟器独占 | `fujimod-emulator.exe` 由 `g3-observe-runner` 持有，**严禁运行模拟器** | 本轮多次 `tasklist` 见 PID 8748 与后续进程 |
| 编译/打包内存门 | **BLOCKED**：无进程且 `ullAvailPageFile >= 10,000,000 KB` 未同时成立 | 门开窗口实测 `10,327,116 KB` 时单次 rustc 因绝对分支目标语法失败（`b.lo 0x90000d4` → LLVM 汇编器不接受）；改为 `.Lcvac0` 等局部标签后复查，门已关闭（`emulator_running=True`、`3,452,876 KB`）⇒ **rustc 编译 NOT_RUN**；失败调用遗留的 `combo_bridge.*.rcgu.o` 为无效中间目标文件，非载荷 |
| `rustc` 单编路线 | `NOT_RUN`（源码已备） | `rustc --target aarch64-unknown-none -C linker=rust-lld -C panic=abort -O -C link-arg=-Tlink_combo.ld combo_bridge.rs`（单次，非 cargo；`RUSTUP_HOME=E:/AIWorkspace/toolchain/rustup`、`CARGO_HOME=E:/AIWorkspace/toolchain/cargo`）；编后须断言 `sha256(combo_bridge_rustc.bin)==a5cd33f0…` |
| SD 卡打包 | `NOT_RUN`（`build_combo_card.py` 已备，门拒绝） | 门开时曾试跑，因 `frame_bridge_v5.bin` 路径笔误未完成打包；路径已改为 `B.FRAME_SRC`；此后门关闭，未再执行打包器。卡目录 `combo/card_out_v51_combo/` 不存在 |

> 权威载荷是当前已通过 G1 的 `bridge_v5_combo.bin`（host 静态字节变换，与 frozen `mk_observe_bridge.py` 同法）；rustc 路线是可选的独立复现路径，尚未产出字节，不得称「已编译」。

---

## 5. 打包方案（门开后执行，单次串行）

1. 前置：`tasklist /FI "IMAGENAME eq fujimod-emulator.exe"` 无进程，且 `GlobalMemoryStatusEx.ullAvailPageFile >= 10,000,000 KB`；本轮写集严格限 `combo/`，不碰 `card_v51/`、`mk_observe_bridge.py`、`build_v51_observe.py`、`verify_card.py`、`docs/239`、`docs/11`。
2. （可选）单次 rustc 编译并与 `a5cd33f0…` 逐字节比对。
3. `python -B combo/build_combo_card.py`：只读复用 `card_v51/build_v51.py` 常量与 `verify_card.py`，写 `combo/stage_combo/` + `combo/card_out_v51_combo/`；打包命令
   `fujimod-sd-card.exe sd-boot-v1-startup xh2s-730 <FWUP0027-730catalog.DAT> card_out_v51_combo --ram-patches stage_combo/ram-patches.json`。
4. G2：同脚本调用 `card_v51/verify_v51.py --profile-json` 与 `verify_card.py --profile-json`；或 `python -B combo/verify_combo_card.py --card combo/card_out_v51_combo`。须两门 `FAIL=0` 且 C1..C7 全 PASS 才允许上机。
5. `docs/11 §5 #3` 的独立槽归属自动校验仍为未闭合前置；真机首跑前建议人工复核 `combo_slots` 与 `docs/11 §6` 一致。

---

## 6. 真机一次 dump 命令与判读表（DEV / 未测）

上机后建议一次取全：

```
dump 0x1B000240:48     # 0x240..0x26F，12 个 4 B 字
dump 0x1B000100:8      # magic / rc
dump 0x4fb6990:8       # 几何原始 8 B
dump 0x29b9c74:8       # 影子 control（交叉验证，docs/115 §1.5）
```

`dump 0x1B000240:48` 逐字判读（小端）：

| 偏移 | 字 | 判读 |
|---|---|---|
| `0x240` | 进入渲染路径次数 | `>0` ⇒ 桥已执行；冷启初值未取证，用模 $2^{32}$ 差值判增量 |
| `0x244` | 几何为零次数 | 高且 `0x250==0` ⇒ 真机几何发布为 0（与模拟器同型）；**勿按 counter 档读成拒绝次数** |
| `0x248/0x24C` | 不写 | 应维持初值；非零说明另有写者 |
| `0x250/252/254` | `u16 (w,h,stride)` | 真机三元组真值；与 `0x258` 原始 8 B 交叉复核字段序 |
| `0x258` | `u64` 原始 8 B | `0x4fb6990` 原样拷贝 |
| `0x260` | ctrl0 | `ldr w [0xff990060]`；`format0=(ctrl0>>16)&3` |
| `0x264` | ctrl1 | `ldr w [0xff9a0068]`；`format1=(ctrl1>>16)&3`；与 `0x29b9c74` 影子对照 |
| `0x268` | 两控制字均零次数 | `>0` ⇒ MMIO 读确实执行且两值均为 0；`==0` 而 `0x260/264` 为 0 ⇒ 需排查读路径/未到达 |
| `0x26C` | 不写 | 应维持初值；`0x26C..` 属 overlay/保留区 |

综合判据：① `0x240>0` 且 `0x1B000100==DEADBEEF` ⇒ 桥执行且渲染路径跑通；② `0x260/264` 给出 `format`，**`format=0/1` 才可按 `docs/115` 写像素，`format=2/3` 禁直写**（需先逆向私有格式）；③ 若 `0x254>1062` 按 `docs/237 §4` 评估只读越读风险（≥4786 可能 data abort）；④ `0x1B000120` 若也为 `DEADBEEF`，那是 frame 桥的**同值不同址**（`docs/11 §6` magic 复用风险），必须按地址判来源。

---

## 7. 真机未测边界与 risks（全部 `未测` / `DEV`，除注明外）

| 风险 | 说明 | 备选/缓解 |
|---|---|---|
| `format=2/3` | `format=(ctrl>>16)&3` 为 2/3 时禁按 RGBA 直写；真机 ctrl 值未测 | 先按 §6 读回判定，未定前不切渲染写像素策略 |
| MMIO `ldr` 异常 | 真机 EL/页表/设备属性可能使 `ldr w` 到 `0xff990060`/`0xff9a0068` 触发异常 | `docs/115 §1.4` 备选：改调固件自带 MMIO 读 helper `func_0x0005de38 @0x5de38`，重编 payload；保留 `0x268` 作「是否读到零」判据 |
| 槽同页可写性 | `0x1B000260..0x26B` 与既有槽同在 `0x1B000` 4 KiB 页，未实测 ⇒ `INFERRED` | 首跑 dump 验证；若无写入，先查该页属性 |
| magic 复用 | `0x1B000100` 与 frame `0x1B000120` 同为 `DEADBEEF`（`docs/11 §6`） | 一律按地址解释 |
| 槽语义随档位变 | `0x1B000244` 在 counter 档＝拒绝次数、observe/combo 档＝几何为零次数 | dump 必须连同卡/manifest 解释 |
| 冷启初值 | 所有计数槽初值未取证 | 用模 $2^{32}$ 差值判增量 |
| stride 越读 | `docs/237`：读终点 `0x6100000+280*4*stride_px+4248`，`stride_px≥4786` 可能 data abort | 首跑读回 `0x254` 后再决定是否切守卫档/调步幅 |
| SD 引导与页表 | `0x9000000` 真机执行权限、SD Slot2 组合键启动、loader CRC/watchdog 均 `未测` | 遵循 `docs/115 §0/§4`，异常拔卡回 stock 并保留 dump |
| 未跑 G3 / 未打包 | 本轮 G1/G2 静态通过≠模拟器实测≠真机实测 | 门开后按 §5 打包并跑 G2，再安排真机 |

---

## 8. 证据边界小结

- `VERIFIED` / `host`：468 B 字节变换、capstone G1 16/16、117/117 rs↔bin 一致、槽位不重叠断言。
- `VERIFIED-RUN` / `host`：G2 静态 6 PASS / 0 FAIL / 2 NOT_RUN、打包门拒绝记录。
- `CODE` / `host`：`ldr w` MMIO 语义、`format=(ctrl>>16)&3`、BL 偏移、缓存维护强度。
- `INFERRED`：`0x1B000260..0x26B` 同页可写性、冷启计数初值语义、`0x5de38` helper 可用性（未实调）。
- `未测` / `CARD` + `emu` + `DEV`：combo 卡打包、G3、真机 control/几何/format/可见性全部未测。
- `CITED`：同代 XP5/GFX100 II SD 启动先例（`docs/110`），不构成 X-H2S 证据。
- `已证伪`：无（本轮未推翻既有结论）。
