# 190 · X-H2S 波形注入主线 · 现状一页纸（2026-12-25）

> 目的：任何人 3 分钟看懂「到哪一步 / 哪些结论硬 / 哪些没测 / 下一步干什么」，不必读 20 份文档。
> 证据 7 级：`VERIFIED-RUN`（本机实测退出码/dump 字节）> `VERIFIED`（亲读静态字节/反编译）> `CODE`（源码语义）> `INFERRED`（推断）> `未测` > `已证伪` > `CITED`（外部记录）。
> 作用域必带：`真机 X-H2S` / `模拟器 fujimod` / `host` / `社区他机`。同名「VERIFIED」不同义，不可混用。

## 1. 一句话现状

**执行链已打通到「模拟器里 payload 真的跑起来、magic/ctrl 真的写回」，渲染层只做出边框+标签、点云没出来；真机一次都没上机（未测）。**
一句话补充：卡（G1/G2）是硬的，模拟器（G3）半通，真机（G4）零进度。

## 2. 四级阶梯表

| 级 | 判据 | 当前结论 | 证据等级 / 作用域 | 下一步 |
|---|---|---|---|---|
| **G1 静态** | BL 编码与反解、`replaces` 规则、区间不重叠、0 FP/SIMD、0 重定位、桥↔核机器绑定 | **PASS** | `VERIFIED` / `host`（`docs/148` `--selftest` 8/8、`docs/156` selftest 4/4、`docs/172` 20 对常量逐字解码） | 已闭；v5 只补 `CORE_ADDR/REPLACES_END` 入参 |
| **G2 打包** | 整卡镜像 <256 MiB、相对 stock 差异全落在声明区间、marble 自洽、逐字节 payload | **PASS（两卡）** | `VERIFIED` / `host`：探针卡 `22 PASS/0 FAIL`（`docs/157`）、v4 双钩卡 `34/0`（`docs/146`）、`check_all.py` 4/4 PASS（`docs/167`） | **v5 卡 G2 = 未开始**（`docs/174` 未落盘，暂缺） |
| **G3 模拟器** | hook 命中→桥→`blr x16`→core 执行，写回 magic/rc/ctrl，画布出现像素 | **执行链 PASS / 渲染 FAIL（半通）** | `VERIFIED-RUN` / `模拟器 fujimod`：`docs/165 §8`（ctrl0=0、ctrl1=1、EXIT=0）、`run_c` magic=`0xDEADBEEF`、`docs/169 §4`（793 px vs 参考 11,650） | run_j 送真实帧；v5 卡跑 G3 |
| **G4 真机** | 真机 boot 后 OSD 帧出现波形像素（四级判据 d） | **完全没开始；且 BLOCKED（当前无真机）** | `未测` / `真机 X-H2S`（用户已确认当前无真机；SOP 见 `docs/153`，探针卡已备） | 拿到机身后先跑探针轮（只读 control 字） |

- 阶梯是「上不封顶」的：G3 半通不等于 G4 有戏——真机 format/control 一次都没 dump 过（`未测` / `真机 X-H2S`）。
- G1/G2 的 PASS **不能**外推为「卡能上机工作」：它们只证明卡镜像逐字节自洽（`VERIFIED` / `host`）。

## 3. 两条路线对比（v4 布局 vs v5 布局）

| 项 | v4（现行卡） | v5（新布局，模拟器已验证） |
|---|---|---|
| core | `0xF4A000`（7114 B，入口 `+0x1708`） | `0x6000000`（7114 B，入口 `0x6001708`） |
| 画布 RGBA | `0x12694D0`（1,193,688 B） | `0x6100000..0x62236D8` |
| hist scratch | `0xF4BBD0`（+816,678） | `0x6300000`（+4 MiB 预留） |
| `replaces` | **必须带** sha256（在 stock 跨度内，`85…8cf83`=sha256(7114 零字节)） | **必须为 null**（末端 `0x6001BCA` > stock `0x5E1A000`，`ram_patch.rs:113-135`；**订正 2026-12-25，docs/211 #1**：原写 `0x5E1A024`，越 EOF，实测 98,672,640 B） |
| 桥改动 | vg 只改 `x5/x16`；frame 452 B | vg+frame 合计 **20 对 movz/movk**（`docs/172 §2`） |
| 当前证据 | G2 34/0 PASS；G3 画布 646 px（点云塌缩） | 只到「TOML+字节」层：`run_g` 793 px、scratch 首次可写 |
| 谁还在验证 | 无（v4 作为对照基线冻结） | `card-v5-build`（打真卡+G2，`docs/174` 未落盘）、`canvas-reloc-verify`（run_h/run_i/run_j） |

判读要点（各一条，避免误读）：
- **「镜像跨度写不驻留」是模拟器侧事实**（`VERIFIED-RUN` / `模拟器 fujimod`，`docs/165 §9` 判别实验：`0x6000000`/`0x9004000` 驻留、`0xF4A000` 不驻留）。
- **它不能外推到真机**：stock 页表静态读出 `[0,1GiB)` 段 attr=`0x609`（AP[2]=0、可写可执行），7 个地址权限完全相同 → 判定 **C：静态不可判定**（`VERIFIED` E1+`INFERRED` E2 / `host`，`docs/171 §4`）。
- **guest 自写 `0x12694d0` 不 fault**（`VERIFIED-RUN` / `模拟器 fujimod`，`docs/173` run_f：标记 A+B 俱在、日志 0 处 abort/EC）→ `docs/170` 的「情形 A：guest 页表只读」在模拟器内被否定，方向转向宿主侧路径。
- 因此 v5 不是「更优设计」，是**换一种可观测性**：把 core/画布/scratch 全搬到可写 RAM，让渲染层能独立被验证（`INFERRED` / `host`）。

## 4. 已证实清单（11 条）

1. payload 在模拟器被执行并写回结果槽：`control_dump` 写出 ctrl0=`0x0`、ctrl1=`0x1`，stock 该槽全零 → 只能是执行结果（`VERIFIED-RUN` / `模拟器 fujimod`，`docs/165 §8.1`）。
2. hook→桥→`blr x16`→core 全链跑通，magic=`0xDEADBEEF` 写回 `0x1b000100`（`VERIFIED-RUN` / `模拟器 fujimod`，`docs/165 §9` run_c）。
3. 结果槽语义随 payload 变：`+4` 可能是 rc、也可能是 ctrl0，不可混读（`VERIFIED` / `host`，`docs/167` 布局感知 `check_dump.py`）。
4. 标签 ink 84 px 与参考模型**像素集合完全相等**，边框 562 px 完整、面板外 0 改动（`VERIFIED-RUN` / `模拟器 fujimod`，`docs/169 §5`）。
5. 20 对 movz/movk 重映射后 **scratch 首次可写**：`0x6300000` 出现 4 个非零直方图桶计数（`VERIFIED-RUN` / `模拟器 fujimod`，`docs/169 §4.4`）。
6. 探针卡 G2 22 PASS / 0 FAIL，相对 stock 仅 2 区间共 52 B 差异（4 B hook + 48 B payload）（`VERIFIED` / `host`，`docs/157`、`docs/163`）。
7. v4 双钩卡 G2 34 PASS / 0 FAIL，且旧预览桥 x5=`0x40069` 被独立判 FAIL → 门禁真能拦（`VERIFIED` / `host`，`docs/146`、`docs/148 §3`）。
8. core 预算：L=6862 ≤ P=7114、growth headroom 252 B、距 scratch 仅 **6 B**（`VERIFIED-RUN` / `host`，`docs/156`，VERDICT PASS+WARN）。
9. `replaces` 二选一是源码硬规则：跨度内必须带 sha256、跨度外必须 null（`CODE` / `host`，`ram_patch.rs:113-135`，`docs/172 §3`）。
10. 刷机路线判死、只能 RAM-only / SD-boot（`CITED` / `社区他机`，ECDSA P-256 + X-H1 校验和全 MATCH 仍硬砖，`docs/186 §0`）。
11. **guest 对 `0x12694d0` 可写且写落盘**：`str w9,[x10]`（`0xDEADBEEF`）后停时 `0x12694d0`=`efbeadde`、guest 自读回（标记 C）=`deadbeef`、标记 A/B/C 俱在；且 `at s1e1w, x10` 后 `PAR_EL1[31:0]=0x01269900` → **FST=bits[6:1]=0x00（翻译成功）**、PA=`0x1269000`（`VERIFIED-RUN` / `模拟器 fujimod`，`docs/173` run_h / run_i）。

## 5. 未闭合清单（10 条；第 2 条已闭合、第 3 条已升级 —— 见 §4 第 11 条与末尾补记）

1. **点云依赖真实帧**：零帧下每列直方图塌成 1 px 底行（646→793 px，参考 11,650 px，RGB 差异 99.885%）→ run_j 待验（`VERIFIED-RUN` 现象 + `INFERRED` 归因 / `模拟器 fujimod`，`docs/169 §4.5`）。
2. **`0x12694d0`/`0xf4a000` 的写到底有没有落盘**：run_f 写的是 `wzr`（目标本来也是 0），无法区分「落盘」与「静默丢弃」→ 需 nonzero sentinel，run_h/run_i 待验（`未测` / `模拟器 fujimod`，`docs/173 §6`）。**→ 已闭合（2026-12-25 11:55，限 `0x12694d0`）：run_h/run_i 已用 nonzero sentinel（`0xDEADBEEF`）证明写落盘，见 §4 第 11 条；`0xf4a000` 仍待验。**
3. 镜像跨度权限判定停在 **C（静态不可判定）**，A/B 两方向未定；真机可写性 `未测`（`VERIFIED`+`INFERRED` / `host`，`docs/171 §4`）。**→ 已升级（2026-12-25 11:55）：判定 C 升级为「已由运行期实测判定为可写（EMULATOR ONLY）」，A 方向否定、B 方向成立（`docs/171` 补记）；真机可写性仍 `未测`。**
4. **v5 卡 G2 未跑**：`card-v5-build` 的 `docs/174` 未落盘，暂缺；现有 G2 profile 仍强制 v4 的 `replaces` 摘要，v5 会被判 FAIL（规则问题）（`未测` / `host`，`docs/172 §5`）。
5. **AF G-1 未闭合**：`0x1705344` 体内只复制不判断，无调用者证据，「改了焦点会动」仅社区转述（`VERIFIED`+`CITED` / `host`+`社区他机`，`docs/158`）。
6. **菜单 A/C 方案未定**：直方图消费分支已定位到 `settings_get@0x2fabd30`，但「A 新增第 30 项」要插字符串表（未测）、「C 复用勾选位」消费者地址未定位（`未测` / `真机 X-H2S 静态`，`docs/188` 侦察中）。
7. **真机 format/control 一次未 dump**：`(ctrl>>16)&3` 真值未知，format 2/3 禁写策略只是预案（`未测` / `真机 X-H2S`，`docs/153 §2`）。
8. **7.31 无镜像**：本地 `FWUP0027.DAT` 实为 7.30，7.31 地址须按重定位预案重找、不可平移（`VERIFIED` / `host` + `CITED` / `社区他机`，`docs/164 §7`）。
9. **真机 `0x6000000` 段归属未测**：若固件把该段当 heap/workspace，波形会随机消失或崩（`未测` / `真机 X-H2S`，`docs/172 §6`）。
10. **模拟器自身不稳**：`--wall-seconds` 未生效、EXIT=127 根因未定、单次运行 200–500 s（`VERIFIED-RUN` / `host`，`docs/144`、`docs/147`）。

## 6. 下一步三件事

| 优先级 | 做什么 | 产物 | 判据 |
|---|---|---|---|
| **P0** | run_j：给画布送**真实帧**（`synthetic_rgba(1062,281)` 或 live view 帧）作 `at_ms=0` 第三块 patch，其余同 v5 TOML | `cache/tmp/wave_bridge/g3_184/run_j/` + 追加 `docs/169` | 非零像素由 793 升至 ~11,650、点云覆盖 ~231 列 → 帧输入是最后缺口；仍 793 → 问题回到 core 对帧格式的假设 |
| **P1** | v5 卡打包 + G2（不许放宽判据，只加 v5 profile 参数） | `card_v5/` 真卡 + `docs/174`（当前未落盘，暂缺） | `verify_frame_card.py --profile-json` 全 PASS / 0 FAIL；`replaces=null` 被显式允许 |
| **P2** | 探针卡上机（唯一能同时闭合 format/control/执行为真三问的动作） | 直接拷 `probe_card_final/card_out/` 到 SD 卡 + 按 `docs/153` 执行 | `0x1b000100/+4` 两 word 非全零且语义为 `0xff990060` 读回值；得到 `(ctrl>>16)&3` 真值 → 决定波形轮写入策略 |

排期纪律：P0 不依赖真机；P2 不依赖 P0/P1（探针卡只写镜像外地址，不受 v4/v5 布局争议影响）。

## 7. 红线（不因进展放松）

1. **不刷机**：机身 flash 一字节不碰（ECDSA P-256 + 校验和全 MATCH 仍硬砖的先例，`docs/186 §0/§4`）。
2. **不宣称真机可见**：G4 一次未跑，任何「已可在真机显示波形」的表述都是假的。
3. **不把模拟器值当真机值**：ctrl0/ctrl1/format、画布像素、驻留性全部标 `EMULATOR ONLY`。
4. **不把社区记录当我们的验证**：`open-gfx100ii`、`openfugaku-tools` PR 一律 `CITED / 社区他机`，地址与结论不可外推到 X-H2S。
5. 附加：v3/v4 的 `simulator rc=0` 不能替代 v5 的门禁结论；`docs/174`、`docs/188` 未落盘前写「未落盘，暂缺」，不编内容。

## 补记（2026-12-25 11:55）· `0x12694d0` 可写性结案与布局结论

**结论**：`0x12694d0` 的 guest 可写性**已闭合**（`VERIFIED-RUN` / `模拟器 fujimod`）。`docs/170` 的「情形 A（guest 页表只读）」被否定；`docs/171` 的判定 C 升级为「**已由运行期实测判定为可写（EMULATOR ONLY）**」。**v4 布局未被证伪**（core `0xf4a000`、canvas `0x12694d0` 在本模拟器内无写权限缺陷）；**v5 仍为推荐布局，理由是「可复现 / 可验证」**——core、画布、scratch 全在镜像外可写 RAM，渲染层能独立验证——不是 v4 存在权限缺陷。

**证据**（`docs/173` run_h / run_i，`g3_184/run_h/`、`g3_184/run_i/`）：

- run_h：`dump-1b000100.bin` = `efbe adde  efbe adde  efbe adde  0000 0000`（标记 A / B / C 全为 `0xDEADBEEF`）；`dump-12694d0.bin` = `efbe adde …` → **写落盘**；fault 字样计数 0、`failure=None`、EXIT=0。
- run_i：`TTBR0_EL1=0x00000000000BE000`、`TCR_EL1=0x00000001A59C251C`（T0SZ=28 → 36-bit VA / TG0=0 → 4 KB）、`SCTLR_EL1=0x0000000000C5183D`（M=1）、`PAR_EL1[31:0]=0x01269900` → F=0、**FST=0x00（翻译成功）**、PA=`0x1269000`（正是目标页）。
- 连带澄清：`run_e` 的 `+4=0` 是 **`rc=w0`**（vg 桥返回码 0），**不是**「store 未返回」；`docs/171 §6` 的待澄清项结案为「已证伪」。
- `run_b` 的 core 全零归因**宿主 `--patch` 路径**（绕过 guest 页表但被 image 只读映射挡住），非 guest 权限。

**作用域**：模拟器 fujimod（`cpu_backend=unicorn`）。**边界**：真机 X-H2S 未测、**EMULATOR ONLY**；`0xf4a000` 未做同类 guest 写实测；「宿主映射挡住」属宿主路径方向判定，本轮未重测宿主路径。

---
**一页纸复述**：卡是真的（G1/G2 PASS）→ 模拟器跑到「payload 执行 + magic/ctrl 写回」（G3 半通）→ 画不完整（点云缺，疑帧输入）→ 真机零进度（G4 未开始）。下一步先在模拟器把点云跑出来（run_j），同时把 v5 卡过门禁，真机一到就跑探针卡。
