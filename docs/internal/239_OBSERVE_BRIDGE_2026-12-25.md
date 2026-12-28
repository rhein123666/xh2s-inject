# 239 · observe 档：恒渲染 + 读回几何三元组（交付默认档）

- 日期：2026-12-28 收敛（实现产物 2026-12-25 17:09–17:24 落盘）
- 作用域：**`host / 静态离线 STATIC`**；G3 模拟器实测见 §7（单独标 `EMULATOR ONLY`）。**真机未测**，本文不构成「真机可见波形」的表述。
- 编号说明：原计划给 observe 档用 `docs/237`，但 `docs/237_VGSUBDATA_SEMANTICS_2026-12-25.md` 已先占用该号（vgImageSubData 语义），故本文用 **239**；两者内容互不覆盖。
- 证据分级：`VERIFIED`＝亲读静态字节/反汇编/验收脚本逐项 PASS；`CODE`＝指令编码语义；`VERIFIED-RUN`＝本机运行实测（含 G3）；`INFERRED`；`未测`。

---

## 0. 一句话

**交付默认档改为「不拒绝、恒渲染」的 observe 桥**：在 plain 308 B 渲染体前插入观测段，把 `0x4fb6990` 起的三元组抄到 `0x1B000250/252/254`、原始 8 B 抄到 `0x1B000258`，并记进入计数 `0x1B000240` / 几何为零计数 `0x1B000244`；**真机第一次上机既出图、又交回几何真值**。桥 396 B（99 条，0 FP/SIMD），G1 独立复核通过、G2 `PASS=34 FAIL=0`、5 组主机向量全 PASS。

---

## 1. 为什么放弃「拒绝式守卫」当默认档

- `docs/235` 三张 v51 卡各跑一次模拟器（`VERIFIED-RUN` / `EMULATOR ONLY`）：`0x4fb6990` 在钩子时刻**恒 `(0,0,0)`**，geom 卡 `0x1B000104=0xFFFFFFFF`、画布逐字节等于种子；counter 卡 `render=0 / reject=39`。
- `docs/238` 三跑进一步证明（`VERIFIED-RUN` / `EMULATOR ONLY`）：该写者是**早期一次性**的（0 ms 写 0；2000 ms 后夹具写入能存活），守卫机制本身双向可用（拒绝 15/24、放行 3）——**但真机该处真值仍未测**。
- ⇒ 在真机几何未知时，任何「非 1062×281 就拒」的硬开关都有「静默不渲染」风险。observe 档把「判据」换成「**测量**」：先跑出真值，再决定是否切回守卫档。

---

## 2. 指令级设计（393→396 B；`0x9000000`）

独立 capstone 5.0.7 复核（`VERIFIED` / `STATIC`）：**396 B / 99 条、0 FP/SIMD、9 `stp` ↔ 9 `ldp` 闭合、6 个分支全部 4 B 对齐且在桥内**。

| 偏移 | 指令（原文） | 语义 |
|---|---|---|
| `+0x000..0x020` | 9× `stp x0,x2 … stp x17,x30,[sp,#-0x10]!` | 序言保存（与 plain 逐字相同） |
| `+0x024..0x034` | `mov x9,#0x240` / `movk x9,#0x1b00,lsl#16` / `ldr w10,[x9]` / `add w10,w10,#1` / `str w10,[x9]` | `0x1B000240` 进入渲染路径计数（自然回绕） |
| `+0x038..0x03c` | `mov x11,#0x6990` / `movk x11,#0x4fb,lsl#16` | `x11 = 0x4FB6990` |
| `+0x040..0x048` | `ldrh w12,[x11]` / `ldrh w13,[x11,#2]` / `ldrh w14,[x11,#4]` | 读 `(w,h,stride)` u16（字段序 A，docs/227） |
| `+0x04c..0x05c` | `strh` 到 `0x1B000250/252/254` | 抄三元组 |
| `+0x060..0x068` | `ldr x?,[x11]` / `str x?,[0x1B000258]` | 抄原始 8 B（供日后复核字段序/填充） |
| 后续 | `cmp w12,#0` + 条件 ++`0x1B000244` | `0x1B000244` **几何为零计数**（仅 `[+0]==0` 时 +1） |
| 渲染体 | 与原 plain 308 B 68 条逐字节一致（整体平移） | 含 x1 复原 `ldr x1,[x19,#0xd0]`、3 段 `dc cvac` 缓存维护、`blr x16` 调 core、写 `0xDEADBEEF` + rc |
| `+0x188` | `ret` | 返回 `0x179f0ec`（`bl vgImageSubData`） |

**语义变更警告**：`0x1B000244` 在 counter 档（`docs/228`）是「拒绝次数」，在 observe 档是「几何为零次数」，**两档不可混读**。

---

## 3. 产物与静态验收

| 产物 | 值 |
|---|---|
| `bridge_v5_observe.bin` | **396 B**，sha256 `4086fbfc340f9d58d2d3683600f4cccee5ffee8f8fc96b9a0148d896e9b70d3b` |
| `card_out_v51_observe/ffboot.bin` | **150,999,492 B**，sha256 `e2613440a4e59ec67b21ec4c4f5c3c4cbe510806b40a2234cf12887b2de68fec` |
| `marble_init.bin` | 141,824 B，sha256 `6d4f3c61e16446c7b3040a8459a4b70635ce74e6102615ac29a70913122d3374` |
| `FWUP0027.DAT` | 110,302,568 B，sha256 `87c566c1ff6343e4c7463a4ef968183f41d1f24cc63d610433d3a387b13f731b` |
| G2 (`gates/g2_observe_out.txt`) | **PASS=34 FAIL=0 SKIP=0** |
| 主机 5 向量 (`gates/observe_sim.txt`) | **PASS**：`(1062,281,1062)` / `(0,0,0)`（仍 magic+rc=0、0x244=1）/ `(640,480,640)` / 回绕 `0xFFFFFFFF→0` / 连续 3 次 |
| 生成/验证脚本 | `mk_observe_bridge.py`、`build_v51_observe.py`、`profile_v5_observe.json`、`sim_observe.py`、`observe_disasm.txt` |
| 既有卡复现目录 | `gates/_repro_observe/`（含 plain/guard/guard_geom/counter 及各自 stage 复现）；逐字节一致结论来自子线自检，**主 agent 本轮未逐卡重算 sha** |

---

## 4. 与 `docs/237`（vgImageSubData 语义）联读：真机首跑风险

`docs/237`（静态审计，`VERIFIED` / `host`）给出读终点公式：
`读终点 = 0x6100000 + 280*4*stride_px + 4248`，其中 `stride_px = u16[0x4fb6990+4]`。

| `stride_px` | 后果 |
|---|---|
| `≤ 1062` | **不越读**（`<1062` 时行重叠、图歪但不越界） |
| `1063…1868` | 只读越读，落在画布与 scratch 之间空隙，不碰 scratch |
| `1869…4785` | 只读越读进 scratch（不改 scratch 内容） |
| `≥ 4786` | 可能读出载荷区末端并 data abort（映射 `未测`） |

⇒ **observe 档首跑不带硬保护的主要风险是观感错 / 极端 stride 下 abort，而不是写坏内存**（越读是只读 `memcpy` 源侧）。真机首跑读回 `0x1B000254`（stride）后即可判断是否需要切回守卫档或调整画布步幅。

---

## 5. 槽位占用（补 `docs/11`）

| 地址 | 宽度 | 语义（observe 档） | 证据 |
|---|---|---|---|
| `0x1B000100` / `+4` | w / w | magic `0xDEADBEEF` / rc（渲染成功路径写） | `VERIFIED` 静态 |
| `0x1B000240` | w | 进入渲染路径次数 | `VERIFIED` 静态 + 5 向量 |
| `0x1B000244` | w | **几何为零次数**（非「拒绝次数」） | `VERIFIED` 静态 + 5 向量 |
| `0x1B000250` / `252` / `254` | h / h / h | 三元组 `(w,h,stride)` | `VERIFIED` 静态 |
| `0x1B000258` | 8 B | `0x4fb6990` 原始 8 B | `VERIFIED` 静态 |

与主 agent 静态 grep 一致：`0x1B000250..0x25F` 此前无任何载荷占用；与 AF 观测块 `0x1B000200..0x21F` 不重叠。同 4 KiB 页可写性为 `INFERRED`（`0x240/244` 已在模拟器实测可写，见 docs/235）。

---

## 6. 真机首跑怎么读

1. 上机后 dump `0x1B000240:32`（覆盖 `240/244/250/252/254/258`）+ `0x1B000100:24`（magic/rc）+ `0x4fb6990:8`。
2. 判读：
   - `0x240 > 0` 且 `+0x00 magic=DEADBEEF` ⇒ **桥已执行且渲染路径跑通**；
   - `0x250/252/254` 非零 ⇒ 真机三元组真值；`0x258` 原始 8 B 供复核字段序；
   - `0x244` 高而 `0x250==0` ⇒ 真机几何发布为 0（与模拟器同型，需查发布路径）；
   - 若 `0x254 > 1062` ⇒ 按 §4 评估越读风险，决定是否切守卫档。
3. **仍待真机**：`format=(ctrl>>16)&3`、OSD 平面是否真消费、可见性 —— 全未测，需组合卡/探针卡补读。

---

## 7. G3 模拟器实测（`EMULATOR ONLY`）

（主 agent 运行中；完成后追加 `run_observe/` 的 EXIT / stop_reason / 画布 sha / 各槽 dump 原文与判读。）
