# 231 · frame 桥几何守卫字段序修复（方案 2）+ 新卡 G1/G2（2026-12-25）

- 作用域：**host 静态字节变换 + 主机级守卫求值**。**未跑模拟器、未上真机、未联网、未删文件、未改仓库、未动 `CONTINUOUS_TASKS.md`**。
- 未修改 `card_v51/build_v51.py`、`card_v51/mk_geom_guard_bridge.py`、`card_v51/mk_counter_bridge.py`；未覆盖任何既有 `card_out_*/`（`plain|guard|guard_geom|counter` 全在）。仅**只读 import** `build_v51` 复用其常量/工具函数。
- 实现脚本：`E:/AIWorkspace/cache/tmp/wave_bridge/card_v51/mk_frame_guard_fix.py`（自带 G1 十项 + 4 组主机向量 + 打包 + G2 + 逐字节 diff）。
- 所有运行期结论（真机是否渲染、渲染是否正确、stride 实际值）一律 **`未测`**。

---

## 0. 一句话

frame 桥的守卫把 `0x4fb6990` 的**宽**当成了高、把**像素步幅**当成了高：它要求字节串 `26 04 26 04 19 01`，真值是 `26 04 19 01 26 04`，故真机上永远走 reject（静默不渲染）。**已按方案 2 改成只验 `(w,h)=(1062,281)`、不查 stride**，3 个 4 B 字：`+0x084 9f650471`、`+0x08c 1f2003d5`、`+0x090 1f2003d5`；新桥 `d1cb6f36…`，新卡 `ffboot 5c0769aa…`，G1 十项全 PASS、G2 `PASS=33 FAIL=0`、4 组主机向量全符合预期。

---

## 1. 改前/改后六条指令（机器字对照）

来源：`card_v5/frame_bridge_v5.bin`（= `card_out_v51_plain/ffboot.bin[0x9001000:+452]`，sha `020f3121…`，逐字节相同）。
机器字为**小端字**（`struct.unpack('<I')`），`LE 字节` = 文件里的 4 个字节顺序。

| 偏移 | 角色 | 改前字 | 改前 LE 字节 | 改前指令 | 改后字 | 改后 LE 字节 | 改后指令 |
|---|---|---|---|---|---|---|---|
| `+0x07c` | 守卫 1 | `0x7110997f` | `7f 99 10 71` | `cmp w11, #0x426` | `0x7110997f` | `7f 99 10 71` | **不变** `cmp w11, #0x426` |
| `+0x080` | 分支 1 | `0x540007c1` | `c1 07 00 54` | `b.ne #0x9001178` | `0x540007c1` | `c1 07 00 54` | **不变** `b.ne #0x9001178` |
| `+0x084` | 守卫 2 | `0x7110999f` | `9f 99 10 71` | `cmp w12, #0x426` | **`0x7104659f`** | **`9f 65 04 71`** | **`cmp w12, #0x119`** |
| `+0x088` | 分支 2 | `0x54000781` | `81 07 00 54` | `b.ne #0x9001178` | `0x54000781` | `81 07 00 54` | **不变** `b.ne #0x9001178` |
| `+0x08c` | 守卫 3 | `0x710465bf` | `bf 65 04 71` | `cmp w13, #0x119` | **`0xd503201f`** | **`1f 20 03 d5`** | **`nop`** |
| `+0x090` | 分支 3 | `0x54000741` | `41 07 00 54` | `b.ne #0x9001178` | **`0xd503201f`** | **`1f 20 03 d5`** | **`nop`** |

装载侧（不动）：`+0x070 ldrh w11,[x10]`（宽）、`+0x074 ldrh w12,[x10,#2]`（高）、`+0x078 ldrh w13,[x10,#4]`（步幅）。
改后 `w13` 只被装进不再被读 ⇒ **死读，无副作用**（G1 的 INFO 项已记录）。

渲染体（不动，逐字复核）：
`+0x0e0 w1=0x426`、`+0x0e4 w2=0x119`、`+0x150 w2=0x1098`（4248 B = 1062×4）、`+0x160 w6=0x426`、`+0x164 w7=0x119`。

> **注（订正一处口误）**：任务书里 `+0x090` 写成 `54 00 07 41` 是**大端/字序**读法；文件里的实际字节是 `41 07 00 54`（字 `0x54000741`）。`+0x084` 那行的 `9f 99 10 71` 才是小端字节序。两处**语义判断不受影响**，本表统一按 LE 字节 + 字双列给出。

---

## 2. 为什么方案 2

1. **方案 1（只对调立即数）仍留一条误拒路径**：期望 `(1062,281,1062)`，即断言 `stride_px == 宽`。真机 `stride_px` 是否带 padding **从未测过**（docs/227 §5.4）。OpenVG 侧 `+0x150` 自己写的是 4248 B = 紧凑 1062×4，但那是**桥写进去的 dataStride**，不是读回来的真值。
2. **方案 2 与 vg 几何守卫判据一致**：`bridge_v5_geomguard.bin`（docs/223）只查 `(1062,281)`。两卡判据统一后不再互斥，可同时挂在一张卡上。
3. **两种世界都安全**（docs/227 §5.3）：若真机三元组是 `26 04 19 01 26 04`，方案 2 通过；若真机仍是 `26 04 26 04 19 01`（上游 `0x17a31a4` 那条链写反），方案 2 也**不会误拒**——它根本不看 stride，只让 `w=1062,h=281` 这一件事决定渲染与否。
4. **代价最小**：3 个 4 B 字、桥长度不变（452 B）、不插入代码、不动栈帧、无偏移重排、无新分支目标，`stp/ldp` 闭合不受影响。

---

## 3. G1 结果（含 diff 清单）

`python -B card_v51/mk_frame_guard_fix.py`（capstone 5.0.7，`sys.path.insert(0,'E:/AIWorkspace/cache/pylibs')`；全量解码 452 B / 113 条 / 覆盖 452 B / 全 4 B 长）：

| # | 检查 | 结果 | 数字 |
|---|---|---|---|
| G1-1 | 长度不变 | PASS | 452 B |
| G1-2 | 字节差异只在这 3 个字 | PASS | 变化字 `{0x84, 0x8c, 0x90}`；字节 run `[0x85,0x87)=2 B`、`[0x8c,0x94)=8 B`；**共 10 B** |
| G1-3 | 全量解码无空洞 | PASS | 113 条，覆盖 452 B，无 2/4 B 混排 |
| G1-4 | 补丁字语义逐条 | PASS | `+0x084 → cmp w12, #0x119`；`+0x08c → nop`；`+0x090 → nop` |
| G1-5 | **0 FP/SIMD** | PASS | 0 条（`dc cvac`/`dsb ish`/`dmb ish` 是系统指令，非 FP） |
| G1-6 | **分支目标全在桥内** | PASS | 13 个直接分支全部落在 `[0x9001000,0x90011c4)` |
| G1-7 | **0 重定位** | PASS | `adr/adrp/bl` = 0；字面量 `ldr` = 0；纯位置无关（`ldr/str/ldrh` 全是基址+偏移，`blr x16` 是运行期算出来的间接调用） |
| G1-8 | **stp/ldp 闭合** | PASS | `stp 11 / ldp 11`，压栈 `x0..x30` 顺序与出栈镜像 |
| G1-9 | reject 路径仍可达 | PASS | 指向 `0x178` 的 `b.ne` = `+0x080`、`+0x088`（`+0x090` 已 nop） |
| G1-10 | 渲染体逐字不动 | PASS | `+0x0e0=0x528084c1`、`+0x0e4=0x52802322`、`+0x150=0x52821302`、`+0x160=0x528084c6`、`+0x164=0x52802327` |

**diff 清单（改前 `frame_bridge_v5.bin` → 改后 `frame_bridge_fixed.bin`，逐字节）**

```
off      old bytes   new bytes   old word    new word    old insn              new insn
+0x084   9f 99 10 71 9f 65 04 71 7110999f    7104659f    cmp w12,#0x426        cmp w12,#0x119
                          ^^^^^^  只有中间 2 B 变（首/末字节 9f/71 相同）
+0x08c   bf 65 04 71 1f 20 03 d5 710465bf    d503201f    cmp w13,#0x119        nop
+0x090   41 07 00 54 1f 20 03 d5 54000741    d503201f    b.ne #0x9001178       nop
```
其余 442 B **零变化**（脚本用 64 KiB 块快跳 + 逐字节复核）。

反汇编全文：`card_v51/frame_fixed_disasm.txt`（改前/改后 `+0x068..+0x098` 并排 + 改后整桥 113 条）。

---

## 4. G2 结果（末尾）

命令（`mk_frame_guard_fix.py` 内置，等价于 build_v51 的 G2，只换 profile / frame 源）：

```
python -B card_v51/verify_v51.py card_v51/card_out_v51_frame_fixed \
  --frame-bin card_v51/frame_bridge_fixed.bin --stock <7.30 stock ffboot.bin> \
  --frame-state compiled --expected-frame-sha256 d1cb6f36… \
  --frame-max-bytes 0x1cc --frame-window-end 0x9001200 \
  --profile-json card_v51/profile_v5_frame_fixed.json
```

末尾 5 行（日志 `card_v51/gates/g2_frame_fixed_out.txt`）：

```
[PASS] ffboot.bin 整体 sha256 :: 5c0769aa4ff4a45619773dc1624d8185dfe7b1321cccc1cea5deba8b2d12deeb  (150999492 B) <VERIFIED / host (静态字节)>
[PASS] marble_init.bin 整体 sha256 :: 18c0c21bfbbb1829a416a123a1dfe1414a16b9e21dbb5fe76747d5f40c535175  (141824 B) <VERIFIED / host (静态字节)>
------------------------------------------------------------------------------
PASS=33  FAIL=0  SKIP=0
RESULT: PASS
```

**PASS=33 FAIL=0**（与 plain 档同数，无新增失败项）。

**打包路径说明**：`build_v51.py` 的 `VG_VARIANTS` 是闭集且不能改，故**无法**在不改它的前提下产这张卡。本卡用**我自己脚本内的打包路径**（`mk_frame_guard_fix.py::pack_card`）：完全复刻 build_v51 的 §2–§3——同一份 `BASE_WORDS`（7 条，直接 import 复用，不含 `0x1705344`）、同样两条钩子字（`c683e195` / `2288e195`）、同样三份 payload（vg 308 B / frame 452 B / core 7114 B，`replaces=null`）、同一个打包器 `fujimod-sd-card.exe sd-boot-v1-startup xh2s-730 <DAT> <新目录> --ram-patches …`、同样把 manifest 复制进卡目录。首轮为真实 `PACK`，之后用 `--reuse-card` 重跑自检/G2（不覆盖任何字节，脚本先校验卡内 frame 区逐字节等于 `frame_bridge_fixed.bin` 才允许 reuse）。

---

## 5. 主机 4 组向量

求值方式：`eval_guard()` **直接解释改后桥 `+0x07c..+0x090` 的真实 6 个字**（`cmp w,#imm12` 按 AArch64 `subs wzr` 算 N/Z/C/V，`b.ne` 按 Z 判，`nop` 直落），走到 `+0x094` 记 ACCEPT、走到 `+0x178` 记 REJECT。**不是模拟器**，没有跑任何 emu 二进制。

| # | 三元组 `(w,h,stride)` | 方案 2（`frame_bridge_fixed`） | 方案 1（`…_v1`） | 走法（方案 2） |
|---|---|---|---|---|
| 1 | `(1062, 281, 1062)` | **ACCEPT** ✓ | ACCEPT ✓ | `cmp w11,#0x426` Z=1 → 不跳；`cmp w12,#0x119` Z=1 → 不跳；`nop`,`nop` → ACCEPT |
| 2 | `(1062, 281, 1234)` | **ACCEPT** ✓（要求必须通过） | **REJECT** ✗ | 同上；stride 未被读 |
| 3 | `(1062, 1062, 281)` | **REJECT** ✓ | REJECT ✓ | `cmp w12,#0x119`：1062≠281 Z=0 → `+0x088 b.ne` 跳 `0x178` |
| 4 | `(0, 0, 0)` | **REJECT** ✓ | REJECT ✓ | `cmp w11,#0x426`：0≠1062 Z=0 → `+0x080 b.ne` 跳 `0x178` |

- 方案 2 四组**全符合预期**；第 2 组正是方案 1 会误拒的那一组（`stride=1234` 带 padding 的假想真机）——这就是选方案 2 的可执行理由。
- 第 3 组 `(1062,1062,281)` 是**旧守卫唯一会放行**的串（`[+0]=1062,[+2]=1062,[+4]=281`），改后必拒 ⇒ 字段序固定为 `(w,h,stride)` 后语义正确。
- 记录：`card_v51/frame_fixed_record.json`（`host_vectors.fixed` / `.fixed_v1`，含每步寄存器与标志位）。

---

## 6. 新旧 sha 与差异清单

| 对象 | 大小 | sha256 |
|---|---|---|
| 源 frame 桥 `card_v5/frame_bridge_v5.bin` | 452 B | `020f312162c283c6e679f5c685af74bc859e94c6b23ea829ed755a855f4de6ae` |
| **新 frame 桥 `card_v51/frame_bridge_fixed.bin`** | 452 B | **`d1cb6f3661154971eba58af401f61e63b5f684436cd18f847f5da1ad0bbdee97`** |
| 备选 `card_v51/frame_bridge_fixed_v1.bin`（方案 1，不打包） | 452 B | `e109b61fe816afabff24d4515f0a16d884b50685ab52ff1ac694b9cb27753dab` |
| 新卡 `card_out_v51_frame_fixed/ffboot.bin` | 150,999,492 B | `5c0769aa4ff4a45619773dc1624d8185dfe7b1321cccc1cea5deba8b2d12deeb` |
| 新卡 `marble_init.bin` | 141,824 B | `18c0c21bfbbb1829a416a123a1dfe1414a16b9e21dbb5fe76747d5f40c535175` |
| 新卡 `FWUP0027.DAT` | 110,302,568 B | `87c566c1ff6343e4c7463a4ef968183f41d1f24cc63d610433d3a387b13f731b` |
| 对照卡 `card_out_v51_plain/ffboot.bin` | 150,999,492 B | `155d6d3de7784873cc8eea93c64ba9028aa8843f48c7524a824c80c942cc0ed8` |

**差异（新卡 vs `card_out_v51_plain`，逐字节）**

| 文件 | 差异 run | 字节数 | 内容 |
|---|---|---|---|
| `ffboot.bin` | `0x9001085..0x9001087`（2 B）、`0x900108c..0x9001094`（8 B） | **10 B** | 就是 §1 的 3 个补丁字（**字级恰好 3 处 4 B**，`+0x084` 只变中间 2 B 故字节级 10 B） |
| `marble_init.bin` | `0x1fa18..0x1fa1c`（4 B） | 4 B | `FFBOOT_CRC32` 字段，随 ffboot 内容必然变（打包派生） |
| `FWUP0027.DAT` | 无 | 0 | **完全一致** |
| `ram-patches.json` | 6 段 / `0x470..0x4b0` | 58 B | **只有一行**：`payloads[1].sha256` 由 `020f3121…` 改为 `d1cb6f36…`（打包派生，`difflib` 已核） |

**相对 stock（`ffboot[:0x5E1A000]`）**：差异恰好 2 条 × 4 B = 钩子字 `0x179ef78`=`2288e195`、`0x179f0e8`=`c683e195`，`0x1705344` 保持 stock 原值 `0x79401660`。frame 桥位于追加区（`0x9001000 > stock 末端 0x5E1A000`），故"相对 stock 2 处 + 相对源桥 3 处 = **5 处 4 B**"。

**结论：代码层面差异只有 5 处 4 B（2 钩子 + 3 守卫字）；另 2 处为打包派生（marble CRC 字段、manifest 里的 frame sha 一行），DAT 零差异。** 未出现任何越界差异。

---

## 7. 未测项（真机 stride）

1. **真机 `0x4fb6990` 的 6 字节仍未 dump 过** ⇒ "(1062,281)" 是否是运行期真值，`未测`。
2. **真机 `stride_px` 是否等于 1062（紧凑）还是带 padding**（例如 1088/1152 之类对齐），`未测`。方案 2 对此**不敏感**（不读该字段）；这也正是放弃方案 1 的原因。
3. 守卫通过后是否**真的渲染出波形**、画面位置/尺寸是否正确，`未测`（本卡只修了守卫判据，渲染体与 plain 档逐字相同；渲染体自身是否与 UI 坐标匹配属 docs/204 范畴）。
4. 模拟器里 `0x4fb6990 = (0,0,0)`（docs/210）⇒ 本卡在模拟器里**必然走 reject**（第 4 组向量已覆盖该语义）。**不要**把模拟器不渲染读成"桥坏了"。
5. 桥内 `dc cvac` / `dsb ish` 在真机上的 cache 语义、以及 `+0x008 ldxr/stxr` 的自旋是否能拿到锁，`未测`（沿用 plain 档，未改一个字节）。
6. `+0x078 ldrh w13` 现在是死读：静态上确认无人再读 `w13`，但真机上它仍会产生一次 `0x4fb6994` 的 2 B 读（只读、无副作用）。若日后要彻底去掉，需另开一张卡（本次按最小改动保留）。

---

## 附：产物清单（全部新文件，均在 `E:/AIWorkspace/cache/tmp/wave_bridge/card_v51/`）

- `mk_frame_guard_fix.py`（实现脚本，G1 十项 + 4 向量 + 打包 + G2 + diff）
- `frame_bridge_fixed.bin`（452 B，交付用）、`frame_bridge_fixed_v1.bin`（452 B，备选，不打包）
- `frame_fixed_disasm.txt`、`frame_fixed_record.json`
- `profile_v5_frame_fixed.json`、`stage_frame_fixed/`（manifest + 三份 payload 副本 + `packer_out.txt`）
- `card_out_v51_frame_fixed/`（`ffboot.bin` / `marble_init.bin` / `FWUP0027.DAT` / `ram-patches.json`）
- `gates/g2_frame_fixed_out.txt`
