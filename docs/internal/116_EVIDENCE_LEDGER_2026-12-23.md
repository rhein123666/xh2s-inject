# 116 · X-H2S 波形主线证据总表（唯一真源速查，2026-12-23）

> **资产状态订正（2026-12-23）**：M5 保留的是旧 328 B bridge 的模拟器运行记录，不代表现行 payload。现行 bridge 为 304 B / 76 指令、SHA `421c8a09873731661d0447fbfd51d0143ba9aa7d368b75e705a15b3877685129`，六项静态审计 PASS（`E:/AIWorkspace/cache/tmp/wave_bridge/verify_report_payloads_v3.md`）；尚无 v3 模拟器或真机运行记录。
> **旧研究结论订正（2026-12-23）**：docs/65 把 SHA `87c566c1…b13f731b` 误标为 v7.49；实际是 X-H2S 7.30。该样本的波形 UI 字符串零命中仅限扫描范围，不能证明固件内部不存在可复用实现（docs/110、126）。docs/67 对 `code_shadow_tests` 的“运行时可改正在执行代码”外推已撤回；遵守 docs/38、100、104 的 TB 缓存限制。两项均不构成真机能力证据。

> 用途：跨会话/跨子线收敛时，先读这一张表，避免重复调研与"把推断当实测"。
> 分级：**VERIFIED**＝亲读镜像字节/反汇编/实测输出；**VERIFIED-RUN**＝fujimod 模拟器实测；**CODE**＝源码语义；**INFERRED**＝推断；**未测**＝无证据；**已证伪**＝被后续证据推翻。
> **总边界：X-H2S 真机全程未测（无真机）。本表任何一行都不构成"真机已能显示波形"。**

## 1. 里程碑（真实可达，全部限 host/静态/模拟器）

| # | 里程碑 | 分级 | 出处 |
|---|---|---|---|
| M1 | 波形算法在 host overlay 成熟（63 测试全绿，IRE/采样/密度按成熟规范重建） | VERIFIED | docs/50–57、87 |
| M2 | OSD 提交链静态闭合：`0x1740bd0`→`0x1752788`→`0x1754e1c`，影子 `0x29b9320+bank*0x10f0`，MMIO `0xff990050..68` | VERIFIED | docs/90、92 |
| M3 | 波形核编成 no_std AArch64：`wave_core.bin` 7114 B，0 FP/SIMD，0 重定位，与 display.rs 36 组合逐 bin parity | VERIFIED | docs/93 |
| M4 | 挂钩执行闭环 L4/L5：模拟器注入等价字节后 magic `0xDEADBEEF` 写回 | VERIFIED-RUN（EMULATOR ONLY） | docs/99、102 |
| M5 | `H_vg=0x179f0e8` 挂钩 + **旧版** `wave_vg_bridge.bin` 328 B 在模拟器执行，`rc=0`（渲染返回成功；不证明 ABI 保存正确） | VERIFIED-RUN（EMULATOR ONLY；历史字节） | docs/102 §3.4 |
| M6 | 模拟器 control 字：41 份 board-state.json → bank1 `0xff9a0068=0x1` → `format=0` | VERIFIED（EMULATOR SNAPSHOT） | docs/96 §3.1 |
| M7 | 整机上下文：ThreadX Cortex-A5x-SMP；`lcdevf/vglib/lenscom` 任务；cache 结论（运行期像素必刷 D-cache） | VERIFIED(静态) | docs/94 |
| M8 | 全部核心地址、BL 编码、original_hex、内存预算、payload 属性审计 PASS；14 处文档错误已抓出并订正中 | VERIFIED | docs/108 |
| M9 | 证据分级与过度宣称审计：无真机越界宣称，抓 28 处未作废旧结论、9 处自相矛盾 | VERIFIED | docs/109 |
| M10 | 理解程度量化 48.65%≈49%；SD 启动链打通方案（card-handoff 注册）已出 | CODE/INFERRED | docs/110、113 |
| M11 | 现行 bridge 304 B / 76 指令、entry-first 保存序列、ABI/栈/存储/ELF 六项检查通过 | VERIFIED（静态；未模拟器/真机运行） | `E:/AIWorkspace/cache/tmp/wave_bridge/verify_report_payloads_v3.md` |

## 2. 关键地址（VERIFIED 静态，docs/108 逐条复核）

| 地址 | 含义 | 备注 |
|---|---|---|
| `0x1705344` | H0，AF 链 BL 落点（BL `0x95e3eb2f`→`0x9000000`） | 模拟器已证；SD 直接引导未测 |
| `0x1754e1c` | `FUN_01754e1c` OSD 提交 | 仅 2 个直接 BL 调用者 `0x1759864/0x175987c` |
| `0x1752788` | `FUN_01752788` 缓冲地址生产者（动态 35-bit 物理地址） | 提交前 |
| `0x17525a0` | `FUN_017525a0` ready 握手（写 0 后忙等 bit0，非 VSYNC IRQ） | 仅 3 处调用，非逐帧 |
| `0x175cacc` | H1，提交回调返回后下一条（stock `0x17fffff4`） | **分支目标 `b #0x175caa0`**（4 B 对齐修正，E1） |
| `0x179f0e8` | H_vg，`ldr x1,[x19,#0xd0]`（BL `0x95e183c6`→`0x9000000`） | 仅替换 x1，0 序言模拟 |
| `0x179f0ec` | 返回点 → BL `0x18a2fd4` `vgImageSubData` | 消费点 |
| `0x18a2fd4` / `0x18a32d0` | `vgImageSubData` / `vgDrawImage` | 导出表核对 |
| `0x29b9320` | OSD 影子基址（`+bank*0x10f0`） | control 影子 `0x29b9c74` |
| `0x1f953b8` | OpenVG 全局 VG 上下文对象（**非 surface 句柄**，2026-12-24 依据 docs/107 §0.2 订正） | 与 OSD 影子映射**静态不可闭合**（B1） |
| `0x12694d0` | 注入的 RGBA 画布（1062×281×4 = 1,193,688 B） | stock 全零 |
| `0xf4a000` | `wave_core.bin` 落点（4.59 MiB 零空隙） | 需 `replaces`=零字节 sha256 |
| `0x9000000` | payload 落点（近端，BL 可达） | 超出 stock 镜像故无需 `replaces` |
| `0x1b000100` | 结果/探针槽位 | 语义随 payload 而变，见 `check_dump.py --layout` |
| `0x5de38` / `0x5b888` | 固件 MMIO 读 helper / cache 刷新区 | 兜底路径 |
| `0xff990060` / `0xff9a0068` | bank0/bank1 OSD0 control | 真机值**未测** |

## 3. 必须继续标「未测」的清单（U1–U11）

1. 真机任何结论（含 control 字、format、magic、可见性）。
2. `boot` 直接加载 SD 卡 patched `ffboot.bin`（C1；模拟器默认走 catalog `start.kind=setup`）。
3. `xh2s-730-sd-card-start` overlay 可用性（C2；须先注册 card-handoff，方案 docs/113 A）。
4. 真机 control 字与 4 选 format（B2）。
5. RGBA 画布是否真被 OpenVG 消费（C4）。
6. OpenVG surface → OSD 平面映射（B1）。
7. `vgCreateImage(...,4)` 枚举与 stride 单位（B3）。
8. 画布尺寸/逐帧触发频率（B6）。
9. 真机 MMU/页表对 `0xff990060` 读权限、D-cache 一致性、CRC/watchdog。
10. 严格 VSYNC 与 enable 标志。
11. 7.30→7.31 地址重定位（差 19,073,738 B，**不可平移**）。

## 4. 已证伪 / 禁止重试

- 运行时 `--patch` 改代码段（Unicorn TB 缓存阻断，docs/38/42/50/100）。
- `loader_image` + `run_to_rec=False` 绕开 boot ROM（`open.rs:684-688` 硬拒 XP5，docs/113 C）。
- 公式X ARMv7 机器码直搬 XP5（docs/72/88）。
- GFX100 II 汇合点线性映射 X-H2S（docs/65 §10）。
- `0x1b000000` 落点（超 256 MiB）。
- 旧 292 B `wave_vg_bridge.bin`（64 位写清零 rc 槽 + 漏刷 D-cache）。
- `check_dump.py` 把 `+4` 一律当 ctrl0（已修为布局感知，`--layout`）。
- 文档误记 `b #0x175ca9c`（应为 `b #0x175caa0`）。
- iampaulc MN103S 反编译产物（处理器配置错，docs/65 §8）。

## 5. 工具与产物索引（E 盘）

| 用途 | 路径 |
|---|---|
| 波形核 | `E:/AIWorkspace/cache/tmp/wave_core_nostd/wave_core.bin`（7114 B） |
| 波形桥 | `E:/AIWorkspace/cache/tmp/wave_bridge/wave_vg_bridge.bin`（304 B / 76 指令；SHA `421c8a09…85129`） |
| 探针 | `E:/AIWorkspace/cache/tmp/aarch64_payload/control_dump.bin`（48 B） |
| 打包 | `E:/AIWorkspace/cache/tmp/wave_bridge/pack_step4.py` |
| 分类 | `E:/AIWorkspace/cache/tmp/wave_bridge/check_dump.py`（布局感知） |
| 格式 | `E:/AIWorkspace/cache/tmp/wave_bridge/wave_pixel_formats.py` / `_v2.py`（真机 format 门禁） |
| 审计 | docs/108（地址）、109（证据）、110（理解度） |
| 规程 | docs/115（真机照做 SOP） |

## 6. 收口判据（真机可见波形）

magic 写回 → RGBA 画布被消费 → 画布进入 OSD 平面 → **OSD 帧出现波形像素**。前三级目前最多到模拟器 VERIFIED-RUN；第四级**未测**。

## 7. 延伸官方证据（2026-12-23）

| 命题 | 等级 | 出处 |
|---|---|---|
| X-H2S 固件 Ver.7.10 加入 F-Log2 C；手册列出 HDMI 输出项与 ISO 1250–12800 | 官方 VERIFIED | docs/123；官方 NFG Ver.7.10 第 3/191 页 |
| Ver.7.10 曾修复录制到 5:35:30 可能冻结；社区 5:31 个案的同一性与分卷因果未证实 | 官方 VERIFIED（官方问题存在/修复）+ 未证实（社区个案因果） | docs/123 §3 |
| Ver.7.00 修复眼睛检测后误对焦脸框内其他主体；Ver.7.10 有通用 AF 韧性调整；无动物特定后续修复记录 | 官方 VERIFIED（更新记录范围） | docs/123 §2 |
## 8. F12 曝光数据源审计（2026-12-23）

- 结论：已检查的 docs/22、29、92、95、108–110 与现存 Ghidra 切片中，未找到曝光参数字段地址/结构体或到 OSD/HUD 的消费链；结论限于这些材料范围，不外推全固件不存在。来源：docs/124。
- F12 的“曝光参数结构体”仍是未证假设；`APERTURE_STATE`/`APERTURE_TARGET` 为 lens-com 消息 family，不是相机 ISO/光圈/快门/EV 字段。
- 下一步为 7.30 OS/APP/lazy 范围内的有界字符串→xref→accessor/consumer 审计；不可把字符串命中、模拟器数据或 UI 注册名当作真实字段来源。

## 9. F12/F0 7.30 字符串与 xref 审计（2026-12-23）

- 报告：docs/126。基于 hash 固定的 7.30 OS、APP、lazy streams，找到许多 exposure 相关字符串，但主要是 KEY/MODE/UI_MENUCOM 名称；少量 iris 数值日志仍未连到实际曝光状态读取或 HUD。未闭合「字段读取→格式化→OSD/HUD」链，F12 数据源继续标为未定位。
- xref 证据边界订正：`b1_refs.py`、`afui_regscan.py` 实际扫描同目录 patched 展平镜像 `E:/AIWorkspace/2026-12-17-15-48-25/af-inject/sdboot/af-focus-wave-v1/ffboot.bin`（SHA256 `20efc63ff6f03a32d4c64da550d46cc955b10413e4efe19f1f8bb9d98fe153c8`）。README/docs/61 记录其以 7.30 DAT（SHA `87c566c1…b13f731b`）和 `ram-patches.json` 生成；stock ffboot SHA `8e70038d…663d1a32`，唯一差异为 `0x1705344–47` 的已记录 AF hook patch。`load_address=0`（docs/88 的 `xh2s-730.plan`），故 offset=VA；将该 4 字节还原后完整 OS 区与 7.30 解码流逐字节一致，APP/lazy 映射区也完全一致。扫描器指令子集/窗口有限，引用仍须人工反汇编确认；不能据此断言 getter 或实时曝光字段。详细边界见 docs/126。
- F12/F0 结论保持：7.30 OS/APP/lazy 关键词字符串扫到了大量 KEY/MODE/UI_MENUCOM 名称，但未闭合实时数值读取→格式化→OSD/HUD 消费链；没有证据证明固件不存在这些字段。
- 样本订正：当前 `legacy-working/富士固件/FWUP0027-730catalog.DAT` 与同目录 `FWUP0027.DAT` 都是 110,302,568 B、SHA `87c566c1…b13f731b`、raw `0x208=0x30`；现存后者不能按文件名当 docs/18 中 SHA `098270…`、raw `0x31` 的 7.31。报告所有结论只针对当前经 hash 校验的 7.30 样本。
- 下一步逐条复核有限扫描器列出的候选 xref 和所属函数，随后追踪实时状态 accessor、显示格式化与 OSD consumer。重复命名的 `FWUP0027.DAT` 资产错配仍应标注；两版地址不能混用。

## v4 轮次结论并入（2026-12-25 追加）

> 追加说明：本章仅追加，不改写 §1–§9 任何既有条目。作用域缩写：`host`＝宿主静态/脚本；`host-run`＝宿主脚本实测退出码/日志；`emu`＝fujimod 模拟器；`CARD`＝SD 卡镜像静态字节；`DEV`＝真机 X-H2S。分级沿用本表第 7 行定义；宿主脚本实测标 `VERIFIED-RUN / host`，模拟器实测标 `VERIFIED-RUN / emu`，两者不可混同。
> **总边界不变：X-H2S 真机全程未测（无真机），G4 = NOT_RUN；本章任何一行都不构成「真机已能显示波形」。**

### A. 已证实（VERIFIED / VERIFIED-RUN）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| v4 core 实测 **6,862 B（`0x1ACE`）**，sha256 `0c4f9226…46d3e9`；`.text` 6,504 B + 8 B 零填充 + `.rodata` 350 B = 6,862 B 逐字节一致；**0 FP/SIMD**（1,628 条指令 Capstone 计数 0）、**0 重定位**（`SHT_REL/RELA` 均空）、0 未定义符号 | VERIFIED | CARD/host | docs/148 §0、150 §1/§3(1.0,1.3,3.1,3.5) |
| v4 core ELF：`e_machine=183`、**`e_entry=0x5E1A000`**；`wave_render_rgba=0x5e1b708` ⇒ 偏移 **O=0x1708**（size 584）；`0xf4a000+0x1708=0xf4b708` | VERIFIED | host | docs/148 §0、150 §3(1.0) |
| VG 桥 v4（订正重编后）**308 B / 77 指令** / 0 FP+SIMD / 0 重定位，sha256 `c0d03d9f…4e2706`；`@0xB4=0xd2800d25`、`@0xB8=0xf2a00805` ⇒ **x5=0x400069**；`@0xBC/0xC0` ⇒ **x16=0xf4b708**；落点 `[0x9000000,0x9000134)` | VERIFIED | CARD/host | docs/146 §2.1、148 §0、150 §3(1.1,1.4) |
| frame 桥 v4 **452 B / 113 指令** / 0 FP+SIMD / 0 重定位，sha256 `90d24e58…c7c18f`；`@0xF8=0x52800d25`、`@0xFC=0x72a00805` ⇒ w5=0x400069；`@0x100/0x104` ⇒ x16=0xf4b708；≤`0x1cc`；落点 `[0x9001000,0x90011c4)` | VERIFIED | CARD/host | docs/146 §2.2、150 §3(1.2,4.1) |
| Hook1 `0x179f0e8`：stock `0xf9406a61` → **`0x95e183c6`**（LE `c6 83 e1 95`），imm26=`0x1e183c6` 反解 0x9000000，正解同值，stock/manifest 双确认 | VERIFIED | CARD | docs/150 §3(2.1)、146 §2、154 §2 |
| Hook2 `0x179ef78`：stock `0xb940ca60` → **`0x95e18822`**（LE `22 88 e1 95`），反解 0x9001000，正解同值，双确认 | VERIFIED | CARD | docs/146 §2.3、150 §3(2.2)、154 §2 |
| 整卡 `ffboot.bin` 150,999,492 B（144.004 MiB）、sha256 `405e754f…d9e27`、crc32 `0xb5b18c77`；`marble_init.bin` 141,824 B、sha256 `ff84e4b9…fa80fd`，`0x1fa10`=长度、`0x1fa18`=crc32 自洽 | VERIFIED | CARD | docs/146 §1、150 §3(4.4) |
| 整卡相对 stock：前缀 98,672,640 B 内差异 6,251 B 全部落已声明区、越界 0；10 条 word 补丁 old==stock 且 new==card；tail 52,326,852 B 非零 729 B 全在两载荷窗口；7 区间两两不重叠（core、scratch、RGBA、VG、frame、两结果槽） | VERIFIED | CARD | docs/150 §3(4.1–4.3) |
| 三重静态核验全绿：独立字节审计 **16 PASS / 0 FAIL / 0 SKIP**（exit=0）；只读复跑 `verify_bridge_binding.py` **9 PASS / 0 FAIL**；桥核绑定门 `--selftest` **8/8 MATCH**（P1/P2 过，N0/N1/N2a/N2b/N3/N4 全按预期 FAIL） | VERIFIED-RUN / host | host | docs/150 §1/§2、148 §5 |
| v4 core 落卡形态 = 6,862 B 实码 + 252 B 零字节 = **7,114 B**（`0xf4a000..0xf4bbca`），sha256 `3193df46…85e739`（前 6862 B == raw，后 252 B 全零）；`stock[0xf4a000,0xf4bbca)` 7,114 B 全零、sha256 `8505875a…18cf83` | VERIFIED | CARD | docs/146 §3、150 §3(3.2,3.3)、160 §1 |
| **`replaces` = `sha256(bytes(7114))` = `8505875a…18cf83`**（被覆盖的 7,114 B 全零区哈希），**≠** core 自身指纹 `0c4f9226…46d3e9`（6862 B 实码）也 ≠ `3193df46…85e739`（7114 B 填充版）；三者易混，`sha256(bytes(7114))` 现算一致、`padded == raw + bytes(252)` 为 True | VERIFIED | host | docs/160 §1、153 §6 |
| 余量精确算术：`0xf4a000+6862=0xf4bace`，距 scratch `0xf4bbd0` 实际余 **258 B（`0x102`）**；但 replaces 区末端 `0xf4bbca` 距 scratch 仅 **6 B**（core 增 7 B 即覆写 scratch 首字节且无静态报错） | VERIFIED | host | docs/148 §3、150 §3(3.4)、154 §1、156 §1 |
| core 预算闸 `verify_core_budget.py` 实跑：真实 core **PASS（L=6862 / P=7114 / headroom=252 / phys margin=6 B，exit=0**，WARN B2、B4）；selftest 4/4 PASS；L=7115 → B1+B2 双 FAIL exit=1；`--strict-align` 升 B4 为硬门后 exit=1；`--expect-sha256` 假摘要 → B3 FAIL exit=1 | VERIFIED-RUN / host | host | docs/156 §3/§4 |
| G2（v4 卡，v4 profile）：**34 PASS / 0 FAIL / 0 SKIP，exit=0**。docs/146 用未改源码 `verify_frame_card.py:verify()` 内核 + 内存注入 v4 profile 常量（`g2_v4_out.txt`）；docs/149 用原版 CLI 新参数 `--profile-json` 复跑，34 项逐条一致 | VERIFIED / host-run | CARD | docs/146 §5、149 §1/§4 |
| G2（原版 CLI 扩展后，docs/149）：v4 正向 **34/0/0 exit=0**；**v3 默认（不传新参数）34/0/0 exit=0**；6 负例（N0、A4(D1)、A8(D2)、N_SIZE_core、N_SIZE_frame、N_HOOK2_BL）全 FAIL exit=1；改动后闸门脚本 55,358 B、sha256 `d1efb264…e3fa7f`（改前 49,024 B / `a128c834…4872b47`，内存逆向撤 hunk 可逐字节复原，D1/D2 判据一行未动） | VERIFIED / host-run | host | docs/149 §1/§3/§4 |
| G2（探针卡）：`verify_card.py --profile probe`（门禁源码零修改）**22 PASS / 0 FAIL / 0 SKIP，exit=0**；卡 `probe_card_final/card_out/ffboot.bin` 150,994,992 B、sha256 `12ea1798…bc5a75`，相对 stock 差异仅 `0x179f0e8..0x179f0eeb` 4 B | VERIFIED / host-run | CARD | docs/157 §0/§1/§3 |
| 探针 payload `control_dump.bin` 48 B、sha256 `97856923…d3b1e`，12 条指令（10 功能 + `ret@0x28` + 对齐 `ret@0x2c`）；只 2 次 MMIO 读（`0xff990060`、`0xff9a0068`）+ 2 次 RAM 写（`0x1b000100`、`+4`）；不写 magic、不写任何像素/RGBA/scratch/surface | VERIFIED | CARD | docs/157 §2 |
| 旧 G2 过程记录：原版 CLI 未扩展前直接跑 v4 卡得 25 PASS / 9 FAIL / 0 SKIP exit=1，9 项 FAIL 全因脚本写死 v3 常量（VG 304 B、frame @0x9000200、core 7114 B `bb91e98c…`、Hook2 目标 0x9000200、`frame_window_end=0x9001000`）；该记录保留为过程证据，结论已被上一行取代 | VERIFIED / host-run | host | docs/146 §6、149 §2 |
| v3 基线（对照，未变）：core 7,114 B sha `bb91e98c…a2c9e8`、`wave_render_rgba@0x183c`、x5=0xe9、x16=0xf4b83c；v3 VG 桥 304 B / 76 指令 sha `421c8a09…85129`；`hframe/build/frame_bridge.bin` 448 B 仍为 v3 绑定（w5=0xe9、x16=0xf4b83c） | VERIFIED | host | docs/148 §0、140 §1.1 |
| 预览与像素审计（**Python 参考模型，非 AArch64 二进制**）：参考画布 sha256 **`a1be0ba7…0fca3`** 与期望值 match=True；改动像素 **11,650**，面板内 11,650、**面板外 0**；**alpha 全 255**（298,422 px）；点云精确 **`(46,255,90)` 为 0 px**；点云 9,870 px（占面板内 10,043 的 98.3%）、231/231 列覆盖、bbox `(724,183)-(954,230)`；标签 ink 84 px、bbox `(726,184)-(766,190)` 41×7、glyph_match=True（F-Log2C）；ring 562 px（可见 455、精确 360）；scratch 179,177 words sha `82b2f13e…e8186` match=True | VERIFIED-RUN / host（Python 参考模型） | host | docs/152 §1/§3 |
| AF core 静态核验：`af_core.bin` 6,696 B、sha256 `3dab99a6…b40ca2e2` == `af_core.elf` `.text`；ELF `entry=0xF4C000`、仅 `.text`(ALLOC/EXEC，6,696 B) + 符号/字符串表，**无 `.rodata/.data/.bss/.rela`**、`memsz==filesz`、0 UND 符号、22 符号项；全 `.text` 1,674 条指令、**0 条 ADRP**；`af_decide` 帧 5,568 B，全链最大栈 `_start(16)+af_decide(5,568)+step(32)` = **5,616 B**；`static` 出现 0 次、`link.ld` 无 `.bss` → **不依赖外部 `.bss`/零化静态区，只需 caller 提供 ≥5,616 B 连续栈** | VERIFIED / host + CODE | host | docs/158 §2.1–§2.5 |
| `0x1705344` 调用图：位于函数 F=`[0x17051f4,0x170537c)`（392 B / 98 条，序言 `stp x29,x30,[sp,#-0x70]!`）的 `+0x150`（第 85–86 条，体中段）；直接指向 `0x1705344` 的 B/BL **0 处**、地址取用 0；指向 F 入口 2 处（`0x185f3a0` BL `0x97fa9795`、`0x185f454` BL `0x97fa9768`）；全镜像无 ADRP 到 page `0x1705000`；F 体内无 ADRP、仅保存 x29/x30/x19/x20（帧 112 B）、非叶（6 条 BL）；H0 处机器字 `0x79401660`=`ldrh w0,[x19,#0xa]` → `0x790077e0`=`strh w0,[sp,#0x3a]` → `bl 0x17eecb8`（事件字 `0x18f5`，记录 136 B）；体内对该值**只复制、不判断**，无 `cmp/cbz`、无表/字符串引用 | VERIFIED / host + CODE | host | docs/158 §1.1–§1.8 |
| AF 组合布局（仅编码/算术层面）：`af_core` 重定位至 `0xC781E4..0xC79C0C`（6,696 B），与 wave v4 全部 11 个区段两两无重叠；`0x1705344→0xC781E4` BL=`0x97D5CBA8`（LE `a8 cb d5 97`）；AF `replaces`=`sha256(bytes(6696))`=`8a6de504…b191f2` | VERIFIED / host | host | docs/154 §1/§2/§4 |
| G3 现状：08:27 A（EXIT=127，guest 9 ms）、08:40 B（EXIT=127，83 ms）、08:53/54（EXIT=1，hook 原字校验 `expects [61,6a,40,f9] but guest holds [00,00,00,00]`）、08:57 B（540.54 s 硬上限杀进程，guest 77 ms / 63.9M 指令，0 dump，A 次未跑）——连续 4 轮无有效闭环，已停止盲重试 | VERIFIED-RUN / emu | emu | docs/147 §0/§6 |
| G3 release 前置：`target/release` 无 `fujimod-emulator.exe`（仅 lock/build/examples/incremental，481 个 build 子目录、无 deps）；FreePhysical 三次实测 1.92 / 1.99 / 2.00 GiB，**低于 2.5 GiB 闸门** → release 构建未启动、无 build.log/大小/sha；**G3 唯一一次配额仍 UNSPENT** | VERIFIED-RUN / host | host | docs/159 §1/§3/§5、155 §2 |
| 184 MB 构建实测速率（`E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe`，183,819,550 B，无 `--patch` 空跑）：run1 63 s 到 guest 929.11 ms（**14.75 ms/s**，随后 X3511 停机）；run2 设 `FUJIMOD_SMAPH_CPU=1`+`FUJIMOD_DMP_CPU=1`，142 s 跑满 1951 ms（**13.74 ms/s**，`XP5 end: guest-time-limit`，EXIT=0，无 frontier）；较 1.46 GB debug 的 0.1425 ms/s 快 **≈96–103×** | VERIFIED-RUN / emu | emu | docs/159 §7.2–§7.3 |
| dynarmic 缺失：debug 二进制加 `--cpu-backend dynarmic` 27 s 退出、guest 无推进，报 `cpu_backend=dynarmic requires the Cargo dynarmic feature…`；另 5 个现存二进制（emu-bin、emu-bin-af、emu-new、emu-bin-wave、emu-wave）全部同一报错；CLI 后端优先于 camera json 的 engine（`emulator-cli …:760-766`） | VERIFIED-RUN / emu + CODE | emu | docs/159 §7.1 |
| debug+unicorn 基线（仅对该二进制+后端有效）：09:06 `at_ms=800` 运行 540.54 s 仅推进 guest 77.0 ms（`now` 70,000,000→77,000,000 ns），`timed_out_hard_cap=true`、exit=1、无 `FUJIMOD XP5 end`、dump 不存在 → **0.1425 ms/s**；180 s 仅能到 ≈26 ms guest（3.1%） | VERIFIED-RUN / emu | emu | docs/155 §3、147 §0 |
| G3 v4 预备 TOML：`g3_v4_ready/patch_g3_v4_dual_800.toml` 5 块（core 7114 B@0xf4a000、vg 308 B@0x9000000、frame 452 B@0x9001000 均 at_ms=0；两钩 at_ms=800，4 B 全文照录），sha256 `9412b718…3e4e2f`，可 bit-exact 重放，**未执行**；`camera_vg_smoke.json` 现读 `engine=unicorn` | VERIFIED / host | host | docs/160 §0/§2、159 §6 |

### B. CODE（由指令/源码语义直接定义）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| `replaces` 语义：packer（`crates/recovery/src/ram_patch.rs:128`）对 `[addr, addr+len(payload))` 逐字节算摘要；6862 B 实码 + `replaces=8505875a…`（7114）被拒（exit=1，`got 4b644109…`=sha256(zeros(6862))）⇒ 只有落卡 7,114 B（补 252 零）才能沿用旧 `replaces` | CODE（+ host-run 拒收记录） | host | docs/146 §3 |
| 正确 `x5` 编码：`movz x5,#0x69`（`0xd2800d25`）+ `movk x5,#0x40,lsl #16`（`0xf2a00805`，LE `05 08 a0 f2`）→ `0x400069`；32 位 `w5` 为 `0x72a00805`（LE `05 08 a0 72`）；必须整 4 B 替换（byte0 `0x85→0x05` 且 byte1 `0x00→0x08`），只改 byte0 得 `0xf2a00005`=`movk x5,#0` ⇒ cfg=0x69，引入新错 | CODE | host | docs/148 §4 |
| 若仍按 BL 挂 `0x1705344`：payload 必须 `mov w0,<值>` 后返回 `H0+4`（stock 语义 = `strh w0,[sp,#0x3a]` 那半字），并保存/恢复 x19,x20,x29,x30,sp；x19=x0 后续仍要用，w0 不可乱（x1..x18 之后被重设） | CODE | host | docs/158 §1.9 |
| `af_core` 的 `_start`（`0xF4C000`）是烟雾版：`af_decide(NULL,0,NULL,NULL)`→返 `-1`→写 `0x1B000100 = 0xDEADBEEF^-1`→`b 0xF4C030`（死循环、永不返回），开头 `str x30,[sp,#-0x10]!` 不恢复 ⇒ 需另写保存/恢复现场、装配 `AfConfig`/输入并 `ret` 的适配层 | CODE | host | docs/158 §2.4/§2.6 |
| `af_decide` 若从 `0x9000000` 桥直接 `BL`：偏移 `−0x8387E18` 超 ±128 MiB，须先 ADR/ADRP 装 x16 再 `BLR x16` | CODE | host | docs/154 §2 |
| 桥 I-cache 失效循环（`ic ivau` 64 B 步进）实覆盖末址 `0xf4bbc0`：v4 末端 `0xf4bace ≤ 0xf4bbc0` 完全覆盖（full_cover=True）；v3 基线末端 `0xf4bbca` 超出 10 B（继承现状） | CODE | host | docs/148 §3 |
| core 预算闸判据（`CORE_BUDGET_SPEC` §3）：B1 `L≤P`、B2 `P−L≥0 且 phys margin≥0`、B3 sha 比对为 HARD；B2w `phys margin≤32` 告警；**B4 `L%4==0` 降为 SOFT 告警**（因 P=7114、真实 core 6862 均 `%4=2`，末字节 `0x03`；设硬门会误杀良品，属有意规格偏离，`--strict-align` 可升 HARD）；B5 `e_entry=0x5E1A000` SOFT；Tx `L<1024` 告警 | CODE（host-run 复核） | host | docs/156 §2 |
| `phys margin=6 B` 是布局事实，不随 core 大小变化；replaces 区一旦扩容须同步改 `--patch-region-len` 与该闸门常量；本闸只证打包长度算术不越界，不证装载后没踩 scratch，也不是 G2/G3/G4 的替代 | CODE | host | docs/156 §5 |
| v4 源码独立静态审计（历史快照，编译前）：40 项 **PASS 24 / FAIL 2 / 待定 13 / 偏离 1**；FAIL-1 `LABEL_FONT_5X7: [u8;35]` vs 49 元素（编译阻断，源 docs/136:86 笔误）；FAIL-2 入口偏移不保持、两桥 x16 必须同步——二者均已被实编产物（6862 B、O=0x1708、两桥 308/452 B）证实为已修/已联动；低严重度注记 D2（规格内部冲突）、D4（烟雾写 `0xDEADBEEE`）、D5（`BORDER_COLOR` 未引用）、D6（untrusted 尺寸回绕）、D7（标签底覆盖上/左边框、单矩形渲染） | CODE（静态阅读快照） | host | docs/142 §1/§2.2/§3 |
| 观感数值（源码逐条落实）：layout 4 rect `(723,182,233,50)`（右留 106、下留 49）、`0x400069` 解码 mode=1 Luma / matrix Rec709 / `>>20 = 4`；底色 `src*55/100`、点云 `[46,255,90]`、边框 `[150,130,70]`、标签底 `src*40/100`、字色 `[255,170,60]`、49 个点阵值逐字节一致；绘制顺序 dim_backdrop→边框→点云→标签底→字模；layout 4 为单矩形渲染 | CODE | host | docs/142 §2.1(A1–A15)、136 §2 |
| v4 双桥结果槽语义：`0x1b000100+0`=vg magic、`+4`=rc；`0x1b000120+0`=frame magic、`+4/+8/+0c/+10`=rc/busy/frame counter/reject count；busy 停在 1 = 锁存未释放 | CODE | host | docs/160 §5 |
| 探针轮判读：`control_dump` 读回 `+0`=ctrl0（`0xff990060` 读回值）、`+4`=ctrl1（`0xff9a0068`），`format=(ctrl>>16)&3`；format 2/3 禁按 RGBA 直写；`+8..+15` 为残留不参与判读 | CODE | host | docs/153 §2、157 §4 |
| G3 判读纪律：`0x1b000100` 出现 `efbeadde` 仅称「vg 链路 PASS（EMULATOR ONLY）」；还须 `0x1b000120` 也 `efbeadde` 且 busy=0 才称「H_frame 链路 PASS（EMULATOR ONLY）」；**magic 命中 ≠ 可见波形** | CODE | emu | docs/160 §5 |

### C. INFERRED（推断，未直接观测）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| H0 的 w0 来源链：上游「状态通知函数 `0x1898d60`/`0x1898e4c` 的 int16 形参 w1」→ 14 B 栈参数块 `+0xa`（`sxth`）→ `rec[0x3a]` → `0x17eecb8(0x88, rec)` 136 B 记录（事件字 `0x18f5`）；F 是「记录构造/分发器」，另带回调指针 x1（最终落 `0x1897da0`/`0x1897dc4`） | INFERRED | host | docs/158 §1.5 |
| **G-1 未闭合**：`0x1705344` 只能定性为「被 2 个包装函数调用、把调用方 int16 形参搬进记录缓冲的普通函数体中段读写点」，弱证据、不足以作为 AF 注入点；「改了它焦点会动」仅有旧模拟器记录（CITED，未复跑） | INFERRED（弱证据） | host | docs/158 §1.9/§3 |
| 记录 `0x18f5` 的下游消费者、其是否 AF 控制：未证；F 的 6 个被调常量仅抽样、未逐条穷举 | INFERRED/未测 | host | docs/158 §1.6/§3 |
| 「184 MB 构建是 release」未证：只能说「184 MB 且快 96×」；emu-wave 为 12-21，比 debug（12-22）早一天，patch 地址在其上未验证；速率为无 patch 空跑，带 patch 略降；run1 证明不设 `FUJIMOD_SMAPH_CPU=1` 会在 929 ms 处因 X3511 停机（在 800 ms 之后，会使 VG 侧证据失效） | INFERRED | emu | docs/159 §7.5 |
| T800 = 800 ms / 13.74 ms/s ≈ **58.2 s**（用 14.75 则 ≈54 s），在 `--wall-seconds 420` 内可达、余量约 7×，不属临界（由实测速率线性外推） | INFERRED（线性外推） | emu | docs/159 §7.4 |
| G3 速率退化/停更根因：同里程碑指令数仅 1.035×（61.75M vs 63.91M）但慢约 6×、stdout 在 74 s 后静默 466 s，最可能为宿主/模拟器执行退化或单次 `step()`/`run_window` 未返回；精确挂起点未测；已排除 patch 内容/时机、dump 段数、watch-pcs、camera json 为 77 ms 停更主因 | INFERRED | emu | docs/147 §5 |
| EXIT=127 非模拟器自身行为（main 仅返 0/1/2、全量 grep 无 `exit(127)`、SEH 会打印 `FUJIMOD CRASH:` 而日志无）→ 宿主包装器强行终止 | INFERRED | host | docs/151 §1、144 |
| 180 s 上限下 dump 必为 16 B 全零是构造性的（180×0.1425≈26 ms guest，永远到不了 `0x179f0e8`）；docs/151 §3「180 s 硬停手」前提错误，已改为前置 B1（先出 release）＋B2（release 仍以 `--wall-seconds 420` 为硬上限，guest 进度 <100 ms 即判不可达、永久停手） | INFERRED/CODE | emu | docs/151 §6、155 §3 |
| 观感判读：点云密度 98.3%、列覆盖 100%、亮度分布 G≥200:355 / G 100–199:5604 / G<100:3911 → 呈「宽动态大面积弱信号 + 少量高亮」；底色非平坦推测受 backdrop 计算与叠加顺序影响（未逐像素追证）；「好看/可读」需人眼在 PNG 确认 | INFERRED | host | docs/152 §3/§4 |
| 点云精确 `(46,255,90)` 为 0 px 属预期：点以非 0/1 alpha 权重混合写入，palette 是混合基色而非最终像素值；全部 9,870 px 均为 backdrop↔palette 通道级混合；最近调色板点 `(830,184)` rgb(53,243,92)、linf=12 | INFERRED | host | docs/152 §3/§4 |
| format 1 = `VG_sRGBA_8888`、stride 4248 为 host 静态推导（docs/111），真机未读回；真机 format 未知 | INFERRED | host/DEV | docs/153 §2 |
| docs/160 §4「420 s 是赌 release ≥13×」的顾虑已被 184 MB 实测 ≈13.7 ms/s 缓解（见 A/C 上两行）；但 `--dump`/`--patch`/`--seconds`/`--wall-seconds` 拼写取自 debug 版 `--help`，release `--help` 未核对；G3 若开打须按 docs/159 §7.5 四条口径（profile 未证、版本漂移、必须设 SMAPH 变量、速率含 patch 会降） | INFERRED | emu | docs/160 §4、159 §7.5 |
| 当前唯一前路 = 先上真机探针轮读 control 字 → 判 format（0/1 才可试 v4 raw/RGBA 路径，2/3 止步）→ 再上 v4 波形卡；G3 若最终不可达，v4 卡可信度边界维持「G1/G2 + 桥核绑定 + 独立字节审计，均 host 静态」 | INFERRED（决策） | DEV | docs/153 §0/§2、151 §4、155 §8 |
| AF 组合卡：三挂钩仅编码层面可共存；G-1..G-6 为设计缺口（非打包问题）⇒ 组合卡不具备构建条件，T3 单钩 AF 验证卡未过之前不得构建 | INFERRED | host | docs/154 §2/§3/§5 |

### D. 未测

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| **真机 X-H2S 全部未测（无真机）**：SD 引导、钩子是否执行、control 字读回、format、RGBA 写入、OSD 消费、肉眼可见波形；**G4 真机可见 = NOT_RUN** | 未测 | DEV | docs/146–150、152、153、157 文首硬声明 |
| **G3 模拟器执行 = NOT_RUN**（对 v4 双钩卡与探针卡均未跑）；G3 唯一一次配额 UNSPENT；docs/147 4 轮盲重试已停，运行时闭环无任何证据 | 未测 | emu | docs/150 §4(4)、155、159 §5、160 |
| `0x9000000`/`0x9001000` 是否可执行、`ldr 0xff990060`/`0xff9a0068` 是否触发异常、`0x1b000100:16` 读回通道在真机侧有无成功先例 | 未测 | DEV | docs/157 §5 |
| 结果槽 `0x1b000100..108`、`0x1b000120..140` 的 stock 运行期 RAM 未用性；两桥写槽是否与运行期缓冲冲突 | 未测 | DEV/emu | docs/150 §4(1)、149 §5 |
| `enable(+0x14)=0` 默认透传、节流策略、H_vg 与 H_frame 双桥并发互斥（含重入与栈/寄存器保存） | 未测 | runtime | docs/146 §7、150 §4(2) |
| control 字 `0x400069` 的 layout=4 / Rec.709/Luma 语义、format 2/3 禁写、OpenVG surface→OSD 交接（B1）、C4 画布是否真被消费 | 未测 | DEV | docs/150 §4(3)、149 §5 |
| 钩点 SP 是否 16 B 对齐、16 B 栈对齐、D/I-cache 一致性、watch-pc、异常路径、SP 保存 | 未测 | DEV/emu | docs/142 §2.2(B10)、148 §7、150 §4(4) |
| v4 AArch64 二进制渲染行为/逐字节 parity：参考画布来自 Python 参考模型，不是 `wave_core.bin` 实测；二进制与模型一致性仅由 host_parity + 静态门承担（L2 VERIFIED-RUN = 0） | 未测 | host/emu | docs/152 §5、156 §5 |
| 参考画布渲染的有状态 scratch（179,177 words）在复用场景下的幂等性 | 未测 | host | docs/152 §5 |
| 探针卡/波形卡上机后的四级判据 a–d 任一级结果；hook 是否执行、能否读到 `0x1b000100` | 未测 | DEV/emu | docs/153 §4、157 §5 |
| AF：G-1 调用者与触发时机（未设计）；G-2 `AfConfig`（68 B）来源；G-3 `AfOutput`（64 B）消费者；G-5 与 wave 时序耦合；G-6 回滚路径 | 未测/未设计 | host/DEV | docs/154 §3、158 §3 |
| `0x17eecb8` 下游消费者、记录 `0x18f5` 真实语义、F 的 6 个被调常量穷举、`af_decide` 内部数组逐字节区间归属 | 未测 | host | docs/158 §3 |
| 7.30→7.31 地址重定位：仍不可平移（差 19,073,738 B）；v4 未做 7.31 映射 | 未测 | host | docs/153 §1（沿用 §3 U11） |
| 真机 MMU/页表对 `0xff990060` 读权限、D-cache 一致性、CRC/watchdog、严格 VSYNC 与 enable 标志 | 未测 | DEV | docs/153 §1/§4（沿用 U9/U10） |
| 「改了 H0 焦点会动」的机理；旧记录 docs/41/47/51 本轮未复跑 | 未测 | emu | docs/158 §1.9 |

### E. 已证伪（含旧结论作废原因）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| **旧预览桥 `x5` 编码错误**：`wave_core_v4/bridge_preview/wave_vg_bridge_v4_preview.bin`（308 B，sha256 `116e774a…c7985739`）`@0xB8=0xf2a00085` = `movk x5,#4,lsl #16` → 合成 `cfg=0x00040069`（log_profile=4 Formulax / layout=0），**不是**规格 `0x400069`。正确 `movk x5,#0x40,lsl #16`（`0xf2a00805`）；已标 `SUPERSEDED / INVALID CONFIG`（未删）并整字订正重编为 `v4_card/wave_vg_bridge_v4.bin`。作废原因：编码得到错误 config。（任务书写作「D 类」；本台账 A–F 字母中 D=未测，「已作废」按语义列本节 E） | 已证伪/作废 | CARD | docs/148 §4、146 §2.1、149 §4(N0) |
| 作废产物：`v4_card/card_out/`（旧预览桥 + v3 frame bridge）、`v4_card/card_out_v4_final/`（manifest 文件名不匹配，字节同终卡）——均保留未删、不得使用；终卡为 `v4_card/card_out_v4_r2/` | 已证伪/作废 | CARD | docs/146 §7 |
| 任务书 Hook2 `0x95e184a2`：反解为 `0x9000200`（v3 frame 目标），不是 `0x9001000`；v4 正确为 `0x95e18822`。旧版 CLI（docs/146）把 `0x95e184a2` 当期望值随之作废 | 已证伪 | CARD | docs/150 §2、146 §2.3、149 §2 |
| 口算「6862 = `0x1AD6` → 末端 `0xf4bad6`、余量 250 B」错（`0x1AD6` 实为 6,870 B）；实为 `0x1ACE` → `0xf4bace`、余 258 B | 已证伪（勘误） | host | docs/148 §3 |
| 「原版 CLI 无法接受 v4 卡」（25/9/0 exit=1）不是卡缺陷，而是闸门写死 v3 常量；已被 docs/149 `--profile-json` 扩展取代（34/0/0），旧 9 项 FAIL 记录仅留作过程证据 | 已作废（闸门过期常量） | host | docs/146 §6、149 §2 |
| **「dynarmic 换个后端就行」**：现存 6 个 fujimod 二进制全部缺 dynarmic feature（命令行报错退出、guest 无推进），须重编译且受内存闸门阻塞 → 本轮不可行 | 已证伪 | emu | docs/159 §7.1 |
| **「G3 需 ≈5,616 s ≈94 min、本机不可达」（docs/151 §6、docs/155）部分作废**：0.1425 ms/s 只是 1.46 GB debug + unicorn 后端的速率；184 MB 构建实测 13.74–14.75 ms/s（≈96×）、T800≈58 s 在 420 s 内可达。作废范围仅限「不可达」的推广；0.1425 数值对其原二进制仍成立 | 部分作废（已修正） | emu | docs/159 §6/§7.4/§7.5 |
| docs/151 §3「180 s 硬停手、用 release 可跑」前提错误（无 release 版；180 s 数学上仅到 ≈26 ms guest、dump 必全零），已由 §6 两段式（前置 B1/B2）取代 | 已作废 | emu | docs/151 §6、155 §3 |
| docs/153 §4(a) 把探针轮成功判据写成 `magic=0xDEADBEEF` 错：`control_dump.bin` 不写 magic（`check_dump.py` 亦注 `no magic`），判读以 §2 为准（`+0/+4` 非全零且语义应为 control 读回值） | 已证伪（文本） | DEV | docs/157 §4 |
| docs/115 §1「48 B = 11 指令」错，实为 12 条（10 功能 + 2 个 ret）；读回长度 docs/153 §2 写 16 B、docs/115 写 8 B —— payload 只写 8 B，`+8..+15` 为残留，读 16 B 安全但不参与判读 | 已证伪（文本） | CARD | docs/157 §4、105:35 |
| docs/136:86 `LABEL_FONT_5X7: [u8;35]` 为笔误：字面量实为 49 个 u8（7 字符×7 行），测例断言 35 同错；实现线照抄曾致编译阻断（docs/142 BUG-1），终产物 6862 B 表明已修为 49、体积估算 +14 B | 已证伪（规格笔误） | host | docs/142 §3 BUG-1、148 §0 |
| 「`af_core.bin` 可直接放 `0xC781E4` 挂 H0」不成立（`_start` 为烟雾入口：死循环、不恢复现场） | 已证伪 | host | docs/158 §2.6 |
| 「直接换 v4 bin 到 v3 桥（仅改 x5 或保留 x16=0xf4b83c）即可」被证伪：v4 O=0x1708 ≠ v3 0x183c，两桥 x16 必须同步（N1 实测 B2.3 FAIL）；docs/136:122「bridge 仅改 x5」不完整 | 已证伪 | CARD | docs/142 §1 FAIL-2、148 §5(N1) |
| docs/136 §3.1 字面「`broadcast_ire` 编译期保留以便 A/B 切换」与 v4 实现冲突：v4 已删 `draw_broadcast_ire_scale` 及表，bit7 成纯 no-op，失去运行期 A/B；以 §3.3 路径 1 为准 | 已证伪（规格内部冲突） | host | docs/142 §3 D2 |
| 体积静态估算 v4 ≈6,356–6,600 B（docs/140 §1.2、docs/142 C4 6.4–6.6 KB）→ 实测 **6,862 B**（估算偏低） | 已修正（估测作废） | host | docs/148 §0、140 §1.2 |
| 入口偏移静态预估「`0x1450..0x15c0`（docs/142 C5）／`0x1450..0x1600`、约 `0x1561`（docs/140 §1.2）」→ 实测 **0x1708**（超出预估上界） | 已修正（估测作废） | host | docs/148 §0、142 §2.3(C5) |
| G3「`at_ms=800` 补丁内容/时机、dump 段数、watch-pcs 或 camera json 导致 77 ms 停更」已证伪（payload `at_ms=0` 已成功打印 `FUJIMOD patch: 0x9000000 … at 0`；同 camera json 于 12-23 两次成功） | 已证伪 | emu | docs/147 §5 |
| docs/154 §1 W2 行把 scratch 窗口 `[0xF4BBD0,0x1269468)` 长度写成 3,268,760 B，算术笔误；按端点与 docs/142/150/156 口径应为 **3,266,712 B**（=816,678 u32 = 1062×769×4） | 已证伪（算术笔误） | host | docs/154 §1 vs docs/150 §3(4.1) |

### F. CITED（外部/社区，禁止外推）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 「dynarmic 是 JIT，同类 AArch64 负载通常快一个数量级以上」——外部/常识性陈述，本机未验证（feature 缺失，见 E）；docs/159 明确标为假设，**禁止外推为「换后端就能过 G3」** | CITED（假设，禁外推） | emu | docs/159 §6 |
| 「改了 `0x1705344` 焦点会动」仅引旧模拟器运行记录 docs/41、docs/47、docs/51（本轮未复跑）；其机理（记录 `0x18f5` 下游是否 AF 控制）未证 | CITED（内部历史，未复跑） | emu | docs/158 §1.9 |
| 注入通路可用（`--patch patch-hook-800.toml` 曾在模拟器得 `magic=0xDEADBEEF`，docs/99 §5 `run-diag3c`）为内部历史 VERIFIED-RUN，本轮未复跑，不代表 v4 卡 | CITED（内部历史，未复跑） | emu | docs/151 §1、147 §3 |
| 7.30 固件与地址基线（Ver.7.10 等官方条目见 §7）之外，本轮未新增外部/社区来源；本章所有数值均出自 docs/136–160 的本机产物与实测日志 | CITED（无新增外部来源） | — | docs/136–160 |

### G. 与既有条目冲突/易误读处（只登记，未改写上文）

1. **§2 `0x1705344` 行「H0，AF 链 BL 落点…｜模拟器已证」**：v4 结论为该地址只是普通函数 `0x17051f4` 体中段的 `ldrh→strh` 搬运点，无任何 B/BL 直指该地址，G-1 未闭合；「AF 链 BL 落点」定性过强。旧模拟器记录只证「改后焦点会动」的现象（CITED、未复跑、机理未证）。
2. **文首订正行「现行 bridge 为 304 B / 76 指令、SHA 421c8a09…」与 §1 M11 同**：该长度/sha 是 v3 基线；v4 候选桥为 308 B / 77 指令 `c0d03d9f…`（卡 `card_out_v4_r2`）。二者并存，建议主 agent 补标「v3 现行／v4 候选」及 v4 core 6862 B。
3. **§1 M3「`wave_core.bin` 7114 B…逐 bin parity」**：7114 B 仅指 v3（`wave_core_nostd`）；v4 实测 6,862 B（落卡补零至 7114 B）。
4. §2 `0x9000000` 行与 §5 产物索引只列 v3 路径，未含 v4 卡、frame 桥 `0x9001000` 与结果槽 `0x1b000120`：属缺项，不冲突。
5. §3 U 清单 U1/U4/U5/U6/U9/U10/U11 与 §6 第四级仍为未测，与 v4 结论一致，无需改。

### 附. 本轮材料索引（只读引用，作用域速查）

| 文档 | 主题 | 最高证据等级 | 边界 |
|---|---|---|---|
| docs/136 | v4 观感规格（rect/config/字模/体积） | CODE（规格） | 含 `[u8;35]` 笔误，见 E；真机未测 |
| docs/140 | v4 逐文件集成计划 | CODE + 静态 VERIFIED | 体积/入口预估已作废，见 E |
| docs/142 | v4 源码独立静态审计 | CODE（静态阅读） | 编译前快照；FAIL-1/2 已被实编产物闭合 |
| docs/146 | v4 双钩卡打包与 G2 | VERIFIED（CARD 静态） | G2 34/0/0 为内存注入 profile；G3/G4 NOT_RUN |
| docs/147 | G3 at_ms=800 超时根因 | VERIFIED-RUN / emu | 4 轮停手；根因 INFERRED |
| docs/148 | 桥核绑定门 + 旧预览桥 x5 发现 | VERIFIED / host-run | selftest 8/8；不替代 G3/G4 |
| docs/149 | 原版 CLI v4 profile 扩展 | VERIFIED / host-run | 只做参数化，不内嵌绑定门 |
| docs/150 | v4 卡独立字节审计 | VERIFIED（CARD） | 16 PASS；G3=NOT_RUN、G4=NOT_RUN |
| docs/151 | G3 一次性策略 + §6 勘误 | CODE/INFERRED | §3 的 180 s 前提已作废 |
| docs/152 | 参考画布预览与像素审计 | VERIFIED-RUN / host（Python 模型） | 非 AArch64 二进制、非真机 |
| docs/153 | 真机 SOP v4 | 未测（全部步骤） | 探针轮→format 门→v4 卡；§4(a) magic 文本已证伪 |
| docs/154 | wave v4 + AF 组合规划 | VERIFIED（host 算术） | 组合卡不具备构建条件；W2 长度笔误 |
| docs/155 | G3 最多一次：BLOCKED | VERIFIED-RUN / host+emu | 配额 UNSPENT；94 min 结论部分作废 |
| docs/156 | core 增长余量机器闸 | VERIFIED-RUN / host | 只证长度不越界 |
| docs/157 | 探针卡最终交付 | VERIFIED（CARD）+ G2 22/0/0 | 待上机；不写 magic/像素 |
| docs/158 | H0 调用图 + af_core 段表 | VERIFIED / host + CODE | G-1 未闭合；G-4 闭合（5,616 B 栈、无 bss） |
| docs/159 | G3 release 前提 + 184 MB 加速 + dynarmic | VERIFIED-RUN / emu | profile 未证、版本漂移；EMULATOR ONLY |
| docs/160 | G3 v4 TOML 预备 | VERIFIED / host | 未执行；release `--help` 未核对 |


---

## 2026-12-29 追加 — combo 档 G3 模拟器闭环（来源：docs/242）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| combo 桥 468 B 经 rustc 独立复现，SHA256 a5cd33f0…0aab 与 `bridge_v5_combo.bin` 相同；`combo_bridge_rustc.bin` 468 B；rs↔bin 117/117 | VERIFIED | host | docs/242 §1.1 |
| `card_out_v51_combo` 已打包（ffboot SHA ec5d7436…09b3d5）；G2 静态 PASS=6 FAIL=0 NOT_RUN=2，卡级 PASS=4 FAIL=0 NOT_RUN=0，verify_card 34/0/0 | VERIFIED-RUN（host/CARD 静态） | host | docs/242 §1.2，combo/gates_verified_2026-12-29/ |
| 2026-12-29 一次 G3 模拟器 run：exit 0，276 s，stop_reason guest-time-limit；`0x1b000100` magic=0xdeadbeef rc=0；enter=27，geom_zero=27；w/h/stride=0；`0x1b000260` ctrl0=0，`0x1b000264` ctrl1=1，`0x1b000268` both_zero=0 | VERIFIED-RUN | **emu only** | docs/242 §2，combo/run_g3_combo/analysis.txt |
| 模拟器证实新增 ctrl 三槽 `0x1b000260..0x26b` 可写、「两条 MMIO ldr → str」执行；真实 X-H2S 的 ctrl 值/是否异常/页可写/format/显示仍全部未测 | VERIFIED-RUN（仅模拟器）；真机未测 | emu / DEV | docs/242 §2-§3 |
| G3 画布相对 seed 差 11650 像素，bbox (723,182)–(955,231)；与 observe run_observe3 相比另有 47 像素不同，非逐字节一致，原因未查 | VERIFIED-RUN | emu only | docs/242 §2.2 |
| 更正：docs/241 中「rustc NOT_RUN、卡不存在、G2 卡级与 G3 未跑」是 2026-12-28 历史状态，现由 docs/242 更新；真机门未改变 | 状态订正 | host/emu | docs/241 顶部订正、docs/242 |
| qwen3.5-flash 子代理的假 PASS/假编译/false git push 产物已隔离至 cache/tmp/_polluted_qwen_2026-12-28；不得引用为证据；verify_combo_card.py 的 md 未定义崩溃以 raw instruction match 修复 | 已证伪/修正 | host | docs/242 §1.2 |

---

## 2026-12-29 追加 — AF 主线恢复与外部线索静态复核（来源：docs/244）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 外部仓库 `arrebolmedia/xh2s-cine-mod`（2026-12-28 创建）给出 X-H2S 7.30 的 Fix1/Fix2 字节假设；其说明明确效果未在模拟器/真机验证 | CITED | 外部仓库/社区 | docs/244 §1 |
| 本地 7.30 OS 镜像 `stream-00300274_os.bin` SHA-256 `a32a90b7…06c16` 在 `0x17021fc`、`0x17024a0` 为 `0x52919415`，在 `0x17024c0` 为 `0x52919400`；APP 镜像 `stream-00840274_app.bin` SHA-256 `86c8c9f0…64f` 在 `0x3448360` 为 `0x540000e0` | VERIFIED（仅旧字/位置） | host 只读字节 | docs/244 §2.1 |
| Capstone 确认 OS 三处为 36000 (`0x8ca0`) 的 MOVZ；外部新字 32000 只完成编码推演，未应用 | VERIFIED（指令解码）/未测（效果） | host 静态 | docs/244 §2.2 |
| Fix1 `0x3448360 b.eq 0x344837c`：NOP 后直落 `0x3448364` 的 `[ctx+0x3408]` 计数路径，绕过 `0x344837c..0x3448394` 检查；该状态位的业务含义未证 | INFERRED（本地反汇编，非模拟器） | host 静态 | docs/244 §2.3 |
| Fuji Rumors 所述 15.9→20.1→24.0 测量/秒等来自 **X-S20** 社区实验；不是 X-H2S 结果，未在本项目复现 | CITED | 社区他机（X-S20） | docs/244 §3 |
| 用户 m01671 将当前主线优先级改为波形图 + 对焦/追焦优化；原 combo `ctrl format` 与 F3 guides 计划降为历史待办/备选 | 用户指令 | 本项目计划 | docs/244 §5 |

**本轮无新增模拟器、无新卡、无真机、无固件/DAT 修改。**

---

## 2026-12-29 追加 — AF Fix1 的 ctx / 事件块静态追踪（来源：docs/245）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| `ctx` 基址 `0x4b13620`（`adrp 0x4b13000` + `#0x620`）；Fix1 计数/门限字节 `[ctx+0x3408]` 绝对地址 `0x4b16a28`；`0x3447d40` 清的两个大块 `0x4b15790`/`0x4b15b40` 是其它全局表，不是 ctx 内字段 | VERIFIED（地址/指令） | host 静态只读 | docs/245 §0.1、§4 |
| `0x34470b4` 返回 1 iff `u8[P+0xc] <= u8[ctx+0x3408]`，`P=[ctx+0x3468]`；handler `0x3447c48` 的 event 0x17d1 分支把 `[ctx+0..0x28]` 六个 qword 复制到 `ctx+0x3458..0x3480`，因此 P/Q/R 不是 handler 内的立即数 store | VERIFIED（指令）/ INFERRED（字段用途） | host 静态 | docs/245 §0.2–§3 |
| `P=[ctx+0x3468]`、`Q=[ctx+0x3478]`、`R=[ctx+0x3480]`；event 0x17de 把 `[Q]→[R]`、`[Q+6]→[R+4]`、`[Q+7]→[R+8]`、`[ctx+0x3460+0x28]>>2→[R+0x10]` 后调用 `0x34476b8`；更新泵从 P/Q/R 读表项 | INFERRED（仅局部控制/数据流） | host 静态 | docs/245 §3 |
| `0x34471f8` 把调用者给出的 0x24 B 复制到 `ctx+0x3414` 并发 event 0x17d7；`0x3447150` 构造 16 B 事件包并 `bl 0x17eecb8` | VERIFIED（指令）/ INFERRED（event 编号） | host 静态 | docs/245 §0.4 |
| `[ctx+0..0x28]` 写者、P/Q/R 业务名、`P+0x169a0` 的 `w1==2` 语义在当时未证（**写者已由紧邻的 docs/246 追加条目补正；业务名与 w1==2 仍未证**）；未应用补丁、未打包/运行模拟器 | 未证 / 无运行时证据 | host 静态 | docs/245 §0、§5 |

**本轮只读 Capstone；无模拟器、无新卡、无真机、无固件/DAT 修改。**

---

## 2026-12-29 追加 — AF ctx 头块直接访问与 raw 字面量有界扫描（来源：docs/245 §6）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| Capstone 单遍线性常量追踪（APP，span `0x30`）捕获 `ctx[0..0x30)` 21 条直接访问，全为读、写0；含已知字段读取正例 `0x34470bc R ctx+0x3468`、`0x34470c8 R ctx+0x3408`。span `0x3500` 校准跑得171条含已知正例 | VERIFIED（脚本输出/有界方法） | host 静态 | docs/245 §6.1–6.2；`scan_ctx_direct.py` SHA-256 `63608f47…ab2e1` |
| 同一 APP 扫描的 x0..x7 常量调用实参候选9条，均在 `ctx+0x2170..ctx+0x34c8`，0条落在 `ctx[0..0x30)`；OS/lazy 同法（span0x30）均0条；三段镜像未找到指向头块的对齐8-byte raw字面量 | VERIFIED（有限范围负结果） | host 静态 | docs/245 §6.2；`scan_ctx_direct.out.txt` SHA-256 `15d67b02…1cfd`；OS/lazy 输出 SHA-256 `466e1e95…3b0ac` |
| 上述负结果仅限直接常量追踪/对齐 raw word；不建 CFG、不追寄存器 spill/reload、索引寻址、描述符成员/指针别名、运行时地址。不能称“无写者”，不能称 ctx 头块恒为零 | 方法限制 / 未证 | host 静态 | docs/245 §6.1、§6.3 |
| 下一步由继续 grep 直接写者转为查 event 0x17d1 发送/参数来源与间接指针别名；仍不应用补丁/打包/模拟器/真机 | 计划 | host 静态 | docs/245 §6.3 |

**本轮只读 host 静态扫描 + 台账同步；未改固件/DAT，未生成补丁或卡，未运行模拟器、未触真机/真实 SD 卡。**

---

## 2026-12-29 追加 — AF Fix1 event 0x17d1 写者链（来源：docs/246）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| handler `0x3447c48` 入口把 `[sp+0xa8]=ctx=0x4b13620`，接收循环把 `sp+0xa0` 消息头传给 OS `0x17eeee8`；该函数对 `len != 0` 调用 `0x17f20c8(dest=[头+8]=ctx, src=内核消息内联 payload, len=0x30)`，再返回 handler；这是 `ctx[0..0x28]` 的静态写链。OS copy helper 的 memcpy 语义为 INFERRED（有字节/字/8B复制循环），未运行 | VERIFIED（指令与数据方向）/ INFERRED（API语义） | host 静态，OS/APP 7.30 | docs/246 §0、§3；`event17d1_chain.txt` SHA-256 `48fd0fe8…3e3ad` |
| 发送 wrapper `0x345aeec` 将 x0..x5 六个 qword 写到栈 payload（`sp+0x10..0x38`），构造 event=`0x17d1`、queue=`0x65`、len=`0x30` 消息并 `bl 0x17eecb8`；返回 0 表示 enqueue 返 0，否则返 0x86。APP 全镜像线性扫立即数 `0x17d1` 得7条：旧 handler 比较1、新 wrapper 1、5条 udf 噪声 | VERIFIED（指令/分支） | host 静态 APP | docs/246 §1–§2；`event17d1_immediates.txt` SHA-256 `30548b59…67be6` |
| wrapper `0x345aeec` 的对齐 B/BL 直接引用=3（`0x32e0e70`、`0x3327a9c`、`0x33f6250`），B=0、对齐 qword 字面量=0。调用者函数入口经第9轮 CFG 订正为 `0x32e0a5c`、`0x33275b8`、`0x33f5e24`；**旧记 `0x332672c`、`0x33f5188` 作废**。每处实参为若干 APP 可执行代码入口/对象或配置指针（x0..x5 全表在 docs/246 §2.2），具体业务对象名未证 | VERIFIED（直接引用/实参寄存器；入口归属已订正）/ INFERRED（对象角色） | host 静态 APP | docs/246 §2.2；docs/247 §1–§2；`xrefs_wrapper17d1.txt` |
| 六 qword 映射：x0→`ctx+0x3458`、x1→`+0x3460`、x2→`+0x3468=P`、x3→`+0x3470`、x4→`+0x3478=Q`、x5→`+0x3480=R`；故 P/Q/R 是事件提交者在 message payload 中传入的参数/指针，不是 handler 本地常量 | VERIFIED（复制指令）/ INFERRED（字段业务） | host 静态 | docs/245 §0.2；docs/246 §0、§3.6 |
| 订正 docs/245 §6：当时 APP 线性扫描 21 条读/0 写与 raw qword 0 命中仍是其有限口径的结果，但不能再说写者未知或头块疑似只读/恒零；写入发生在 OS 的拷贝 helper 中，因 handler 提供 destination=ctx 触发。仍不能把静态链说成已运行事件或 AF 改善 | 旧解释被新证据补正；AF效果未测 | host 静态 | docs/246 §4 |

**本轮只读 host 静态反汇编（APP+OS）+ 台账同步；未改固件/DAT，未生成补丁或卡，未运行模拟器、未触真机/真实 SD 卡。**

---

## 2026-12-29 追加 — AF Fix1 调用者 CFG 边界订正与直接父调用（来源：docs/247）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 撤回 docs/246 的 call→入口邻接配对：CFG 验证三真实 caller 入口为 `0x32e0a5c`、`0x33275b8`、`0x33f5e24`；旧记 `0x332672c`/`0x33f5188` 均不到达对应 wrapper `bl`，它们是别的函数；首次线性 ret 不构成函数终点 | VERIFIED（直接 CFG）/ 旧归属作废 | host 静态 APP | docs/247 §0–§2；`event17d1_caller_cfg_summary.txt` SHA-256 `31c5bb53…ba97` |
| caller1（279可达地址，唯一 ret `0x32e0e84`）与 caller2（320，唯一 ret `0x3327ab4`）在直接 CFG 中删除 wrapper 调用后没有正常 ret 可达，即所有正常返回经过事件调用；caller3（288）不满足：入口需 `u32[x0+0x10/x14/x18]` 全非零，否则 `0x33f5e4c→ret 0x33f5e54`，后续经 `0x33f6264→0x33f537c` 另有旁路返回 | VERIFIED（host 静态 CFG 路径）；不证运行时一定调用或 AF 效果 | host 静态 APP | docs/247 §0、§2；`analyze_event17d1_callers.py` SHA-256 `bd3ab74e…baf3d7c` |
| APP 对齐 B/BL/qword 到三个真实入口：caller1 BL `0x32c0b30/0x32c0c64/0x32c10b8`，caller2 BL `0x32c2d98/0x32c2e7c`，caller3 BL `0x33f62c8/0x33f6aa4`；均无 B/qword。父调用前有状态/字段存值：caller1 三处写 `u16[0x4b1909e]=6`，caller2 两处写 `u16[0x4b190a8]=3`，caller3 父点见 docs/247 §3.1；仅静态指令邻接 | VERIFIED（直接引用/邻接指令）；状态值语义未证 | host 静态 APP | docs/247 §3.1；`refs_real_caller_entries.txt` SHA-256 `b0f14e54…68cba4` |
| x0 三入口为代码入口样：`0x32df608` 开头分配调用样（`w0=0x40; bl 0x185bf0c`）；`0x33254f0` 设 `w0=0xf9,x1=0,x2=0; bl 0x329d20c; ret`；`0x33f537c` 经 `0x33f4fa0` 取对象并置 `w0=0xad,w2=0x20; bl 0x33f4e84`。常量与 helper 业务角色未证，不能解释为 AF/模式枚举 | VERIFIED（起始指令形态）/ INFERRED（用途） | host 静态 APP | docs/247 §3.2 |

**本轮只读 host 静态 CFG/引用扫描 + 台账订正；无固件/DAT改动、无补丁/打包、无模拟器、无真机。**

---

## 2026-12-29 追加 — AF Fix1 41 行分发表与父调用链结构闭合（来源：docs/248）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| `0x32a0b70` 是 41 行（索引 0..40）并行表调度器：读 `x24=[0x3789c10+row*8]`（记录字节表）、`x25=[0x3789a70+row*8]`（主 handler 表）、`x23=[0x3789d58+row*8]`（续 handler 表）与 `w19=u16[0x4af3f38+row*2]`、`w26=u16[0x3789bb8+row*2]`、`w27=u16[0x4b19068+row*2]`；调 `0x3328570(row,w27,w19)`，主索引 `u8[x24+2*((w19*w26+w27)&0xffff)]` 查 x25，续索引 `i8[+1]>0` 查 x23，否则 `-w1` 写回 `u16[0x4b19068+row*2]` | VERIFIED（逐条指令）；helper 语义与运行时状态未证 | host 静态 APP | docs/248 §1；`0x32a0b70..0x32a0c92` Capstone 手读 |
| 第 27 行 `x24=0x3786e50`、`x25=0x3787090`（P1，48 槽含 2 个前导 0）、`x23=0x3787210`、`w26=0xf`；第 32 行 `x24=0x3784598`、`x25=0x37846a8`（P2，30 槽含 2 个前导 0）、`x23=0x3784798`、`w26=0x9`。P1/P2 不再是孤立指针簇，而是该调度器对应行的主 handler 表 | VERIFIED（元数据字节 + 表结构） | host 静态 APP | docs/248 §2；旧索引 14/18/24、15/19 为未计前导零的旧坐标，已统一改按含零基址 |
| docs/247 的 5 个 caller1/caller2 直接父 BL 调用点 +8 精确命中 P1/P2 表项且均为标准函数序言：`0x32c0b30+8=0x32c0b38=P1[17]`、`0x32c0c64+8=0x32c0c6c=P1[21]`、`0x32c10b8+8=0x32c10c0=P1[27]`、`0x32c2d98+8=0x32c2da0=P2[18]`、`0x32c2e7c+8=0x32c2e84=P2[22]`；扫描 41 行 x24/x25/x23 子表前 0x100 B 无其它命中，caller3 两父点未命中 | VERIFIED（反汇编 + 表项字节） | host 静态 APP | docs/248 §0、§3；局部反汇编 `0x32c0b20..0x33f6ac4` |
| 第 27 行记录 `0x3786e50..0x3787090`（576 B）偶数字节含主索引 17/21/27 各 1 次；第 32 行 `0x3784598..0x37846a8`（272 B）含 18/22 各 1 次。即静态字节层面这 5 个 handler 可达，但运行时是否命中、业务语义与 AF 效果未证 | VERIFIED（字节统计）/ INFERRED（可达语义） | host 静态 APP | docs/248 §0、§3 |
| APP 对齐 B/BL 到 `0x32a0b70` 共 741 处 BL（B=0），直线窗口候选 w0 覆盖行 0..40；`0x1b`(27)=19 次、`0x20`(32)=15 次，仅为句法候选非 CFG 证明 | VERIFIED（对齐直接引用）/ 有界线性统计 | host 静态 APP | docs/248 §4；`analyze_dispatcher_rows.py` SHA-256 `22a7e460…bbc`、`dispatcher_row_callsites.txt` SHA-256 `597dcd1e…f181` |

**本轮只读 host 静态反汇编 + 字节统计与台账同步；未改固件/DAT、未生成补丁/卡、未运行模拟器、未触真机或真实 SD 卡。**
## 2026-12-29 追加 — 41 行分发表状态字写者、状态转移与布局因果订正（来源：docs/249）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 订正 docs/248：`0x3328570` 是单条 `ret` 空操作 stub（首 4 字节 `c0035fd6`，全 APP 唯一直接引用 `0x32a0bfc`，x30 已由调度器序言保存恢复），对状态机无副作用；状态计算从 `0x32a0c00 madd w19,w19,w26,w27` 开始 | VERIFIED（字节 + 反汇编） | host 静态 APP | docs/249 §1；订正 docs/248 §1「helper 语义未证」 |
| 三张 u16 表：w19 表 `0x4af3f38` 与 w27 表 `0x4b19068` 镜像初值全 0（BSS 运行时初始化），步长表 `0x3789bb8` 41 项全非零、row27=`0xf`/row32=`0x9` 且无写者；变址读取见 `0x32a0bd4/0x32a0bec/0x32a0be0` 与状态快照 `0x3328524/0x3328534` | VERIFIED（初值/读取指令）/ 有界线性（写者） | host 静态 APP | docs/249 §2、§5；`analyze_dispatcher_state.py` SHA `ccf52f54…ecf3`、`dispatcher_state_accesses.txt` SHA `9d034c66…8b64` |
| 逐行 `strh` 写者候选（非 CFG）：row27 w19 `0x4af3f6e` 19 处、w27 `0x4b1909e` 68 处；row32 w19 `0x4af3f78` 15 处、w27 `0x4b190a8` 22 处；w27 表 41 行由 `0x32a8020..0x32a80c0` 清零；调用前如 `0x32a6c28..0x32a6c3c` 写 w19=18、`0x32a74f4..0x32a750c` 写 w19=14，证实 `w0=0x1b/0x20` 是表行号 | VERIFIED（局部指令）/ 有界线性（全表写者） | host 静态 APP | docs/249 §2；局部反汇编 `0x32a1030..0x32a80c0` |
| 记录表反推命中 5 个 P1/P2 handler 的 `(w19,w27)`：row27 `idx=0x5d`→P1[17]=`0x32c0b38`（(5,18)/(6,3)）、`0x7c`→P1[21]=`0x32c0c6c`（(7,19)/(8,4)）、`0xb2`→P1[27]=`0x32c10c0`（(11,13)）；row32 `idx=0x31`→P2[18]=`0x32c2da0`（(4,13)/(5,4)）、`0x4b`→P2[22]=`0x32c2e84`（(7,12)/(8,3)）。实际高 w19 写者组合走 `P1[44]=0x32c1568`/`P2[29]=0x32c2fbc`（`mov w0,#3; ret`）；5 个 handler 均写回 `w27[row]`，默认 `mov w0,#2` 提示 `2` 可能是状态机默认返回码（业务语义未证） | VERIFIED（字节 + 反汇编）/ INFERRED（返回码语义） | host 静态 APP | docs/249 §3；`analyze_dispatcher_transitions.py` SHA `4b3ec103…a738`、`dispatcher_transitions.txt` SHA `9423fd70…f91e7` |
| 因果订正 docs/248 §0/§3：5 个父调用分支块（写 `w27=6/3` → `bl 0x32e0a5c/0x33275b8` → `event 0x17d1`）与紧随 `+8` 的 P1[17]/[21]/[27]、P2[18]/[22] 只是**代码布局相邻**，分支块以无条件 `b` 跳出；不能把父调用分支等同于 handler，也不能把 `w27=6/3` 代入公式说选出 P1[17]/P2[18]。动态衔接、业务枚举与 AF 效果未证 | VERIFIED（反汇编） | host 静态 APP | docs/249 §4；订正 docs/248 顶部注记 |
| 工程口径订正（用户 2026-12-29）：当前不执行真机仅因暂无真机，后续具备指定机身与回滚条件后按 docs/115 独立门禁推进；模拟器允许正常运行，结果按 `EMULATOR ONLY` 标注且不等同真机。固件/DAT 原件只读，不触碰机身刷写路径、内部固件升级或 SD 卡生产介质 | 项目规则 | 项目口径 | docs/249 §0；用户本轮说明 |

**本轮只读 host 静态反汇编 + 有界线性扫描 + 台账订正；未改固件/DAT、未生成补丁/卡、未运行模拟器、未触真机或真实 SD 卡。**

## 2026-12-29 追加 — G3 画布 47 像素差异归因与 host 逐字节 parity（来源：docs/250）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 两份 G3 patch（`combo/patch_v51_combo_g3.toml` 与 `g3_184/patch_v51_observe_g3.toml`）中的 seed 画布（1,193,688 B，SHA256 `04df1e3cdb68bbc7811a30f24f3991f987ec437ccb1b1dc3fd1de4c328dc8306`）、core（7114 B @`0x6000000`，SHA `3193df46…`）、frame 桥（452 B @`0x9001000`，SHA `020f3121…`）逐字节相同；仅桥体 468 B（combo，SHA `a5cd33f0…`）与 396 B（observe，SHA `4086fbfc…`）不同 | VERIFIED（patch 字节） | host 静态 / `EMULATOR ONLY` 输入 | docs/250 §1；`verify_g3_host_parity.py` EXIT=0 |
| 以同一 seed 送 `wave_core_v4` host 参考实现（`host_parity.py::render_reference`，`config=0x400069`，1062×281，format 1）连续迭代：15 次与 `g3_184/run_observe3/dump-6100000.bin` 逐字节相同（SHA `9d545b000413a9181ea5ad5b38fcf47366123e6e0bff0c3300735f74a735a8f9`），26 次与 `combo/run_g3_combo/dump-6100000.bin` 逐字节相同（SHA `0d8967b06b5ca3f98b10f883748d8c674c8ce21f5fe433344de7e5857ed7153d`）；闭合 docs/242 遗留 47 像素差异 | VERIFIED（host overlay 逐字节 parity） | host overlay；输入为既有 `VERIFIED-RUN`/`emu` dump | docs/250 §0、§2；本轮非新模拟器运行 |
| 47 像素 / 72 B 差异位于 `bbox=(921,209)–(927,230)`（各通道差 −7..+9、alpha 恒 255），成因是 `dim_backdrop`（`src/lib.rs:548,575-590`）对面板 `(723,182,233,50)` 做 `src*55/100` 的累积非幂等调暗：15 次与 26 次未收敛至同一固定点；combo 桥新增 18 条 ctrl 观测指令不引起像素差异 | VERIFIED（host 序列逐字节）/ INFERRED（源码因果） | host overlay | docs/250 §2 |
| combo 桥 enter 计数 `0x1b000240=27`，而逐字节 parity 对应 26 次 seed 上有效渲染；差 1 原因未证（可能停止时快照处于计数自增与渲染完成之间，或一次调用未以 seed 为输入），不作断言 | 未证 | `EMULATOR ONLY` | docs/250 §2 诚实边界 |
| 工程风险：累积 `src*55/100` 在真机高频调用下会反复压暗底图，需评估一次性状态标记或分离背景衰减；真机 control 字、format、MMIO 读安全性、显示可见性、加载/启动/回滚均未测 | INFERRED（风险）/ 未测（真机） | host 推断 / 真机 X-H2S | docs/250 §3、§4 |

**本轮只读 host overlay 参考复算 + 新建 1 个复核脚本与 docs/250；未改固件/DAT、未生成补丁/卡、未运行新模拟器、未触真机或真实 SD 卡。**

## 2026-12-29 追加 — 波形幂等/固定底图 host 对照评估（来源：docs/251）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 仅把 `BACKDROP_KEEP_Q100`/`LABEL_KEEP_Q100` 改为 0（B1）或 1（B2）不能使同缓冲重复渲染幂等：pass1→2 分别漂移 2410 px/6781 B/Δ230 与 8368 px/15895 B/Δ228，约 26 次收敛（pass26 SHA 与 pass30 相同）；因 `signal_band=(0,h)` 把面板 `(723,182,233,50)` 纳入直方图自采样，零常量仅去掉压暗而未去掉反馈 | VERIFIED（host overlay 逐字节） | host overlay | docs/251 §2；`verify_idempotent_backdrop.py` SHA `657d5515…60a2` |
| 固定底图快照 C（一次性面板/标签压暗 46,600 B 快照，每帧从 seed 恢复面板并跳过再次压暗，标签只画 `F-Log2C` 墨迹）pass1..30 SHA 全等 `1758d7ab14952d5a…`，严格 0 px/0 B 幂等；相对基线 A pass1 差 3328 px/8052 B/Δ224、pass26 差 11163 px/32858 B/Δ233，面板外 pass1 差异 0 px | VERIFIED（host overlay 逐字节） | host overlay | docs/251 §1–§2；输出 SHA `f9eec37e…47d9` |
| 非幂等有两个独立来源（累积 `dim_backdrop` + 信号自采样面板），订正 docs/250 §3 初步方向；C 方案需 46,600 B 持久面板快照及 core `dim_backdrop`/`draw_label` 与 bridge 改动，未编译 AArch64、未进模拟器/卡、真机帧链快照语义与显示均 `未测` | VERIFIED（机制）/ NOT_RUN（实现与真机） | host 推断 / 真机 X-H2S | docs/251 §0、§3 |

**本轮只读 host overlay 参考复算 + 新建 1 个评估脚本与 docs/251；未改固件/DAT、未生成补丁/卡、未运行新模拟器、未触真机或真实 SD 卡。**

## 2026-12-29 追加 — wave_core v5 固定底图幂等 AArch64 核心与桥绑定（来源：docs/252）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 独立新目录 `E:/AIWorkspace/cache/tmp/wave_core_v5/` 落地 `no_std` 纯整数固定底图核心：scratch 尾部 `[magic=0x57415635,w,h,config]` 4 u32 头 + `ow*oh*4` B 面板快照（layout4 1062×281 为 46,600 B，总 190,831 u32 = 763,340 B ≤ 桥给 816,678 u32），无全局/静态可变状态；首调压暗并存快照，后续在采样前恢复快照且标签仅画墨迹 | VERIFIED（源码 + host overlay） | host 静态 / 纯整数源码 | docs/252 §1；`src/lib.rs` `SNAPSHOT_MAGIC`/`SNAPSHOT_HEADER_WORDS`/`apply_backdrop`/`draw_label` |
| Rust `cargo test --offline -j 2` 11/11 PASS；持久画布 30 遍逐字节等于 docs/251 C pass1 golden（1,193,688 B，SHA `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`），严格幂等；初版在采样后恢复快照导致 2361 px 偏差，已改为采样前恢复 | VERIFIED（host overlay 逐字节） | host overlay | docs/252 §1；`v5_fixed_backdrop_idempotent_g3_seed`；`tools/golden_v5_c_pass1.rgba` |
| `wave_core.bin` 7086 B ≤ 7114（余 28 B），SHA `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`；ELF `EM_AARCH64`=183、`e_entry=0x5E1A000`、0 reloc/0 undef、1682 条指令全解码、0 FP/SIMD、`wave_render_rgba` 符号 `O=0x17a8` size 620 ⇒ 卡布局入口 `0x60017a8` | VERIFIED（静态字节/反汇编） | host 静态构建产物 | docs/252 §2；`tools/verify_v5_static.py` V5.1..V5.5 PASS；`tools/g1_verify_v5.py` |
| v5 桥变体 `bridge_v5_combo_core.bin` 468 B，SHA `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f`；与 v4 桥（`a5cd33f0…`）仅 1 字节不同（偏移 `0x15D` `0xE1→0xF5`），`mov x16,#0x17a8`+`movk x16,#0x600,lsl#16` ⇒ `0x60017a8`，`blr x16` @`0x164`，`x0=0x6100000/x3=0x6300000/x4=0xc7626/x5=0x400069` | VERIFIED（静态字节/反汇编） | host 静态 | docs/252 §2；`tools/verify_v5_static.py` V5.6..V5.9 PASS |
| v5 core + 桥最小改动清单仅文档化；**无新模拟器运行、无卡镜像、无真机证据**，真机显示/format/control 字/MMIO 读安全性/启动回滚全部 `未测`，不得写成真机可用或安全可刷 | NOT_RUN | 模拟器 / 真机 X-H2S | docs/252 §0、§3、§4 |

**本轮 host 源码编译与静态绑定 + 新建 docs/252；未改固件/DAT、未生成补丁/卡、未运行模拟器、未触真机或真实 SD 卡。**
## 2026-12-29 追加 — wave_core v5 双桥同步与 G3 模拟器验证（来源：docs/253）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 旧 `E:/AIWorkspace/cache/tmp/wave_bridge/combo/patch_v51_combo_g3.toml` 的 frame 桥 `0x9001000`（452 B）仍为 v4 `mov x16,#0x1708`；`tools/build_v5_patch.py` 将 frame 桥偏移 `0x101`（`0x9001101`）`0xE1→0xF5`（`10e182d2`→`10f582d2`），与 combo 桥 `0x9000000` 偏移 `0x15D` 同步；frame 桥 SHA `020f3121…`→`4944ecb2…`，新补丁 `E:/AIWorkspace/cache/tmp/wave_core_v5/patch_v51_combo_v5core_g3.toml` SHA `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`（4,807,786 B）；两桥静态核对 `cfg=0x400069`、`canvas=0x6100000`、`scratch=0x6300000`、`len=0xc7626`、`x16=0x60017a8`，hook `0x179f0e8`/`0x179ef78` | VERIFIED（静态字节/反汇编） | host 静态 | docs/253 §1；`tools/build_v5_patch.py` |
| 订正 `docs/252` §3 快照头地址：`need=179177` u32 = 716,708 B = `0xAEF24`，头在 `0x6300000+0xAEF24=0x63AEEFA4`（旧 `0x630AF024` 差 640 B），16 B 头 + 46,600 B 面板快照 = 46,616 B（`0xB618`）；补入双桥同步要求为第 4 项，原第 4 项顺延为 5 | VERIFIED（源码 + 算术） | host 静态 | docs/252 §3 订正；docs/253 §2 |
| `tools/verify_v5_static.py` 新增 V5.10（对照 v4 补丁 `patched_hex` 校验双桥 `10e182d2`→`10f582d2`）；V5.1..V5.10 全 PASS | VERIFIED（静态字节） | host 静态 | docs/253 §3 |
| G3 运行 `run_g3_v5core_b`（`T0=1798534641`、`EXIT=0`、`T1=1798534869`、`elapsed_s=228`、`stop_reason=guest-time-limit`）：修复行跨距 bug 后 G3.2 头 `['0x57415635','0x426','0x119','0x400069']` @`0x63aefa4`、G3.3 payload SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`==压暗 pristine panel backdrop、G3.4 46,616 B、G3.5 六侧 dump 全等于 v4 combo G3（`392d85dc…`/`66687aad…`/`6db65fd5…`/`73142309…`/`374708ff…`/`af5570f5…`），均 PASS | VERIFIED（模拟器运行） | `EMULATOR ONLY`；非 SD 启动 patched ffboot | docs/253 §4；`tools/analyze_v5_g3.py` |
| **G3.1 画布 FAIL**：`dump-6100000.bin` SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`；面板外 0 px 异于 seed，面板逐字节等于快照 payload（无琥珀边框/绿色波形墨迹/F-Log2C 标签），rc word `0x6800000+4`=0。**G3 整体未通过，不得标 PASS**；根因由 `g31-diag` 另案诊断，本轮不断言根因或声称可刷 | VERIFIED（模拟器运行）/ 未测（根因与真机） | `EMULATOR ONLY` / 真机 X-H2S | docs/253 §0、§5、§6 |

**本轮双桥静态修复 + G3 模拟器运行（G3.1 FAIL、G3.2–G3.5 PASS）+ 新建 docs/253；未改固件/DAT、未触真机或真实 SD 卡；根因待 `g31-diag`。**

| 子智能体 `af-static` 静态复核 `0x3328500`（STATIC ONLY / v7.30）：callees 仅 OS `0x185bd9c` 与条件 `0x185c890`，APP/OS/LAZY/PARAM 全段 `bl 0x3328500` 0 命中、无指针/文字池引用 ⇒ 无静态可见调用者、非 AF 状态转移边（诊断快照读取/记录入口，标签 "SACLAC"） | VERIFIED（静态字节 + CFG + bounded linear） | 7.30 APP base `0x2CCA000` | docs/254 §2；`af_state_trace/af_state_path_report.md` |
| 索引约定勘误：`0x32a0b70` 以 `x2=[x25+b0*8]` 直索引，硬件表锚点 P1[17]=`0x32c0b38`、P1[21]=`0x32c0c6c`、P1[27]=`0x32c10c0`、P2[18]=`0x32c2da0`、P2[22]=`0x32c2e84`；前导 2 个零 qword 使从首有效指针计为 16/20/26 与 17/21；旧 14/18/24、15/19 口径差 2 不得混用 | VERIFIED（静态字节 + 反汇编） | 7.30 | docs/254 §1 |
| caller1 `0x32e0a5c`/caller2 `0x33275b8` 均不写 w19/w27 表、不调 dispatcher；caller1 两处 `cmp w0,#2` 门控事件 `0x17d1` 发射（3 处直接 BL 前均 `w27[27]=6`），caller2 两处直接 BL 前均 `w27[32]=3`；docs/249 对父块链式进入的纠正成立 | VERIFIED（静态字节 + 反汇编） | 7.30 | docs/254 §3 |
| CFG 验证 w19 表写者集中在两个 switch：`0x32a6b8c`（row27，19 处写，default→18）与 `0x32a7468`（row32，15 处写，default→14），写后调 `bl 0x32a0b70`（w0=0x1b/0x20）并忽略返回；五 handler 与 CFG w19 switch + w27 立即数写入器交集的最小可达对为 `(6,3)`、`(8,4)`、`(11,13)`、`(5,4)`、`(8,3)`，continuation `-b1` 无法产生大 w27 | VERIFIED（静态字节 + CFG + bounded linear） | 7.30 | docs/254 §4–§5；`af_state_trace/target_combos.txt` |
| `mov w0,#2` 由 dispatcher `0x32a0c28`/`0x32a0c58` 向上传播，741 处调用点 ±0x40 扫描 0 处直接 `cmp w0,#2`/`cbz/cbnz`；真正状态影响来自 w27 写回与 continuation；动态/实机 untested，无 AF 改善证据 | VERIFIED（静态字节）/ INFERENCE（上层间接消费）/ UNTESTED（实机） | 7.30 | docs/254 §6–§7 |
| frame 桥 `0x9001000` 在 `rc==0` 后 `dc cvac` 刷 `0x6100000..0x62236d8`、`dsb ish`，再 `blr x16(0x18a2fd4)` 提交画布并 `stlr wzr,[x20]` 解锁；OS `0x18a2fd4` 取对象、置 `[x0+0x30]+0x8c=1`，以画布 `0x6100000` 与 `0x1098/1/0/0/1062/281` 调 `0x18b0ea4`，**不写画布**，排除「core 返回后恢复快照」 | VERIFIED（静态字节/反汇编） | v7.30 / 静态 | docs/255 §3–§4；`frame_bridge_tail/frame_bridge_18a2fd4.md` |
| `0x18a2fd4` 全段仅 1 处精确 qword 字面量引用 OS `0x1f94010`（回调表）；`0x18b0ea4` 下游显示/通知业务语义仍 INFERENCE/UNTESTED | VERIFIED（静态字节）/ INFERENCE | v7.30 / 静态 | docs/255 §4 |
| 本机 v5 波形查看器 `E:/AIWorkspace/cache/tmp/wave_gui_v5/` 上线 `http://127.0.0.1:49773`（`GET /` 200 19,921 B）；修正默认 3 s/280 s → 5 s/480 s、外层 `timeout 540`；系统 Python 3.13 `os.execve` 到 bundled 3.12 崩溃 `0xC0000005`，直接用 bundled Python 3.12 启动成功；模拟器互斥守卫 409 生效 | VERIFIED（本机 HTTP + 源码） | HOST OVERLAY / EMULATOR ONLY；非真机 | docs/255 §5 |

## 2026-12-29 追加 — G3 预算扩展 C（5 s / 480 s）仍撞 wall-clock-limit（来源：docs/256）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| `run_g3_v5core_c`（仅 3 处替换：`OUT`→`_c`、`timeout 360`→`540`、`--seconds 3 --wall-seconds 280`→`--seconds 5 --wall-seconds 480`；补丁 `69052f04…e732`、core `1681869f…c402`、桥 `f0dcd7fe…500f` 均未变）仍 **FAIL**：`stop_reason="wall-clock-limit"`、`guest_seconds=4.637`、`wall_seconds=468.5013613`、101.0354 host s/guest s、T0=`1798535860`、T1=`1798536344`、`EXIT=0`、`elapsed_s=484`；末态 CPU0 PC `0x60005e4`（`lr=0xdf`、`x0=0xff`），CPU1–3 `0x18017f0`、CPU4 `0x2f5a`；`first_frame` guest 0.164238084 s/wall 7.7429897 s、`shooting_screen` guest 1.442 s/wall 91.2670102 s | VERIFIED-RUN（模拟器） | `EMULATOR ONLY`；非真机 | docs/256 §1–§2.1；`E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_c/RESULT.md`、`timing.txt`、`stdout.log` |
| G3 分项：G3.1 画布 FAIL（`125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` 恢复压暗快照 ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`，首个差异字节偏移 776028）；G3.2 头 `[0x57415635, 1062, 281, 0x400069]`、G3.3 payload SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`、G3.4 46,616 B 全 PASS；G3.5 5/6 PASS（FAIL 为 `dump-1b000240.bin` SHA `582b21f583529e30aa24aa07ddad743a8823cc1608045d7fc5bf65a326126cd3`，开头 `35000000...` vs v4 `1b000000...`）；rc 字 `0x1b00104=0`、`0x1b00124=0`；**G3 整体仍 FAIL** | VERIFIED-RUN（模拟器）+ VERIFIED（静态 SHA） | `EMULATOR ONLY` / host 对照；真机未测 | docs/256 §2.2；`run_g3_v5core_c/RESULT.md`、`dump-*.bin` |
| 截断剖面（host 对照复核）：scratch `hist_sum=7823144`（host 全量 `16711632`）、edges 前 466 B SHA `53e2118b143fca0b3530225752d291cc8c2434e0e0fffffac2efce67806bc278`（host 全量 `a89eeceb35dfdb9592352ea747079b97be7b62632f17b74c406ae3af013b8bfc`）、精确截断 row 131（0-based）/ x=576 暗化画布；scratch 全量 SHA `782e918496331d70bfe06bd67279eab290058061e76d100da80d82c838755d9a`（预期 `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`）；run B 为 row 162 / x=178 / hist_sum `9644488` | VERIFIED-RUN + VERIFIED（host 对照） | 模拟器 + host 对照；真机未测 | docs/256 §2.3；`tools/analyze_v5_g3.py`、`tools/diag_g31.py`、`run_g3_v5core_c/verify_c.py` |
| **订正 docs/255 §4/§5/§6**：5 s/480 s 并非「正确最小修复」，墙钟预算仍不足；按 ~101 host s/guest s 需继续放大墙钟预算（推断），不改 core/桥/补丁二进制。本机查看器 `http://127.0.0.1:49773` 默认仍为 5 s/480 s，应由独立任务改为 `guest=8 / wall=720`（POST/外层 `timeout 780`）；**唯一下一步**：等待 `g31-rerunner-d` 的 run D（`--seconds 8 --wall-seconds 720` / `timeout 780`）结果，未出前不得宣称 G3 PASS | VERIFIED-RUN（订正依据）+ INFERENCE（预算外推）/ UNTESTED（run D、真机） | 模拟器 + host；真机 X-H2S NOT TESTED | docs/255 §5–§6 订正注记；docs/256 §3–§5 |

**本轮仅文档订正与证据同步（新建 docs/256、订正 docs/255、台账与 repo 同步）；未改固件/DAT/桥/核二进制、未生成卡镜像、未运行模拟器、未触真机或真实 SD 卡；G3 仍 FAIL、`EMULATOR ONLY`。**
---

## 2026-12-29 追加 — AF Fix1 `P+0x169a0` 门控字段绝对落点与同字第二消费者（来源：docs/257）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 本机工具链实测：`C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe`（3.13.17）+ Capstone 5.0.7 可用；docs/254 所记 `E:/AIWorkspace/cache/Python313/python.exe` 本机不存在。APP 切片 `stream-00840274_app.bin` SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`（base `0x2CCA000`） | VERIFIED（本机路径/哈希） | host 静态 v7.30 | docs/257 §1 |
| Fix1 门控精确字节：`0x3448350 60365af9 ldr x0,[x19,#0x3468]`；`0x3448354 01504091 add x1,x0,#0x14,lsl#12`；`0x3448358 21a069b9 ldr w1,[x1,#0x29a0]`（`u32[P+0x169a0]`）；`0x344835c 3f080071 cmp w1,#2`；`0x3448360 e0000054 b.eq 0x344837c`（Fix1 目标）；`0x3448364..0x3448370` 为 `[ctx+0x3408]` 自增。切片 `0x3448350..0x344837c`（`0x2c` B）SHA256 `283b24402197c6ea27c4070b200329c5705d92135cfdb8f635511d9a9ab5d7aa` | VERIFIED（静态字节/反汇编） | host 静态 v7.30 APP | docs/257 §2 |
| 三 P 候选的 `+0x169a0` 绝对字：caller1 `0x4bb7e08`→`0x4bce7a8`、caller2 `0x4929be8`→**`0x4940588`**、caller3 `0x47f5830`→`0x48bf1d0`。线性常量追踪 3,710,976 条：构造三 P 页的 ADRP 0、MOVZ/MOVK 0、ADRP 基址 `disp≈0x169a0` 0；`[P,P+0x20000)` 31 条中唯一精确命中 `P+0x169a0` 为 `0x4940588` | VERIFIED（有界线性静态） | host 静态 v7.30 APP | docs/257 §3–§4；`scan_p169a0.py` SHA `1b20f01c…e53`、`scan_p169a0.out.txt` SHA `f3145996…82c` |
| **`0x4940588` 第二消费者（CFG 归属 caller2）**：`0x3327754 adrp x19,#0x4929000` + `0x3327758 add x19,x19,#0x7c0`（`x19=0x49297c0`，`P2=0x49297c0+0x428`）→ `0x3327824 add x0,x19,#0x14,lsl#12` → `0x3327828 00c86db9 ldr w0,[x0,#0x2dc8]` → `0x332782c cmp w0,#4; b.ne 0x33277c8`，相等写 `strb w1=1,[x20,#0xc7a]`；docs/247 已验证 caller2 `0x33275b8` 分支表含 `0x3327748 cbnz w0,#0x3327754` 与 `0x33277c4 b.eq #0x3327824`。切片 `0x3327754..0x332783c` SHA256 `78001e7009a6f8c147f2362f3a7ee39797e40b85a2c071eb271cbc08004ec427`。即 Fix1 的 `==2` 与 caller2 的 `==4` 读**同一全局 u32**，为多值状态/枚举而非布尔；业务命名与 AF/追焦归属 INFERENCE、未证 | VERIFIED（字节/CFG/同字等价）/ INFERENCE（枚举语义、AF归属） | host 静态 v7.30 APP；真机 NOT TESTED | docs/257 §4–§5；`scan_field_writers.py` SHA `04aa35a9…588`、`scan_field_writers.out.txt` SHA `4e5d3a37…c6` |
| 有界负结果：相关页 1,050 个 ADRP 起点各前向 `0x140` B 窗口内，三个 `P+0x169a0` 绝对字共 1 条读、0 条直接写；不建全局 CFG、不追 spill/reload/索引寻址/其它流，不能称「无写者」；运行时 event、AF/追焦效果、真机安全性全部 UNTESTED | 有界负结果 / UNTESTED | host 静态 / 真机 X-H2S NOT TESTED | docs/257 §5；`scan_field_exact.py` SHA `91fab6db…f3`、输出 `e7f96c2a…82` |
| 唯一下一步（仅静态）：有界追 `0x4940588` 写者（含 `0x49297c0+0x16dc8` 等价编码、PARAM/lazy 流与索引 store），解析值 2/4 的状态枚举与是否属于 AF/追焦；仍不补丁/不打包/不模拟/不上机 | 计划 | host 静态 | docs/257 §6 |

**本轮只读 host 静态反汇编 + 台账同步；未改固件/DAT、未生成补丁或卡、未运行模拟器、未触真机或真实 SD 卡；未提交/推送 GitHub（由主代理协调）。**

---

## 2026-12-29 追加 — G3 预算扩展 D（8 s / 720 s）仍撞 wall-clock-limit 与吞吐退化（来源：docs/258）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| `run_g3_v5core_d.sh`（1,635 B，SHA `0e57fa1766d8ab28267a42a0127dc80d2f260f581e5633726b84e6f99e77e011`）由 `run_g3_v5core_c.sh` 仅 3 处替换（`OUT`→`_d`、`timeout 540`→`780`、`--seconds 5 --wall-seconds 480`→`--seconds 8 --wall-seconds 720`），core/patch/bridge/camera/env/DUMP/G3.1 gate 未改；前置 `PRECONDITION OK`（`ok: true`、`min_commit_kb: 10000000`、`emulator_procs: 0`），补丁 `69052f04…e732`、core `1681869f…c402`、桥 `f0dcd7fe…500f` | VERIFIED（静态字节） | host 静态 | docs/258 §1；`run_g3_v5core_d/precondition.txt`、`run_g3_v5core_d.sh` |
| `run_g3_v5core_d` **FAIL**：`stop_reason="wall-clock-limit"`、`guest_seconds=2.601`（`now=2601000000` ns）、`wall_seconds=698.6133843`、**268.5941500576701 host s/guest s**（较 run C 101.0354 退化约 2.66x，guest 进度反更少）、T0=`1798536600`、T1=`1798537329`、`EXIT=0`、`elapsed_s=729`、末态 CPU0 PC `0x60006b0`（`lr=0x6f`、`x0=0xe9`）、CPU1–4 `0x17f15d4`/`0x18017f0`/`0x18051dc`/`0x3800`；`first_frame` guest 0.164238084 s/wall 7.3621249 s、`shooting_screen` guest 1.442 s/wall 88.8219494 s | VERIFIED-RUN（模拟器） | `EMULATOR ONLY`；非真机 | docs/258 §2.1；`run_g3_v5core_d/RESULT.md`、`timing.txt`、`stdout.log` |
| G3 分项：G3.1 画布 FAIL（`125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` == 恢复 dimmed 面板快照 ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`；`first_diff_vs_golden=776028`）；G3.2 头 `[0x57415635,1062,281,0x400069]`、快照 SHA `4a595d9324f5b3b66f07a82867f6b53ff3109c31bfda0b32c310215be8e58505`；G3.3 payload `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`；G3.4 46,616 B=16+46,600 全 PASS；G3.5 5/6 PASS、1 FAIL（`dump-1b000240.bin` SHA `a4a833d21f555f3f7a85d635173f15611c10e2bb548f65addf6cb4140eb612b4`，开头 `1400000014000000...`，run C `35000000...`、v4 `1b000000...`）；rc 字 `0x1b00104=0`、`0x1b00124=0`；**G3 仍 FAIL** | VERIFIED-RUN + VERIFIED（静态 SHA） | `EMULATOR ONLY` / host 对照；真机未测 | docs/258 §2.2；`run_g3_v5core_d/RESULT.md`、`dump-*.bin` |
| 截断剖面：scratch `hist_sum=13224232`（`hist_nz=54708` vs HOST 全网格 `16711632`，约 79.1%）、全量 SHA `2dc1c5b357c63b76a7bd3428ddaf8e5bc1e9cbf659201f4d2f37e09041461a3c`（预期 `fa112332…`）；edges 前 466 B SHA `355c44337e8de50906a4ec025eb9437ac313980c702d468105c5fb8992662b14`（全网格 `a89eeceb…`）、完整 932 B SHA `8b82ca6f0bb2e84486678819fb01670e240f805b38beaf976f6855e691014d10`；`diag_g31` `dimmed best_l1 21448 at_row 222 diff_words 721`；精确 cut = row 222（0-based）/ x=382（0-based），hist 与 edges 前 466 B 到该 cut 与 host_parity 增量完全一致（0 差异）；较 run C row 131/x=576、`hist_sum=7823144` 明显推进 | VERIFIED-RUN + VERIFIED（host 增量对照） | 模拟器 + host 对照；真机未测 | docs/258 §2.3；`tools/diag_g31.py`、`run_g3_v5core_d/verify_d.py` |
| 本机波形查看器 `E:/AIWorkspace/cache/tmp/wave_gui_v5/server.py`/`index.html` 默认由 5 s/480 s、timeout 540 改为 8 s/720 s、timeout 780（边界 1..60 / 10..780），重启于 `http://127.0.0.1:49773`（PID 4408，GET / 200、/api/status、400 边界验证通过）；**仅本机工具状态记录，不宣称 G3 通过** | VERIFIED（本机 HTTP + 源码） | HOST OVERLAY / 本机工具 | docs/258 §3 |
| **核心结论与唯一下一步**：增加墙钟预算未解决，吞吐退化 2.66x 是主要变量（成因 INFERRED/未证）；G3 仍 FAIL；`EMULATOR ONLY`，真机 X-H2S `NOT TESTED`。唯一下一步：隔离宿主 CPU 负载后在宿主吞吐 ≤~101 host s/guest s 条件下重跑完整 ≥8 guest s 网格，或先定位吞吐退化来源；因 17:58 截止本轮不执行（严禁新 G3 run） | VERIFIED-RUN + INFERRED（吞吐归因）/ UNTESTED（真机） | 模拟器 + host；真机 X-H2S NOT TESTED | docs/258 §4–§5；run B/C/D 对比 |

**本轮仅读既有模拟器结果与同步文档（新建 docs/258、同步 docs/257/258 与台账）；未改固件/DAT/桥/核二进制、未生成卡镜像、未运行新模拟器、未触真机或真实 SD 卡；G3 仍 FAIL、`EMULATOR ONLY`。**

## 2026-12-29 追加 — Fix1 门控全局字 0x4940588 写者有界静态追踪（来源：docs/259）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| APP 切片 SHA256 86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f（3,710,976 字）；Pass A 835 个 ADRP 起点（页 0x4920000..0x4940000、前向 ≤0x140 B、上限 ≤1500）+ Pass B 11 个 P_LOAD(0x3468)（前向 ≤0x200 B、结构种子上限 1200）+ Pass C 44 条 str w disp 候选（前驱 ≤0x60 B），约 11 万条解码窗口：精确目标 0x4940588 命中 1 条且为 LOAD（0x3327828 00c86db9 ldr w0,[x0,#0x2dc8]，基 0x493d7c0，后随 cmp w0,#4），直接 str 写者 0 条、索引 store 候选 0 条；Pass C 11 条仅 disp 数值巧合，链复核排除 | VERIFIED（静态字节/反汇编） | STATIC ONLY / v7.30；real X-H2S NOT TESTED | docs/259 §1–§3；scan_writers_bounded.py c9a8e36a…、scan_targeted_stores.py 5b18c2fe… |
| P 派生精确地址形成（非字段写入）：0x3447aa8..0x3447af4 SHA 437c9c5263b77e59ca4d22e8520ed39e4787c86119d8ba16002e2ff86d44a286；0x3447ab0 80365af9 ldr x0,[x20,#0x3468]（ctx=0x4b13620）、0x3447ab4 00584091 add x0,x0,#0x16,lsl#12、0x3447ab8 00802691 add x0,x0,#0x9a0 得 P+0x169a0、0x3447abc e02f00f9 str x0,[sp,#0x58] 指针 spill（0x3447ab0..0x3447ac0 SHA 96583762b342e8bf19088d071386c5f477633443953a070686cd4030a93effe8）；经 0x3447ae0/0x3447aec bl 0x34498b0 进入事件 0x17e6（0x34498d8 mov w0,#0x17e6），0x34498b0..0x34498e4 SHA 78bd53f8b422ef2602b0bd8c1316578bbae0f6211d08c82e6184524a49a97f3f 仅复制指针值、未见经指针写目标；另有 P+0x16998 相邻字节 LOAD 0x34475d0/0x3448200 与 Fix1 LOAD 0x3448358，7 处 P 派生访问全为读 | VERIFIED（静态字节/反汇编） | STATIC ONLY / v7.30；real X-H2S NOT TESTED | docs/259 §3；scan_p_derived_writers.py 5753089d… |
| 负结果边界与归属判定：0 条 store 命中不能称「无写者」；排除跨函数指针 spill（[sp,#0x58]→0x34498b0→0x344958c）、>0x140 B/0x200 B 窗口、栈 reload 的索引基址、OS/LAZY/PARAM、隐式别名；2/4 是否属 AF/追焦状态机**未证实**，0x3447a88/0x3447af0 的 mov w0,#2 写 ctx+0x33e8/0x33e0 非目标字；唯一下一步：有界追事件 0x17e6/0x344958c 的下游指针消费，仍纯静态 | VERIFIED（边界）+ INFERENCE（路径）+ UNTESTED（业务/真机） | STATIC ONLY / v7.30；无补丁、无刷写建议；AF 归属未证、真机 NOT TESTED | docs/259 §4–§6 |

## 2026-12-29 追加 — Fujifilm 破解网络情报增量跟踪（来源：docs/260）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| `SaltyFish0309/OpenGateXT5` + `releases/tag/v0.3.0`（created 2026-12-25、published 16:05:26Z、pushed 12-28、updated 12-29，PUBLIC REPO，GPL-3.0、2 star）：X-T5 官方 Ver.4.32 RAM-only 3:2 Open Gate（6.2K 3:2 `6240x4160`、4K 3:2 `3840x2560` 超采样），新称 Touch-AF 修复与 C1–C7 安全，重启回 16:9；SD Boot v1/USB 诊断工具源自 `justjake/fujimod`，`marble_init.bin` SHA `1bac663a…dc8`、`ffboot.bin` SHA `53b38f9c…550`；仅方法学间接相关，不跟进产物 | `PUBLIC REPO`（GitHub API 元数据 + release 原文；硬件效果自述未经本项目复现） | 外部 X-T5 / Ver.4.32；对 X-H2S 7.30 真机未测 / 不可直接平移 | docs/260 §0–§1 |
| `ocf-archive/fujifilm-x-h2s-firmware-tools`（原 `iampaulc`，created 2026-12-01、pushed 12-02、updated 12-21，PUBLIC REPO + FORUM，1 star、无 license）：X-H2S v7.49 Ghidra 12.2 反编译研究工具，第三方写明「Nothing here is ready to install on a camera」，与本项目 v7.30 无直接可用成果 | `PUBLIC REPO`（API 元数据）+ `FORUM`（第三方站点转述） | 同机型但 v7.49 ≠ 7.30；真机未测 / 不可直接平移 | docs/260 §1 |
| Fuji Rumors 2026-12-14 全文转载 Fujifilm 官方《Important Notice Regarding Software Modification Tools》：不验证第三方修改工具，安装非正版软件可能导致无法启动、图像/视频损坏、永久损坏与保修失效；属风险/门禁背景，非技术补丁（未定位官网原始公告 URL） | `OFFICIAL`（公告正文，经 `FORUM` 转载） | 风险/门禁背景；不构成波形或 AF 实现依据 | docs/260 §1 |
| `openfugaku/openfugaku-tools#1526`（2026-12-18，FORUM）：X-E5 1.12 SD boot + 自定义 RAM patch 真机确认作者自述，讨论 autostart 条件；仅佐证跨机型生态活跃，不构成本项目证据 | `FORUM`（GitHub issue 一手讨论，作者自述） | 外部 X-E5 / 1.12；弱相关，X-H2S 真机未测 / 不可直接平移 | docs/260 §1 |

**证据/去重口径**：已核对 docs/244、fujimod.com/bodies/x-h2s/（静态 9/9、Emulator 4/15、Camera 4/5、FujiMod 2/82，AUTOFOCUS 等 `Not run`）、FujiMod 0.3.1（12-19）与官方下载页，均无 12 月 X-H2S 新增可用成果；未覆盖 Reddit/X/Discord/中文论坛逐帖与官网原始公告 URL。纯离线只读检索，未启动模拟器、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径；外部项目不可直接平移、真机未测。

## 2026-12-30 追加 — G3 宿主负载就绪评估（未启动 run E，来源：docs/262）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 宿主 CPU 3 次采样（约 2 分钟间隔）：08:31:00 `68%`、08:33:57 `39%`、08:36:02 `58%`（`Win32_Processor.LoadPercentage`，2 核/4 逻辑 G5400）；前 10 占用均为 `DSH NEXT` Electron host/gpu/renderer/billion-context 子进程、`dwm`、Intel `SurSvc`/`DSAService`、火绒 `HipsDaemon`、`msedge` 及瞬时 `python`，归属宿主/系统/浏览器，**非本项目模拟器残留、可安全忽略归属**，但其 CPU 争用会污染吞吐；三次均 `fujimod-emulator.exe` 为 0；命令行核验 `DSH NEXT` 进程 08:29:12–08:29:49 启动，采样窗口内 CPU 持续攀升，负载 39–68% 波动 | VERIFIED（HOST 瞬时采样 + `Win32_Process.CommandLine`） | HOST 环境就绪度；与 G3 正确性无关 | docs/262 §1 |
| **条件决策：不启动 run E**（第 3 次采样 58% > 40%，虽无模拟器残留但负载未达标）；未复制 `run_g3_v5core_d.sh` 为 `run_g3_v5core_e.sh`，无新 dump/RESULT/SHA/吞吐/cut；理由：run C 101.04、run D 268.5942 host s/guest s（2.66x，成因未证）下宿主争用会导致再次墙钟耗尽并污染吞吐归因；既有 G3 仍 FAIL（run D `RESULT=FAIL`，G3.1 画布 dimmed 快照 `125b102f…` ≠ C pass1 golden `1758d7ab…`，G3.5 5/6，cut row 222/x=382、`hist_sum=13224232` vs 全网格 `16711632`，`wall-clock-limit`）。**模拟器结果不写成真机可用/可刷；真机 X-H2S NOT TESTED** | VERIFIED（条件分支）+ VERIFIED-RUN（引用 run D）/ UNTESTED（真机） | EMULATOR ONLY（既有 run D）+ HOST 采样；真机未测 | docs/262 §2–§4；`run_g3_v5core_d/RESULT.md` |
| 唯一下一步：隔离宿主 CPU 争用，连续核验 CPU ≤40% 且 `fujimod-emulator.exe` 为 0 后，仅以 `OUT` 为差异复制 run D 脚本执行完整 ≥8 guest s 的 run E（`timeout 780`、`--seconds 8 --wall-seconds 720`、DUMP 与 core/patch/bridge/camera JSON/G3.1 门禁字节不变）并 `analyze_v5_g3.py run_g3_v5core_e` 生成 RESULT.md；若吞吐仍 >~101 host s/guest s 先定位吞吐退化；本轮无悬挂进程、未提交/推送 GitHub、未改 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md` | VERIFIED（决策/边界）+ INFERRED（阈值条件） | HOST 调度条件；未实际运行 run E | docs/262 §5–§6 |

## 2026-12-30 追加 — 事件 `0x17e6` 下游 `P+0x169a0` 指针消费（第 18 轮，来源：docs/261）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| `[sp,#0x58]` spill 核对：`0x3447ab0 80365af9 ldr x0,[x20,#0x3468]` → `0x3447ab4 00584091 add x0,x0,#0x16,lsl#12` → `0x3447ab8 00802691 add x0,x0,#0x9a0`（P+0x169a0）→ `0x3447abc e02f00f9 str x0,[sp,#0x58]`（SHA `96583762b342e8bf19088d071386c5f477633443953a070686cd4030a93effe8`）；在有界窗口 `0x3447abc..0x3447ebc`（0x400 B，SHA `9ad09fbe0368881950fe3f00f8f59a622271cc298224f82debfee2d8503506dc`）内 `[sp,#0x58]` 仅 2 处写（`0x3447abc`、`0x3447b24` 另一分支不同指针），0 处直接 reload、0 处以 reload 寄存器作 store 基址；`0x3447ae0 e1630191 add x1,sp,#0x58` 按地址传入 `0x34498b0` | VERIFIED（静态字节 + 有界反汇编） | APP 发送函数窗口内；真机 NOT TESTED | docs/261 §3.1–§3.2；`r18_event17e6/check_sp58.out.txt` |
| 事件 `0x17e6` 发送/接收链仅搬运指针值：`0x34498b0..0x34498e4`（SHA `78bd53f8b422ef2602b0bd8c1316578bbae0f6211d08c82e6184524a49a97f3f`）`ldp x4,x5,[x1]`→`stp x4,x5,[sp,#0x18]` 把 `P+0x169a0` 与 Q 放入 0x20 B payload；`0x34498d8 c0fc8252 mov w0,#0x17e6`→`0x344958c..0x34495ec`（SHA `65f43564159b7618a5c4293111c7d5c160909235ac582489ec1bb11636c4a2cf`）经 OS `0x17eecb8`（SHA `102457e68e94931305f08d2b8b770e6044f4fba5a47be370a98ff205a86b348e`）发送，APP `0x34494fc`/`0x3449544`（SHA `ec511b14c9bdf9ae5743ac293e729bc92f446d1dcf9b26ba0ca3355e5890ce31`/`db2e94d9413c1204dc6a7792251651b9b65bd550d861d98fcb93a73f47a42db9`）经 OS `0x17eef88..0x17eef90`（SHA `09faf10494cd84307f84675ce5eb3980bcdd1e062337f781ff88d1671fbef809`）与 `0x17f20c8`（SHA `10403f0a62c5359e33ad6a237affc9900060833064aaf25f13c46dcd7dcf37d6`）复制到 obj `0x4c8ff78`/`0x4a5ca70`，`0x3448ab0 c0fc8252 mov w0,#0x17e6`→`0x3448ac0 bl #0x344e734`（SHA `35b085b4edacbd4d3b0d4fd1a70c784457bc519ebef23a162ea63f55e5c67006`）；全 APP/OS/LAZY 精确 `0x17e6` 仅此发射/分派 2 处，8 处 udf/编码噪声排除 | VERIFIED（静态字节 + 反汇编） | APP/OS 静态路径；真机 NOT TESTED | docs/261 §2–§4.1；`r18_event17e6/key_bytes.out.txt` |
| 消费者 `0x344e734` 读同一全局字：`0x344e744 f30300aa mov x19,x0`→`0x344e760 740240f9 ldr x20,[x19]`（`x20=payload+8=P+0x169a0`，P2=`0x4940588`）→`0x344e764 800240b9 ldr w0,[x20]`→`cmp w0,#2/#3/#5/#4`（`0x344e768/0x344e770/0x344e778/0x344e780`；SHA `42bdc75c219d899bd5fdf6d2356714a6550bbaa38327841be278dd08af86e816`）；与 Fix1 `cmp w1,#2`、caller2 `cmp w0,#4` 同字，为该状态字的四值消费端；尾部 `0x344f5f8 740240f9 ldr x20,[x19]` 仅作 `ldrb [x20,#0x28]` 读（SHA `168f36b4956319b74f754e9bd86375ab0c2752257d19e00bb5c471bb2f8be82a`） | VERIFIED（字节/反汇编）+ INFERENCE（P=P2 运行时映射） | APP 静态消费者；真机 P 取值/触发 NOT TESTED | docs/261 §4.2；docs/257；`r18_event17e6/dump_e734.out.txt` |
| 有界间接写判定与假阳性排除：`0x344e734..0x344fc8c`（0x1558 B，SHA `9fd3c7ad3fed60503f50baafe69022b4b775ac2091bdd9d6174b31294e568988`）直接以 `x20` 为基址的 store=0，1366 条指令/147 条 store 符号追踪经 `P+0x169a0` 派生写=0，6 个一参被调（各 ≤0x600 B/≤500 ins）经 `x0` 派生写=0；关键排除 `0x344e9ac 40008052 mov w0,#2` / `0x344e9b0 a00200b9 str w0,[x21]`（SHA `af70ae7f4d523191e9985792c0a80b60c300d142072e8433ddbf82d1c83a4bbb`）写常量 **2** 到 `x21=Q` 而非 `0x4940588`；`0x344eee54/0x344eee7c` 写 3/4 到 `0x4d307b4`。**0 命中≠无写者**：不含全局 CFG、二级被调、运行期回调 `blr [x19]`、Q/R 跨消息别名、PARAM/未对齐/硬件写；docs/259 §6 唯一下一步已按界穷尽为负结果，替代有界方向见 docs/261 §6 | VERIFIED（窗口内负结果 + 边界）+ UNTESTED（真机） | 仅事件 `0x17e6` 有界下游链；非全局无写者证明 | docs/261 §5–§6；`r18_event17e6/trace_alias.out.txt`、`check_callees.out.txt` |
## 2026-12-30 追加 — G3 run C→D 吞吐退化定位、Fujifilm 12-29 增量与外部 Fix1 极性静态交叉核对（第 19 轮第一批，来源：docs/264、docs/265、docs/267）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| 输入基线一致性：run C/D 的 patch `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`、core `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`、bridge `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f`、camera JSON、emu、env `FUJIMOD_SMAPH_CPU=1, FUJIMOD_DMP_CPU=1`、DUMP 列表、`policy=exact quantum=1000` 与 `commit_gate` 判定 `ok=true` 全一致；`run_g3_v5core_d.sh` 仅替换 3 处（OUT c→d、timeout 540→780、5 s/480 s→8 s/720 s）；`7/9` 个 `dump-*.bin` SHA 一致（仅 `dump-1b000240.bin`、`dump-6300000.bin` 不同）；指标 `wall_seconds_per_guest_second` 定义于 `emu-src/crates/emulator/src/board/run_report.rs:139`（`wall_seconds / guest`），`analyze_v5_g3.py` 等分析脚本均不计算该指标 | VERIFIED（字节/日志/模拟器源码） | EMULATOR ONLY；真机未测 | docs/264 §1–§2；`run_g3_v5core_{c,d}/precondition.txt`、`run_report.rs:10-12,139` |
| 吞吐退化定位：C `468.5013613 / 4.637 = 101.03544561138668` → D `698.6133843 / 2.601 = 268.5941500576701` host s/guest s（**2.6584x**）；`first_frame` wall 0.9508x、`shooting_screen`（guest 1.442 s）wall 0.9732x，后段 `shooting_screen`→结束 `118.070219 → 526.135837`（**4.4561x**），退化全部发生于 guest 1.442 s 之后；guest 侧每 guest 秒总指令 0.9419x、`pl022` 0.8221x、`imaging-resize` 0.6422x，未见 guest 计算量膨胀；墙钟截断只解释进度不足（C 46.81% / D 79.13% 全网格，G3.1 画布停在恢复 dimmed 快照 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`），不解释 2.66x 速率比 | VERIFIED（日志算术 + 模拟器源码） | EMULATOR ONLY；G3 仍 FAIL；真机 NOT TESTED | docs/264 §3–§4；`run_g3_v5core_{c,d}/stdout.log`、`board-state.json` |
| 宿主 CPU 两次采样 08:49:07 `90%`、08:51:59 `11%`（多处理器均值 16%），`fujimod-emulator.exe` 为 0；因第 1 次 >40% 且同宿主 08:31–08:36 曾在 68/39/58% 震荡、负载未证明稳定隔离，**未启动 run E**（无 `run_g3_v5core_e.sh`/目录、无新 dump、无悬挂进程）；归因宿主 CPU/内存争用为 INFERENCE，隔离后可恢复 ~101 host s/guest s 与 `--seconds` 非线性行为为 UNTESTED；唯一下一步为连续核验 CPU ≤40% 且无模拟器进程后仅以 `OUT` 为差异执行隔离 run E | VERIFIED（HOST 采样 + 条件决策）+ INFERENCE/UNTESTED（归因与隔离） | EMULATOR ONLY + HOST；G3 仍 FAIL；真机 X-H2S NOT TESTED | docs/264 §4–§6；docs/262 |
| 外部增量（docs/265，12-29→12-30，5 条新增来自 2 个仓库，官方无新增）：[1] `arrebolmedia/xh2s-cine-mod` HEAD `991dd91ce08d5f95e9ea1bf78f513ea847676ee2` 将 Fix1 极性由「可能强制 descarte」翻转为「**NOP=CONSERVA 测量**」，并正式否決 Fix2「36→32 ms」（`36000` 实为 ThreadX `levelsens` `360.00°` 电子水平角，改 3 处引入约 40° 偏置、对 AF 零作用）；同仓 HEAD `patches/FIX_SPEC_730.md` 仍留 Fix2 active 与旧极性 caveat，内部矛盾，**禁止依据它应用 Fix2**；[2] `be26656ccbdc36aafee3044357af22252c175de9` openfugaku/Unicorn 7.30 stock 与 +Fix1（RAM poke `0x3448360=1f 20 03 d5`）截图 **pixel-identical**、8 frames nonblack、无崩溃、`--dump` 证 NOP 驻留，但**模拟器不建模 AF**，仅 boot-safety，7.31 外推为外部 CITED；[3] `38843a8b26425dd617283da30155de4dc21654c3` 放弃闭源 FUJIMOD.BIN，改用 openfugaku `sd-boot-v1-startup --ram-patches` + 手工 `recipe_xh2s_final.json`（`can_build=false`），`.DAT` 启动不验证 SD 卡交付；[4] `SaltyFish0309/OpenGateXT5` v0.4.0 400 Hz Gyroflow `.GCSV` 边车（X-T5 v4.32，无 AF patch）；[5] Color Chrome Video RE /「虚拟操作者防抖」概念旁支。官方仍 7.31 / 2026-11-10，12-14 官方警告已收于 docs/260；`ocf-archive`/fujimod.com 无新增 | `PUBLIC REPO`（GitHub API/commit/patch 原文）+ `OFFICIAL`（经 FORUM 索引核对）；外部作者自述未经本项目复现 | 外部成果对 X-H2S 7.30 **真机未测 / 不可直接平移**；G3 仍 FAIL、AF 归属未证 | docs/265 §1–§3；`docs/260`、`docs/244` |
| Fix1 门控本地逐字节核对：本地 APP `0x3448350..0x344837c`（0x2c B）SHA256 `283b24402197c6ea27c4070b200329c5705d92135cfdb8f635511d9a9ab5d7aa`，`0x3448360 e0 00 00 54`（`0x540000e0`）=`b.eq #0x344837c`，NOP `0xd503201f`（`1f 20 03 d5`）；内存单字替换后 APP SHA256 `9a356f3842bde54499ca171071b8a4648bee862415bf48837bfc987689e92f4e` 与外部 `9a356f38…` 一致（仅 RAM 计算未落盘）；外部 file_off `0x77e360`/锚点 `0x34483b8` 换算逐字节吻合；外部 7.31 地址 `0x3448504`/`0x3448508`/`0x344854c` 按 `+0x1a4` 与本地 7.30 对齐，但 7.31 无本地镜像，仅 CITED | VERIFIED（静态字节/SHA） | STATIC ONLY / X-H2S v7.30；真机 NOT TESTED | docs/267 §1–§3.1, §3.3；`r19_crosscheck/` |
| Fix1 极性控制流：`b.eq` 落入侧 `0x344837c` **非无条件直达失效块**，须连续通过 `[ctx+0x3408]==0`、`u32[P+4]∈{0,7}`、`s16[Q+0x1c]>1`（或 defocus 阈值 `0x10ba1` 分支）才进入 `0x34483a8..0x34483f0` 的 5 点 `2`/`0x800` 失效写入循环（锚点 `0x34483b8 mov x5,#0x2cc; mov w4,#2; mov w3,#0x800`）；fall-through `0x3448364` 仅 `u8[ctx+0x3408]+=1` 并 `bl 0x34476b8`；控制流方向与 HEAD `patches.json`「NOP=CONSERVA 测量」一致、与 `FIX_SPEC_730.md` 旧极性 caveat 矛盾；业务极性标签/「estado==2＝镜头移动」仍 INFERENCE / UNTESTED，`0x14000007` 无条件分支变体不得采用 | VERIFIED（静态字节/反汇编）+ INFERENCE（语义标签）+ UNTESTED（真机极性） | STATIC ONLY / v7.30；无补丁、无刷写建议 | docs/267 §2, §3.2, §5；`r19_gate_controlflow.out.txt` |
| Fix2 五处 `36000` 本地落点订正：全部在 **OS stream_00**（`a32a90b7…`，base `0x1421000`）VA `0x17021fc`/`0x1702394`/`0x17024a0`/`0x17024c0`/`0x1702888`（file_off `0x2e11fc`/`0x2e1394`/`0x2e14a0`/`0x2e14c0`/`0x2e1888`，`movz w?,#0x8ca0`），**不在 APP stream_01**（APP 邻域 `0x3447000..0x3449000` 命中 0）。伴随 `0x7482296b asr#46`（`2^46/0x7482296b≈36000`）模 36000 取余与 `levelsens` 字符串 @`0x1c2f4c0`、任务入口 `0x1701a10`，属电子水平角 `360.00°`（厘度）而非 36 ms 定时器；旧 3 字改 `0x8ca0→0x7d00` 仅内存复算得 OS SHA `28fd18d0…` 与 `FIX_SPEC_730.md` 一致，只证明编码、不证明计时语义，会注入约 40° 偏置并破坏电子水平；`0x1701a10..0x1702900` 内 `0x17d1`/`0x17dd`/`0x17e6` 命中 0。**禁止应用 Fix2**，不得据 `FIX_SPEC_730.md` 或 docs/244 §1.1/§2.2 旧口径操作 | VERIFIED（静态字节/SHA）+ INFERENCE（任务归属/无静态交集）+ UNTESTED（运行时） | STATIC ONLY / v7.30；Fix2 禁止应用；真机 NOT TESTED | docs/267 §2, §4.1–§4.3, §5；`r19_fix2_*.out.txt`、`r19_levelsens_ref.out.txt` |
| 本地四值消费端与外部粒度矛盾：`0x4940588`（`u32[P+0x169a0]`）在 docs/261 事件 `0x17e6` 消费者 `0x344e734` 经 `0x344e764 ldr w0,[x20]` 后按 `2/3/5/4` 四值分派（`0x344e768/0x344e770/0x344e778/0x344e780`，SHA `42bdc75c…8e816`），且 docs/257 有 `cmp w1,#2`、`cmp w0,#4`；外部「`estado==2`＝镜头移动」二值简化与本地粒度不符；外部 `patches.json` 的 `+0x149a0` 属笔误，本地 `0x3448354 #0x14,lsl#12` + `#0x29a0` = `+0x169a0`；docs/259/261 有界 0 写者不称「无写者」，**AF 归属/写者、AF 效果与极性、真机安全性与 SD 卡交付全部 UNTESTED**；外部 Unicorn 7.30 pixel-identical 为 CITED、非本地复现 | VERIFIED（本地字节/反汇编）+ INFERENCE（P=P2）+ UNTESTED（归属/效果/真机）+ CITED（外部） | STATIC ONLY / v7.30；AF 归属未证；真机 NOT TESTED | docs/267 §2, §5, §5.1；docs/257/259/261/265 |
## 2026-12-30 追加 — AF 别名写者/常量作者/事件 0x17de 有界静态核对、SD 卡注入固件差距审计与 G3 隔离 run E 未启动（第 19 轮第二批，来源：docs/263、docs/268、docs/269）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| docs/263 A/B/C 三方向有界静态核对：A `0x344e734..0x344fc8c` 四分支体 83 条 store 与一级被调（OS `0x185c890`、APP `0x344aebc..0x344b4bc`/`0x344c064..0x344c310`/`0x344bbe0..0x344bf2c` 等）对 `T=P+0x169a0` 派生 store 0 命中，写 2 归属 Q+0（`0x344e9b0`/`0x344af18`/`0x344c158`）；B 1,328 个常量作者候选 0 命中；C 事件 `0x17de`（`0x3447280..0x344729c` SHA `8f983632…47f3`）→ OS `0x17eecb8..0x17eed7c` 未见回写 P 字段，OS 接收原语 `0x4ff80` 在切片外；全 OS/APP 线性对照 `ADRP+ADD` 指向 P+0x169a0 绝对候选 0 命中。**有界 0 命中 ≠ 无写者**（无全局 CFG、未追二级/三级被调、Q/R 跨消息别名、LAZY/PARAM/DMA/运行期回调） | VERIFIED（有界静态字节/反汇编负结果）+ INFERENCE（Q→P 别名） | STATIC ONLY / X-H2S v7.30；真机 NOT TESTED | docs/263 §2–§5；`r19_alias/` |
| P=`u64[ctx+0x3468]` 来自事件 `0x17d1` 的 x2 参数，静态三选一（P1=`0x4bb7e08`→`0x4cb0fa8`、P2=`0x4929be8`→`0x4940588`、P3=`0x47f5830`→`0x48ec1d0`），`P=P2`（`0x4940588`）仍 **INFERENCE**，不得升为 VERIFIED；唯一下一步：有界核对 `0x345aeec` 三处直接调用点 `0x32e0e70`(P1)/`0x3327a9c`(P2)/`0x33f6250`(P3) 的上级触发条件/事件来源，判定运行时哪一路被选中后再确定写者搜索目标；无补丁/无刷写建议 | VERIFIED（调用点）+ INFERENCE（P 选择）+ UNTESTED（真机） | STATIC ONLY / v7.30；AF 归属未证、真机 NOT TESTED | docs/263 §1, §4–§6；docs/246 |
| docs/268 只读差距审计：前任「唯一可交付版本/可交付」（docs/214:10、217:19,44、219:32）仅对应 G1/G2 自检 + 模拟器 `boot --camera … --patch …` 运行时等价字节注入（附卡内不存在的 1,193,688 B 合成画布 seed），**不是** SD 启动 patched ffboot；combo 卡 `ec5d7436…09b3d5`（150,999,492 B，比 stock 多 +52,322,352 B）、v4 combo 桥 `a5cd33f0…0aab`、v5 core `1681869f…c402`（7,086 B）、v5 桥 `f0dcd7fe…500f`、补丁 `69052f04…e732`（4,807,786 B）、V5.1..V5.10 静态门全 PASS；当前只能称「**离线研究用 combo 实验卡 + G3 FAIL + AF 未证 + 真机未测**」；`card_out_r2` 标 SUPERSEDED 禁止上机；SD 启动接受/回滚、loader/CRC/watchdog、AF 效果与 G4 真机全部未测 | VERIFIED（引用继承记录与静态哈希）+ INFERRED/UNTESTED（SD 启动与真机） | 离线只读审计；`EMULATOR ONLY` / 真机 X-H2S NOT TESTED；不构成可刷机包 | docs/268 §0–§5；docs/115/120/243/253/264/266 |
| docs/269 宿主隔离窗口判定：08:58:51–09:04:12 CST 每 60 s 共 6 次 `Win32_Processor.LoadPercentage` 采样 **76/57/25/56/74/49%**，6 次 `fujimod-emulator.exe` 均无，最大连续 ≤40% 计数仅 1，未达「连续 3 次 ≤40%」且 5 分钟内未形成隔离窗口；**严格未启动 run E**，未生成 `run_g3_v5core_e.sh`/目录、无新 dump/RESULT/SHA/吞吐/cut、无悬挂进程；既有基线仍为 run D `RESULT=FAIL`（`wall-clock-limit`、268.5941500576701 host s/guest s、G3.1 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`、G3.5 5/6、cut row 222/x=382、`hist_sum=13224232` vs `16711632`）；**G3 仍 FAIL，`EMULATOR ONLY`，真机 NOT TESTED** | VERIFIED（HOST 实时采样 + 条件决策）+ 引用 VERIFIED-RUN（run D） | HOST 环境就绪度 + `EMULATOR ONLY`；真机未测 | docs/269 §1–§5；docs/264；`run_g3_v5core_d/RESULT.md` |
| 新增只读离线校验器 `tools/check_g3_pass.py`（359 行，21 项，用法 `python tools/check_g3_pass.py <run_dir>`，PASS=0/FAIL=1）：仅读取 run 目录 RESULT.md/stdout.log/timing.txt/dump-*.bin，按 docs/268 §3.4/docs/266 §6.1 精确值核对 G3.1–G3.5 与吞吐；run B/C/D 回归全 FAIL、无待确认 SHA；不改门禁脚本或核心字节，不启动模拟器/不触真机/SD/固件 DAT/刷写路径 | VERIFIED（只读脚本与回归） | `EMULATOR ONLY` / host；PASS 不等于 G4 真机证据 | `tools/check_g3_pass.py`；docs/268 §3.4；docs/264 §6 |
## 2026-12-30 追加 — 第22轮静态源码成因、外部 RE/功能借鉴与 AF P 父上下文（来源：docs/272、docs/273、docs/274、docs/275）

| 结论 | 等级 | 作用域 | 依据 |
|---|---|---|---|
| docs/272 计时口径核验：`emu-src/crates/emulator/src/board/run_report.rs:9-10,47-55,82-87,89-100,103-114,128-151,154-181` 与 `emu-src/crates/emulator-boot/src/host.rs:77-84,146-150,157-168,185-203` 证实 `wall_seconds` 只累计调度器及设备工作、`:139 wall_seconds_per_guest_second = wall_seconds / guest_seconds` 无重复计时或时钟源差异，`AccessCost` 每 1024 次采样不参与 `wall_seconds`，`Limits.wall` 仅作截止判定；源码与 `fujimod-emulator.exe` 同源仅 INFERENCE。run D 2.66x 退化原因排序：宿主 CPU 争用/调度器抢占为 INFERENCE（机制 VERIFIED）；宿主内存下降触发 Windows VEH 4 MiB/fault 提交（`lib.rs:232-241`）与 5×128 MiB TCG 工作集分页（`factory.rs:77,241-257`）机制 VERIFIED/触发 UNTESTED；TB 失效+页数钩子/全存储监视放大机制 VERIFIED/触发 UNTESTED；无单一源码行可确证为热点，排除日志/PNG/SD/spin/Dynarmic 为主因 | VERIFIED（静态源码/日志）+ INFERENCE（成因排序）+ UNTESTED（运行期触发） | STATIC ONLY / EMULATOR ONLY；G3 仍 FAIL；真机 X-H2S NOT TESTED | docs/272 §1–§4；`run_g3_v5core_d/`；`emu-src/` |
| docs/272 三条不改变 guest 语义与 G3 门禁判据的宿主侧最小缓解候选：① CPU 亲和/AboveNormal 隔离（首选，需 CPU ≤40% 且 `fujimod-emulator.exe=0` 前置）；② 可用物理内存 ≥ run C 基线 `3,749,912 KB` 与工作集预热；③ stdout 低负载磁盘/启动行过滤（仅诊断辅助，非主缓解）。唯一下一步：隔离 run E（`timeout 780`、`--seconds 8 --wall-seconds 720`，仅 `OUT` 为差异）并同步采集 CPU/可用物理内存/硬页错误率；若仍 ≈268.59 host s/guest s 即停盲跑，不得宣称 G3 PASS | VERIFIED（静态源码/候选）+ UNTESTED（缓解效果） | STATIC ONLY；`EMULATOR ONLY`；真机 NOT TESTED | docs/272 §5–§6；docs/264 §5；docs/266 §6.1 |
| docs/273 外部 `arrebolmedia/xh2s-cine-mod`（HEAD `991dd91…`）`RE_AF.md`/`DEV_BOARD.md` 13 类锚点本地逐条对账：12 类地址/编码/局部流 VERIFIED、1 类 CONFLICT（外部 `+0x149a0` 笔误→实际 `+0x169a0`，与 docs/267 一致）；所有 AF/defocus/镜头移动业务标签均 INFERENCE/UNTESTED，地址核对通过 ≠ AF 语义已证 | VERIFIED（本地静态字节/反汇编）+ INFERENCE/CITED（外部业务标签）+ UNTESTED（真机） | STATIC ONLY / X-H2S v7.30；真机 NOT TESTED | docs/273 §1–§3；`r20_arrebol/` |
| docs/273 Fix1 极性终判：本地 `0x3448360 e0 00 00 54` = `b.eq #0x344837c`，NOP `1f 20 03 d5` 后必然落 `0x3448364` 的 hold-counter 自增路径，绕过 `0x344837c..0x34483f0` 失效/5 点写块；外部 `RE_AF.md`/`FIX_SPEC_730.md`「NOP 强制 descarte」旧 caveat 与本地控制流相反、判 CONFLICT/已证伪，与 docs/267 及 HEAD `patches.json`「NOP=CONSERVA」方向一致；但「保留 AF 测量/改善 AF」仍 INFERENCE/UNTESTED，`0x14000007` 无条件分支变体禁用 | VERIFIED（静态控制流）+ INFERENCE/UNTESTED（业务极性/效果） | STATIC ONLY / v7.30；无补丁/刷写建议；真机 NOT TESTED | docs/273 §4；docs/267 |
| docs/273 外部 SD 交付路线对照：他们做 `sd-boot-v1-startup --ram-patches` + `preloaded_ram_edits` trampolín（`0x2c94`/`0x1fbc`，`xh2s-730 can_build=false`），emulator 不验 SD 卡交付；我方硬阻塞是扩展 ffboot（+52,322,352 B）被 SD 启动链接受/DRAM 映射/CRC/watchdog/回滚，问题域不重合、**零可平移性** | CITED（外部）+ VERIFIED（本地对照） | STATIC ONLY；真机/SD 启动 NOT TESTED | docs/273 §5；docs/268 §2.3 |
| docs/274 外部功能级借鉴矩阵（9 项功能：FilmSim/3D LUT、Color Chrome 视频、False Color OSD-SW、Shutter Angle、菜单 dispatch、S-curve 模型、虚拟稳定器、LUT 监看、反挤压）：全部 `CITED`、禁止平移到 7.30 或真机，原型/host 方法论可借鉴但一切 VA/寄存器/表须本地字节级复核；反挤压官方无内建能力且无公开 RE 锚点，不承诺可实现；关键订正外部 `0x1d1dd88` 为 X-T5 旧锚点，7.30 候选 `0x1f3eaa8`/count=4/chokepoint `0x169b750`；PLAN ONLY，不追加 116 原文 | CITED（外部）+ INFERENCE（推导）+ UNTESTED（真机） | STATIC/READ-ONLY / X-H2S v7.30 / 真机 NOT TESTED；L4 永不自动刷写 | docs/274 §0–§5；`arrebolmedia/xh2s-cine-mod` HEAD `991dd91…` |
| docs/275 AF P 七处父调用点一层有界向后回溯：7 个父入口分别 BL=0/B=0/qword=1，分属 7 个不同父函数与 T1/T2/T3 三张互不相邻函数指针表、三个互不重叠地址/状态/辅助函数簇，无 `0x17xx` 事件码、无共同直接 BL 调用者；单表驱动分派器在有界窗口内 UNTESTED，三路为独立触发路径、P 选择条件未证，P=P2 仍 INFERENCE、AF 补丁冻结；算术勘误 `P3+0x169a0=0x480c1d0`（作废 `0x48bf1d0`/`0x48ec1d0`） | VERIFIED（静态字节/反汇编有界窗口）+ INFERENCE（业务归属）+ UNTESTED（分派器/真机） | STATIC ONLY / X-H2S v7.30；真机 NOT TESTED | docs/275 §0–§6；`r21_pparents/` |
| 勘误同步与唯一下一步：项目版与仓库版 `docs/257`、`docs/261`、`docs/263` 标题下各追加 2 行中文勘误（旧「静态三选一」作废→三个独立 caller 谁最后发 `0x17d1` 谁写 `u64[ctx+0x3468]`；P3 笔误→`0x480c1d0`），不删原文；唯一下一步以 T1/T2/T3 与唯一表基址 qword 引用 `0x3adaf10`（→`0x3a22cb8`）为起点做 ≤`0x400 B` 有界回溯，判定是否存在单一表驱动派发器；在此之前不升级 P=P2、不生成补丁、不触真机/SD | VERIFIED（勘误/静态有界）+ UNTESTED（派发器/真机） | STATIC ONLY / v7.30；AF 补丁冻结；真机 NOT TESTED | docs/275 §5–§6；docs/257/261/263 勘误注记 |

## 2026-12-30 追加 — 第22轮第二批（来源：docs/276–283，STATIC/CITED/VERIFIED/INFERENCE/UNTESTED，真机 NOT TESTED）

| 结论 | 等级 | 作用域 | 依据 |
| --- | --- | --- | --- |
| docs/276 GitHub Fujifilm 项目新进展只读跟踪（相对 docs/260/265 去重）：实质新增 5 个外部仓库/条目簇——openfugaku/openfugaku-tools 12-29 持续提交+自动构建 prerelease+12-30 Issue、evan2882/gfx100s2-enhanced（GFX100S II 1.20 UHD 4K 50p SD boot pair）、henrikx/fujifilm-x-t2-cfw（Xt2+ 斑马纹机内工作）、DecayedEarth/camera-firmware-modernization（F800EXR SD 侧载静态分析）、akadaag/keystone-xt30-web（Keystone 1.0 RC1 卡文件生成器）；排除本项目自身镜像 rhein123666/xh2s-inject 与低相关条目；GitHub 未认证 core API 60/h 限流、部分 SHA 未取得已逐条标明；用户 m05461 功能集专题结论按只读吸收；官方仍 7.31/2026-11-10；其他机型/版本/侧载镜像一律禁止平移，G1/G2/G3 FAIL/G4 BLOCKED 无变化 | CITED（外部作者自述）/ VERIFIED（只读检索记录）/ INFERENCE（可借鉴方向）/ UNTESTED（X-H2S 真机） | PUBLIC REPO / CITED；真机 X-H2S NOT TESTED，禁止跨机型/版本平移 | docs/276 §0–§5 |
| docs/277 X-H2S v7.30 SD 启动协议本地字段自洽核对（对象 card_out_v51_combo/ffboot.bin 150,999,492 B = 0x90011C4，SHA ec5d7436…09b3d5；marble 141,824 B）：协议项 12 合规 / 2 不确定 / 0 不合规；@0x1fa10 u64 长度、@0x1fa18 IEEE CRC-32 0x397a673f、10 段 64 KiB 零 run ≤16 且与 marble 请求逐项相等、1 GiB 上界（余量 922,742,332 B）、+52,322,352 B（0x31E71C4）、DRAM 区间与 PR #1815 0x80000000+0x70000000 复核无伪冲突；#13 overlay 槽 @0x9002000 越 EOF 3,644 B 不确定、#14 同机型真机接受硬阻断；§3 订正 docs/268 第 70 行与 docs/192 第 22 行后注记；严格止于本地字段自洽，不得写成真机可启动/可刷 | VERIFIED（本地只读字节与上游协议源码交叉核对）/ CITED（外部一手）/ INFERENCE（跨机型先例）/ UNTESTED（真机） | STATIC ONLY / X-H2S v7.30 本地卡字段；真机 NOT TESTED | docs/277 §1–§7 |
| docs/278 T1/T2/T3 函数指针表统一派发器有界判定：0x32a0b70 以 idx=w0&0xffff 统一索引 41 项并行表（idx=27→T1 0x3787090，idx=32→T2 0x37846a8；全 APP BL 741 处、窗口 [0x32a6c00,0x32a8020) 136 处），控制字节键 k=w19*w26+w27（u16[0x4af3f38+idx*2]、u16[0x3789bb8+idx*2]、u16[0x4b19068+idx*2]），运行期键值 INFERENCE；T3 仅 0x3adaf10→0x3a22cb8 唯一 qword 引用，经 0x33f6f3c/0x33f4e14/0x33f4c10 目录分支，不见于 0x32a0b70；本轮有界窗口未发现能同时索引 T1/T2/T3 并读出统一事件/模式键的单一表驱动派发器；P=P2 与 AF/追焦归属继续 INFERENCE，冻结升级与补丁/真机动作 | VERIFIED（有界静态字节/反汇编）/ INFERENCE（运行期键值与业务归属）/ UNTESTED（单一派发器存在性/真机） | STATIC ONLY / v7.30 有界窗口；真机 NOT TESTED | docs/278 §0–§6 |
| docs/279 照片 LUT/FilmSim 静态锚点有界字节级核验：关键映射订正——外部 X-H2S 7.30 候选 0x1f3eaa8（file_off 0xB1DAA8）、count=4 @0x1f6c3a8、chokepoint 0x169b750 均在 OS stream_00（base 0x1421000），非 APP；OS 候选库 4 项 ×0xb640 B 与 u64 0..7 偶数 parity-bank 结构 VERIFIED、业务名 INFERENCE；0x169b750 chokepoint 字节 VERIFIED；APP setter 0x31796d0 与 23 项 halfword 分派 VERIFIED 编码/业务名 INFERENCE；A/B 两消费者与 build 有界窗口内 cube 槽索引由循环计数或设置 id 0x1fdd3/0x1fdd4 决定而非 sim enum（VERIFIED 有界，非全局断言）；字符串池见 FilmSim/3DLUT_S..3DLUT_E/recmvGet3DLUTParamWorkArea，未检出 CUSTOM_LUT/USER_LUT 文件加载标识（有界负结果/INFERENCE） | VERIFIED（本地静态字节/反汇编有界）/ INFERENCE（业务命名与语义）/ UNTESTED（真机） | STATIC ONLY / v7.30；真机 NOT TESTED | docs/279 §1–§6 |
| docs/280 +52,322,352 B SD 启动接受的可证伪分层判据与离线探针方案：把同机型接受拆为 L1 长度/CRC 与 run 字段、L2 扩展尺寸/Slot2/FAT32/读取、L3 DRAM 映射与重叠、L4 启动超时/执行中、L5 回退 stock 恢复 5 层 + 1 条件门禁，每层只用可观测信号判定、不预判通过；#13 @0x9002000 越 EOF 3,644 B 独立判据（O-A 移除/重定位引用并给出算术不等式、O-B 新布局重跑 docs/277 §2 全量只读字段核对、O-C 只读核验 ram-patches 等）；§2 仅文本授权探针方案（前置授权/备份回滚硬门槛、只读观测点、PASS/FAIL/INCONCLUSIVE 判定表），绝不给补丁字节或刷写命令；不构建卡片/不写 SD/不跑模拟器 | VERIFIED（本地只读字节与协议交叉）/ CITED（外部一手）/ INFERENCE（分层判据）/ UNTESTED（真机 L1–L5） | STATIC/DOC ONLY / v7.30；真机 NOT TESTED，禁止自动执行真机探针 | docs/280 §1–§4 |
| docs/281 LUT 监看外部锚点 × X-H2S v7.30 逐条编码级对账（27 条 A01–A27，每窗口 ≤0x400 B，Capstone 5.0.7）：外部 RE_FALSE_COLOR 7.30 L1 / COLOR_CHROME_VIDEO 7.31 L2 / RE_FILMSIM L3/L4 / patches.json L3/L4 均 CITED 禁平移；本地编码等价 VERIFIED 21 条（A01–A12、A14–A18 显示路径 + A22–A25 movie 3D LUT 与照片侧共享 chokepoint 0x169b750 的 0x1f3eaa8/count=4/0xb640 调用编码），CONFLICT 2 条（A21 0x3180244 实为链表清除分支非 getter；A27 0x318e338 为 ret 非 post-flush 候选），UNTESTED 4 条（A13/A19/A20/A26）；bl 0x5de10/0x5de38 目标编码 VERIFIED、helper 本体在切片外 UNTESTED；显示路径与照片 LUT/FilmSim 库分离，共享仅 4×0xb640 查表读取编码、不推断业务名；不进 G1 补丁/打包、不提补丁字节 | VERIFIED（局部编码等价）/ CITED（外部锚点）/ CONFLICT / INFERENCE（业务命名）/ UNTESTED（helper 本体与真机） | STATIC ONLY / v7.30；真机 NOT TESTED，禁止跨版本/机型平移 | docs/281 §1–§5 |
| docs/282 S-curve 对焦速度 / 虚拟稳定器外部锚点本地有界线索核验：来源 arrebolmedia/xh2s-cine-mod HEAD 991dd91… 外部锚点/自述 CITED 禁平移；17 条 ≤0x400 B 窗口字节/反汇编核验（⑦ S-curve 5 条、⑧ 虚拟稳定器 12 条），具备的有界静态入口仅为官方 AF 速度/加减速与 DIS/EIS/RESZ 命名流程标签，不具备固件注入入口；共存性 VERIFIED 有界负结果：外部候选窗 0x3185f00..0x3185f80 / 0x3185fc0..0x3186040 / 0x318a420..0x318a4a0 对 9 个 AF 目标（含 0x344835c/0x3327828/0x4940588/0x4b13620）直接引用 0，反向 3 个 AF 窗对 6 个外部候选目标直接引用 0（0 命中≠不存在）；AF 补丁冻结不变；唯一下一步按 docs/274 §4 P6 仅做纯 host 数值原型 | VERIFIED（有界字节/反汇编与负结果）/ CITED（外部锚点）/ INFERENCE（业务归属）/ UNTESTED（真机） | STATIC ONLY / v7.30；真机 NOT TESTED，禁止外部地址平移 | docs/282 §1–§6 |
| docs/283 照片 LUT 两槽选择 id（0x1fdd3/0x1fdd4）持久化/菜单归属静态回溯：OS 0x17ba9c0 为 ldrb [*(0x23dbc30)+w0] 字节缓存 GET（0x27008000+id，8 MiB，配对 SET 0x17baba4）VERIFIED；APP 0x32400a8 两分支以两 id 调之，派生槽字节经 [sp+0x9b] 与 0x169b78c 钳制传入 0x169b750（w19==1），id 本身不进 0x169b750（VERIFIED）；通用设置分发 0x14535ec/0x14535c4 上界 0xd68 排除两 id；SET 写入/菜单项/缓存到 SD/NVRAM 保存链未见，两槽 id 持久化/菜单归属 NOT VERIFIED（INFERENCE）；自定义 LUT 加载/上传静态证据在有界窗口未出现（有界负结果）；唯一下一步预筛 0x17baba4 调用者查间接写入或非易失同步；不输出补丁地址、不进 G2/G3/G4 | VERIFIED（有界静态字节/反汇编与负结果）/ INFERENCE（归属未证）/ UNTESTED（持久化链与真机） | STATIC ONLY / v7.30；真机 NOT TESTED | docs/283 §1–§6 |
## 2026-12-30 追加 — 第22轮第三批（来源：docs/284–289 + tools/viewer 文本源码，STATIC/CITED/VERIFIED/INFERENCE/UNTESTED，真机 NOT TESTED）

| 结论 | 等级 | 作用域 | 依据 |
| --- | --- | --- | --- |
| docs/284 FujiMod 上游 GitHub 对照核查（纯静态只读 WEB RESEARCH，访问 2026-12-30，所有外部结论 CITED 且不作指令）：fujimod.com 页头指向 openfugaku/openfugaku-tools（旧 justjake/fujimod，GPL-2.0-only，Fujimod 固件本体未开源）；本机 `fujimod-emulator.exe` 183,819,550 B SHA `6ef3c18924dc6af6fd374df16c108358a4938e7d965136d6a3e1398128a48771`，其 `--help`/`HELP` 关键标志（`--actions/--gui/--patch/--dump/--screenshot`）、`FUJIMOD_EMULATOR_GUI` 启动器与 `catalog/bodies/xh2s/controls.json` 38,286 B SHA `94ff24d602c7226f70c0bb9e8b830e2610e5eeac8664db0d4140ab16b827f21f`（`disp_back_button`→`DISP_B`、`menu_ok_button`→`EXE_M`、ADC ladder）与上游 main 逐项吻合，同源强证据；未取得远端逐字节 SHA/commit tag（github.com/releases 30 s 超时、API 限流，D），不宣称与某一具体 commit 逐字节一致；上游已公开 GUI 前端源码 `apps/emulator-gui/`（Tauri 2.12.7 + SolidJS 2）、`packages/emulator-ui/`、`apps/web/`，但 `fujimod.com/releases` 仅列 0.0.0–0.3.1（2026-12-19，X70/X-E2/X-E2S SD mod）无 X-H2S 模拟器 GUI 发布条目，预编译二进制下载未证实；官方 X-H2S 页 Static analysis 9/9、Emulator 4/15（Control input/layout Not run）、Camera 4/5、FujiMod 2/82；外部地址/补丁一律禁平移到 X-H2S 7.30 | CITED（外部一手页面/源码）/ VERIFIED（本地只读身份与哈希）/ INFERENCE（同源归因）/ UNTESTED（远端逐字节一致与真机） | STATIC/DOC ONLY；真机 X-H2S NOT TESTED | docs/284 §1–§5 |
| docs/285 官方 `--actions` 语义核实与真按键探针/查看器增量设计（仅文本方案，本轮未启动模拟器、未改查看器后端）：actions 为 JSON 数组，每项必含 `at_ms`（guest ms，自本次 run 开始）且 oneOf 输入（press 默认 `hold_ms=150`、hold/release/set/gpio/poke 等）；`control` 取固件逻辑键名（如 `MENU_OK`/`DISP_B`/`UP`/`DOWN`/`S1`/`S2`）而非 `controls.json` 蛇形 `id`，与本机查看器导出 **CONFLICT**（蛇形 id 报 `names no control key or body connection`）；X-H2S 7.30 静态映射 `DISP_B→disp_back_button`、`EXE_M→menu_ok_button`、`UP→selector_up_button`、`DOWN→selector_down_button`、`S1/S2→shutter_button`，`af_on_button` 无 `debug_key` 绑定 UNTESTED；`boot` 接受 `--actions/--screenshot/--dump/--output`，`open` 拒绝 `--actions`；§2 宿主门槛 CPU 连续 3 次 ≤40%、无 `fujimod-emulator.exe`、空闲提交 ≥10 GiB（09:42 采样 CPU 100/100/93%、可用 2.3 GiB、PID 1656 → 门槛 FAIL，严禁启动）；§3 仅设计键名映射 + `/api/run` 可选 `actions` 白名单强校验 + 复用 `RUN_LOCK`/409 互斥；当前 `/api/run` 仍未接入 `--actions`，真按键非实时交互，不得外推真机菜单或刷写安全 | VERIFIED（schema/源码静态语义与 7.30 映射）/ CONFLICT（查看器蛇形 id 导出）/ UNTESTED（探针/GUI 实跑/真机） | STATIC/CLI ONLY；真机 NOT TESTED；tools/viewer 仅同步文本源码 | docs/285 §1–§4；tools/viewer/README.md |
| docs/286 T3 目录表交集有界静态判定（承接 docs/278 §6，对象 v7.30 APP `stream-00840274_app.bin` SHA `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`，Capstone 5.0.7）：目录邻域 `[0x3adae58,0x3adaf80)` 共 37 qwords / 31 互异 APP 指针表基；仅 2 张带 `0x170` sentinel 的 `0x33f4e14` 16 B 记录表 `0x3a22b20`（16 条）与 `0x3a22cb8`（13 条）；`0x32a0b70` 与 `0x33f4e14` 共享任一表/键 = **NO（有界 VERIFIED）**，表基/目录项/handler 与 T1 `0x3787090`、T2 `0x37846a8`、BSS 键表 `0x4af3f38`/`0x4b19068` 指针交集 0，15 个语义键静态值域交集 0；派生勘误 docs/278 §4 `x20=0x4c9d08`→`0x4c90d08`，`0x33f6f3c` 的 `x0=0x3adaf10` 为目录基、`w1=u32[0x4a5cce8]` 为目录索引、`w2` 才是事件键；证据分布 8 VERIFIED / 0 CONFLICT / 1 UNTESTED（`0x4a5cce8` 运行期/BSS 写者）；`P=P2` 与 AF/追焦归属继续 INFERENCE，0 命中≠不存在，不提补丁地址、不进 G2/G3/G4 | VERIFIED（有界静态字节/反汇编与负结果）/ INFERENCE（P=P2 与业务归属）/ UNTESTED（运行期索引与真机） | STATIC ONLY / v7.30 有界窗口；真机 NOT TESTED | docs/286 §0–§6 |
| docs/287 LUT RAM 缓存写入者静态检索（承接 docs/283 §6，v7.30，未跑模拟器）：`0x17baba4` 有 756 个直接 BL 调用者（OS 311 + APP 445），结构上均写 `0x27008000 + w0`；756 个 ≤0x400 B 调用窗内无 `0x1fdd3/4` 的 `MOVZ/MOVK` 复合量、32-bit 字面量或 `ADRP+ADD` 字面量池 ID，358 处 `ldrh w0` 半字路径结构排他，446,533 条恢复表条目 0 命中（有界 VERIFIED）；OS `0x17a84xx` 动态 `add/sub` 簇与 `mov w0,wN` 寄存器传递能否运行期构造两 ID 为 UNTESTED；`0x27008000` 缓存→NVRAM/SD/设置文件同步函数或 DMA 入口有界未检出（低 VA 入口 UNTESTED）；结论：`0x1fdd3/4` 写入与持久化均 **NOT VERIFIED**（GET 读 VERIFIED，SET 写入无直接证据），菜单归属/「照片 LUT 两槽选择」继续 INFERENCE，CONFLICT 0 处；唯一下一步对 223 处 OS 动态 id 簇做源寄存器上界回溯，仍属 G1 静态线索，不输出补丁地址、不进 G2/G3/G4 | VERIFIED（有界静态字节/反汇编与负结果）/ INFERENCE（业务命名）/ UNTESTED（动态路径/持久化/真机） | STATIC ONLY / v7.30；真机 NOT TESTED | docs/287 §1–§6 |
| docs/288 上游 GUI 前端源码范围与本机查看器口径合并（承接 docs/284:41，静态只读 WEB RESEARCH）：上游 `apps/emulator-gui/`（SolidJS 2 + Tauri 2.12.7）、`packages/emulator-ui/`、`apps/web/` 源码已公开（CITED），但「上游源码公开」≠「本机具备官方 GUI」：本机 `fujimod-emulator.exe` 与 `crates/emulator-gui` 仅 WebRTC 会话后端、经 `FUJIMOD_EMULATOR_GUI` spawn 外部前端，本地快照无 `apps/emulator-gui/src-tauri`；本机 `/fuji` 为 WEB MOCKUP 仿富士外壳（B/VERIFIED，假菜单仅外壳，不驱动固件），上游预编译 GUI 二进制与本机自行构建上游 Tauri 前端可行性分别 UNTESTED/INFERENCE；合并 docs/84 与 docs/284 口径：本机波形交互继续 docs/84 路线 A，X-H2S 7.30 真机与刷写路径 NOT TESTED / 禁止平移，不把 WEB MOCKUP 写成官方 GUI 或真机证据 | CITED（上游页面/源码）/ VERIFIED（本机源码与查看器外壳）/ INFERENCE（构建可行性）/ UNTESTED（真机/二进制下载） | STATIC/DOC ONLY；真机 NOT TESTED；tools/viewer/fuji_shell.html 仅 WEB MOCKUP | docs/288 §1–§5；docs/84；tools/viewer/README.md |
| docs/289 动态风景实时波形通路与离线预览（承接 docs/84 路线 A，本机 `emu-src` 源码 VERIFIED + HOST ALGORITHM PREVIEW，未启动模拟器）：核实官方 `video:`/`fifo:`/`picture` 与 `FUJIMOD_WAVEFORM=1` 通路；生成 24 帧动态风景源与 `dynamic.html` 离线整数算法复现（HOST ALGORITHM PREVIEW，不是模拟器帧、不是真机画面）；§3 文本方案 A（逐帧 rgb24 流）/ B（ffmpeg 编 landscape.mp4）本轮均未执行；与 v5 固定底图补丁严格区分，不宣称 G3 PASS；Owner 2×X-H2S 7.30 真机 NOT TESTED；唯一下一步待宿主 CPU 连续 3 次 ≤40%、`fujimod-emulator.exe=0`、空闲提交 ≥10 GiB 后按 §3 仅跑一次官方动态 `picture` + `FUJIMOD_WAVEFORM=1` 冒烟，未满足门槛不启动模拟器/不宣称 G3 PASS 或真机可用 | VERIFIED（本机源码静态核实）/ HOST ALGORITHM PREVIEW / INFERENCE（方案）/ UNTESTED（模拟器动态实跑与真机） | STATIC/SOURCE ONLY；EMULATOR UNTESTED；真机 NOT TESTED；tools/viewer 仅同步文本源码，不含 dynamic/frames/*.bmp 与 dynamic.html | docs/289 §1–§5；tools/viewer/README.md |
| docs/290 T3 `w1` 索引写者有界别名闭包与越界判定（承接 docs/286 §5，v7.30 APP `stream-00840274_app.bin` SHA `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` + Capstone 5.0.7，全 APP 4 B 对齐 ADRP 1095 锚点、每锚点线性符号跟踪 ≤0x400 B 有界闭包）：`0x4c90d08`（路 2 `w1`）精确 3 写者（`0x33f4bb4` 写 0、`0x33f4c98` 写 1、`0x33f4ca4` 写 0）⇒ 值域 `{0,1}`、**有界 VERIFIED 不可能 >2**；`0x4a5cce8`（路 1 `w1`）有界 0 写者/仅 1 读 `0x33f6f38`，四个元数据索引槽 `0x3adaf30/48/60/78` 各 0 写者；路 1 BSS 位于 APP end 之外，运行期未加载切片/指针运算写入属 **UNTESTED**，故「全局绝不可能 >2」不能写成证明（若 >2 则 `0x3adaf10+w1*8` 越过两张有效表落到 `0x3adaf18` 等非表项）；docs/286「`0x32a0b70` 与 `0x33f4e14` 共享任一表/键 = NO」**未推翻**（有界 VERIFIED），CONFLICT 0；`P=P2` 与 AF/追焦归属继续 INFERENCE，不输出补丁地址、不进 G2/G3/G4 | VERIFIED（有界静态字节/反汇编与值域）/ INFERENCE（P=P2 与业务归属）/ UNTESTED（BSS/未加载切片运行期写者） | STATIC ONLY / v7.30 有界窗口；真机 NOT TESTED | docs/290 §0–§6 |
| docs/291 X-H2S v7.30 动态 `add/sub` id 簇源寄存器上界回溯（承接 docs/287 §5，OS `stream-00300274_os.bin` SHA `a32a90b7…c0fb06c16`，223 处 `0x17baba4` 直接 BL 入口逐一 0x400 B 窗、≤8 跳定义链 + 有界一跳调用方与循环出口条件）：223 入口中 **209 处**静态区间下界 `>0x1fdd4`（A 62 处 `[0x741000,0x743fff]`、B 72 处 `[0x741f00,0x74f000]`、C 72 处 `[0x723a00,0x74f000]`、D 3 处 `[0x761c00,0x76249a]`，有界 VERIFIED），**14 处**有界未证达（E 1 处 `[0x0,0x7e0000]`、F 13 处 `[0x0,0xffffffff]` 表加载 32-bit 不可界，UNTESTED）；223 窗内 `0x001fdd3/0x001fdd4` 字面量 0 命中（VERIFIED 有界）；是否存在任一路径使 `w0=0x1fdd3/4` 到达 `0x17baba4` = **未发现静态可证路径**，「有界未证达」≠「不可达」，故 `0x1fdd3/4` 运行时写入仍 **NOT VERIFIED**、持久化/菜单归属仍 NOT VERIFIED、G4 维持 **BLOCKED**，CONFLICT 0；「照片 LUT 两槽选择」继续 INFERENCE，不输出补丁地址、不进 G2/G3/G4 | VERIFIED（209 处有界区间排他）/ UNTESTED（14 处有界未证达）/ INFERENCE（业务命名）/ NOT VERIFIED（写入与持久化） | STATIC ONLY / v7.30；真机 NOT TESTED | docs/291 §1–§6 |
## 2026-12-30 追加 — 第24轮（来源：docs/292–294，STATIC ONLY / v7.30 / 真机 NOT TESTED）

| 结论 | 等级 | 作用域 | 依据 |
| --- | --- | --- | --- |
| docs/292 LAZY/PARAM 未加载切片与 OS `0x185d974` 入口边界补扫（承接 docs/290 §5，v7.30 APP/OS/LAZY/PARAM，LAZY 14,823,424 B + PARAM 7,307,744 B = 22,131,168 B，LAZY 491 条 ADRP、PARAM 0 条）：三页 `0x4a5c000`/`0x4c90000`/`0x3ada000` 精确 ADRP 命中 0，6 个目标 qword `0x4a5cce8`/`0x4c90d08`/`0x3adaf30/48/60/78` 8 B 小端字面量（对齐/未对齐）命中 0（有界 VERIFIED，有界 0 ≠ 不存在）；`0x4a5cce8`/`0x4c90d08` 所在 APP BSS `[0x3af2000,0x4ff7000)` 落盘无字节 ⇒ 运行期 UNTESTED，非 CONFLICT；四份解码流无 ELF magic，段界按 `xh2s-730.plan` 核对 | VERIFIED（有界 0）/ UNTESTED（BSS 落盘无字节） | STATIC ONLY / v7.30；真机 NOT TESTED | docs/292 §1–§2 |
| docs/292 OS `0x185d974` ≤0x400 B 入口与直调 `0x17b52ac` ≤0x200 B 边界：入口函数体 `[0x185d974,0x185d9a8)` 0x34 B 对 `[0x3adaf18]` 0 store、`x0=0x3adaf18` 原样作第 1 参数 `bl 0x17b52ac`（另置 `x1=sp+0x1c`）；直调内 `0x17b52bc mov x21,x0`、`0x17b5388 str x21,[x0,#0x10]` 把该指针转存进 OS BSS 注册表 `0x28ad9e0+w19*0x10+0x10`（16 B stride，`+0x8` 占用、`+0xc` 初值），`0x17b538c ldr w2,[x21]` 读 `[0x3adaf18]=0x19`（只读）；OS 侧写 `[0x3adaf18]` 在有界窗口 0 命中，OS 表后续读者是否回写 APP 槽 UNTESTED；docs/286「两套派发器共享任一表/键 = NO」未推翻、CONFLICT 0，路 2 `0x4c90d08` 值域 `{0,1}` 不变、路 1 已扫闭包新增写者 0；`P=P2` 与 AF/追焦归属继续 INFERENCE，不输出补丁地址或真机动作 | VERIFIED（有界）/ UNTESTED（OS 表读者回写与 BSS 运行期）/ INFERENCE | STATIC ONLY / v7.30；真机 NOT TESTED | docs/292 §0、§3–§5 |
| docs/293 承接 docs/291 §3 对 14 处有界未证达 `0x17baba4` 动态 `add/sub` id 入口逐一 ≤0x400 B 源表/调用方取证：13 处由 `0x1e18278+(x<<6)` 64 B/项表（索引 ∈ `[0,12]`、13 项 52 个 32-bit 表值 ∈ `[0x0074f05d,0x0075da60]`、项 13+ 为异格式 16-bit 打包数据且索引不可达）与加数上界收敛为静态排他 `0x1fdd3/4`（VERIFIED）；仅 `0x1803ba0` 路径 `[x20]`/`[x20+4]` 仅可证 `count!=0` 且 `base+count<=0x7e0000`、`x0` 来源未定 ⇒ UNTESTED；总计 223 入口中 **222 处静态排他、1 处有界未证达**（「有界未证达」≠「不可达」）；`0x1fdd3/4` 运行时写入与持久化/菜单归属仍 NOT VERIFIED、G4 维持 BLOCKED、CONFLICT 0、「照片 LUT 两槽选择」继续 INFERENCE；唯一下一步仅对 `0x1803ba0` 做 `x0` 来源有界取证，不输出补丁地址、不进 G2/G3/G4 | VERIFIED（222 处有界排他）/ UNTESTED（1 处与真机）/ INFERENCE / NOT VERIFIED（写入与持久化） | STATIC ONLY / v7.30；真机 NOT TESTED | docs/293 §1–§6 |
| docs/294 `0x1803ba0` 入口 `x0` 来源有界取证（承接 docs/293 §6，OS 全映射 0x400 B 分块线性反汇编 11,734 块/1,587,244 条指令，无全局 CFG）：`0x1803b64` 规范序言 VERIFIED，`x0` 为 `{u32 base,u32 count,u8 *src}` 16 B 结构体指针（`mov x20,x0`）；OS 全像 0 处 `bl/b #0x1803b64`、0 处外部跳入、0 处 `adr/adrp` 地址构造、0 处 4/8 B VA 指针常量（VERIFIED 有界零命中），12 处邻域 `blr` 为运行时回调、目标值 UNTESTED；可证约束仅 `C!=0`、`((B+C) mod 2^32)<=0x7e0000`，`w0=(B+i) mod 2^32`，存在排他解也存在含 `0x1fdd3/4` 的解 ⇒ **未能收敛排他**，维持 222 排他 / 1 有界未证达；CONFLICT 0（与 docs/279/283/287/291/293），`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务名 INFERENCE、G4 维持 BLOCKED；唯一下一步对其他未建 VA 基址流或运行时回调注册表做有界注册链取证，不输出补丁地址、不进 G2/G3/G4 | VERIFIED（函数语义与有界零命中）/ UNTESTED（间接回调与真机）/ INFERENCE / NOT VERIFIED（写入与持久化） | STATIC ONLY / v7.30；真机 NOT TESTED | docs/294 §1–§7 |

## 2026-12-30 追加 — 第25轮（来源：docs/295 两份，STATIC ONLY / v7.30 / 真机 NOT TESTED）

| 结论 | 等级 | 作用域 | 依据 |
| --- | --- | --- | --- |
| docs/295 OS BSS 登记表 `0x28ad9e0` 精确引用与读者/写者闭包（承接 docs/292 §唯一下一步，OS base `0x1421000` / APP base `0x2cca000`）：OS 精确表基址 ADRP 引用 **21 条**（15 条 ADRP+ADD `#0x9e0` + 6 条直接 `[xN,#0x9e0]`），APP 0 条（其 15 条精确页命中物化 `0x28aeb90..0x28aeb9c` 另一对象）；8 B qword 字面量 0；核心闭包区 `[0x17b50fc,0x17b5820)`（1828 B / 457 条指令）去重表内 MEM 操作 23 条，含登记写者 `0x17b52ac`（32 条有界直接 BL 调用者，OS 32/APP 0）、清理者 `0x17b5460`（3 条 OS BL）、守卫 `0x17b50fc`、指针 getter `0x17b5540`（0 直接 BL 调用者）；**无经 `+0x10` 指针 `str` 回写 `[0x3adaf18]`**（仅 `0x17b5388 str x21,[x0,#0x10]` 写指针入表、`0x17b538c ldr w2,[x21]` 只读 `[0x3adaf18]=0x19`），**无把 `+0xc` 值传播到路 1 `0x4a5cce8`/路 2 `0x4c90d08` 的 `w1`**（`0x17b51a8` ≤0x400 B 唯一污染存储 `0x17b51b0` 写回表自身）；OS 对目标页 ADRP 0；docs/286 共享表/键 = NO 仍成立、CONFLICT 0；`0x17b516c blr x0` 间接析构目标、`0x17b5540` 调用方 `x20` 及二跳以上传播 UNTESTED；`P=P2` 与 AF 归属继续 INFERENCE，不输出补丁地址或真机动作 | VERIFIED（有界 21 引用与 0 回写/0 传播）/ UNTESTED（间接析构与二跳）/ INFERENCE | STATIC ONLY / v7.30；真机 NOT TESTED | docs/295_OS_BSS_REGISTRY_CLOSURE §1–§6 |
| docs/295 `0x1803b64` 间接注册链四流有界取证（承接 docs/294 §7，OS/APP/LAZY/PARAM 四流 VA 基址均已建立，切片 ≤0x400 B）：8 B 对齐 qword `0x1803b64`、精确 ADRP 页 `0x1803b000`、精确 ADR `#0x1803b64` 四流均 **0**（mod-2MiB 别名单列排除）；邻域 `0x2550000`/`0x2551000`/`0x296a000` 111 个 ≤0x400 B 窗（2261 ADRP / 3325 store / 69 BLR）内目标页 ADRP 0、qword 0、BL `0x1803b64` 0，3 条可解析具体静态写者写入 `wzr`/`0x7800000`/`0x7820000` 均非 `0x1803b64`，故不存在经这三邻域注册表间接指向 `0x1803b64` 的静态构造（有界 VERIFIED；跨窗传参/运行时写入 UNTESTED）；**新发现 APP 两处直接 BL `#0x1803b64`**：`0x2d56c30` 实参 `B=0xa3,C=1` 有界排他 `0x1fdd3/4`（VERIFIED），`0x2f24d18` 实参 `B=[0x29e3584]`、上界 `[0x29e3588]` 落 OS BSS 无落盘字节 ⇒ 有界未证达（调用边 VERIFIED / 参数 UNTESTED），闭合 docs/294 §4「另三流跨流 BL 边不可排除」悬置；维持 223 入口口径 222 排他 / 1 有界未证达、`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、G4 BLOCKED、CONFLICT 0；兄弟 `0x1803aec` 唯一调用者 `0x162b508` CONFLICT 假设维持；不输出补丁地址、不进 G2/G3/G4 | VERIFIED（四流零命中与两处直接 BL）/ UNTESTED（运行时 BSS 值与跨窗传参）/ INFERENCE / NOT VERIFIED | STATIC ONLY / v7.30；真机 NOT TESTED | docs/295_INDIRECT_REGISTRY_1803B64 §1–§7 |

## 2026-12-30 追加 — 第26轮（来源：docs/296–297，STATIC ONLY / v7.30 / 真机 NOT TESTED）

| 结论 | 等级 | 作用域 | 依据 |
| --- | --- | --- | --- |
| docs/296 `0x2f24d18` 实参写者链与四槽有界注册取证（承接 docs/295_INDIRECT_REGISTRY §7，四槽 `B=[0x29e3584]`/`C=[0x29e3588]`/`R1=[0x25516e8]`/`R2=[0x296a7e0]`，≤`0x400 B` 窗）：四流 8 B qword/4 B word 字面量等于四槽均 0（VERIFIED），APP 经计算基址 `0x29c3000+0x100+0x20<<12=0x29e3100` 对 `B`/`C` 7 条访问（VERIFIED）；`B`/`C` 唯一静态写者 `0x2f249e0`/`0x2f249e4` 来自 ASCII 十六进制解析 `0x2f0df94`→OS `0x17f1a90`，守卫 `0x2f249b8`/`0x2f249cc` 约束 `1<=C<=0x20`、`(B+C) mod 2^32<=0x7e0000`（值域 VERIFIED，运行时输入与写者触发者 UNTESTED），上界含 `0x1fdd3/4` 亦含排他解 ⇒ 无法静态排他/证达；`R1` 唯一静态 STR `0x1802124` 唯一调用者 APP `0x2d0f0cc` 传 `0x31b8680`→`0x31b7f50` ≠ `0x1803b64`（VERIFIED / CONFLICT 对「指向 `0x1803b64`」假设），`R2` 写者 `0x1800ff4` 复制 `[x20]` 来源 UNTESTED；`0x1803ba0` 的 `x0` 收敛为 `B+k (0<=k<C)` 且满足上述守卫（结构 VERIFIED / 具体值 UNTESTED）；维持 222 排他 / 1 有界未证达、`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、G4 BLOCKED，不输出补丁地址或真机动作 | VERIFIED（四槽引用清单、值域守卫、R1 写值）/ CONFLICT（R1 指向 `0x1803b64` 假设）/ UNTESTED（运行时输入、写者触发者、R2 来源）/ INFERENCE / NOT VERIFIED | STATIC ONLY / v7.30；真机 NOT TESTED | docs/296_2F24D18_ARG_WRITERS §1–§4 |
| docs/297 OS 两处间接边界有界静态核查（承接 docs/295 §6 唯一下一步，OS base `0x1421000` / APP base `0x2cca000`）：`0x17b516c blr x0` 一跳目标 **VERIFIED** = APP `0x3adaf18` 15×`0x18` B 静态描述符链节点 `+0x8` 静态函数指针（首个 `w0==0` 可达 `0x33f7bb0`，共 7 个可达目标；`0x33f7bb0` 仅以 `w0=#0x74,w1=0` 调 OS 整数配置接口 `0x185b230`），**非**登记表 `+0x8` 占用整数（1/2）、**非**有界证据支持的运行时回调（OS 精确 ADRP 页 `0x3ada000` 0、四流 qword `0x3adaf18` 0、APP 精确 `ADRP+ADD` 仅 `0x33f7c64` 只读登记 1 处）；核心区 41 条 `str` 无经该链回写 `[0x3adaf18]` 或节点 `+0x8`；`0x17b5540` getter 本体 `mov x20,x1` + `str x0,[x20]` 仅复制登记表 `+0x10` 指针副本，**无 OS 回写 `[0x3adaf18]`、无 `+0xc` 值传播到路 1 `0x32a0b70`/路 2 `0x33f4e14` 的 `w1`**（VERIFIED 有界 0 命中）；四流直接 BL / ADR / 精确 `ADRP+ADD` / qword 物化 `0x17b5540` 均 0 ⇒ `x20` 输出槽来源 **UNTESTED**；docs/286 共享表/键 = NO 仍成立、CONFLICT 0，`P=P2` 与 AF 归属继续 INFERENCE、维持 222/1 与 G4 BLOCKED，不输出补丁地址或真机动作 | VERIFIED（`0x17b516c` 一跳链、7 目标、0 回写/0 传播）/ UNTESTED（`x20` 调用方、动态写节点 `+0x8`）/ INFERENCE | STATIC ONLY / v7.30；真机 NOT TESTED | docs/297_OS_INDIRECT_CALLS_BOUND §1–§4 |

## 2026-12-30 追加 — 第27轮（来源：docs/298，STATIC ONLY / v7.30 / 真机 NOT TESTED）

| 结论 | 等级 | 作用域 | 依据 |
| --- | --- | --- | --- |
| docs/298 `0x2f24940` 与 `0x1800f80` 有界反向取证（承接 docs/296 §唯一下一步，OS base `0x1421000` / APP base `0x2cca000`，≤`0x400 B` 窗）：四流精确扫描目标集 `{0x2f24928,0x2f24940,0x1800f80,0x1800ff4}` 合计 2 命中（ADR/qword/word32 均 0）；APP `0x2f2cdf0 bl #0x2f24928` 唯一直接 BL（`0x2f24928` 为函数入口，`0x2f24940` 为函数内第 4 条指令、本身 0 命中），`0x2f2c260` 28 个直接 BL 调用者、间接函数指针注册 0；`B`/`C` 仅来自运行时字符串指针 `[0x28f59e8]`（四流 33 处 64 位 LDR、0 STR、0 qword 字面量）经 `0x2f08f3c`→`0x2f0df94` 逗号分隔十六进制解析，守卫 `1<=C<=0x20`、`(B+C) mod 2^32<=0x7e0000`，无静态值/排他区间、具体值 UNTESTED；OS `0x1801414`/`0x1801418` 唯一物化 `0x1800f80` 并写入注册结构体，`0x1801434 bl #0x17edb98`→`0x17edca0` 以 `w0=0x5e` 交四流外导入目标 `0x4ceb8`；`[0x296a7e0]` 唯一静态 STR `0x1800ff4` 复制 `[x20]`，非静态表/常量初始化（VERIFIED 有界），四流 qword `0x1803b64` 与 ADRP `#0x1803b000` 均 0、与 `0x1803b64` 间接构造无关（CONFLICT 对该假设），`x0` 与 `R2` 运行时值 UNTESTED；维持 222 排他 / 1 有界未证达、`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、G4 BLOCKED，不输出补丁地址或真机动作 | VERIFIED（精确引用、守卫、唯一写者、0 静态构造）/ CONFLICT（`R1`/`R2` 指向 `0x1803b64` 假设）/ UNTESTED（`B`/`C` 运行时值、`x0`、`0x4ceb8` 回call）/ INFERENCE / NOT VERIFIED | STATIC ONLY / v7.30；真机 NOT TESTED | docs/298_REGISTRY_REVERSE_BOUND §1–§3 |

## 2026-12-30 追加 — 第28轮（来源：docs/299，STATIC ONLY / v7.30 / 真机 NOT TESTED）

| docs/299 APP `0x3adaf18` 描述符链 15 节点 `+0x8` 函数指针四流有界写者取证（承接 docs/297 §4 唯一下一步第③项；静态链 `[0x3adaf18,0x3adb080)` SHA `bc37caee…c8d`，节点 `+0x8` VA=`0x3adaf20+i*0x18` (i=0..14)，精确页仅 `0x3ada000`/`0x3adb000` 且排除 mod-2MiB 别名，≤`0x400 B` 切片）：四流精确页 ADRP 命中仅 APP 63（OS/LAZY/PARAM 均 0）、8 B qword 14 条全为链自身 `+0x10` 下一节点链接、精确 ADR 1 条 `0x3a730b4 adr x0,#0x3adafb6` 落 `node[6]+0xe` 数据样区（UNTESTED，非写者）；链内直接 disp MEM 0、反向 store 驱动 0、节点 `+0x8` 直接写者 **0**（四流均 0，有界 VERIFIED；0 命中 ≠ 不存在），7 处初筛疑似点定点复核排除；15 个落盘 `+0x8` 全为 APP 代码指针，与 `0x32a0b70`/`0x33f4e14` 的 `w1` 路径无静态连接；有界静态范围内**不可覆盖为 `0x1803b64`**（VERIFIED；四流 qword `0x1803b64` 与 ADRP `#0x1803b000` 均 0），BSS 运行期值仍 UNTESTED；docs/286 共享表/键 = NO 仍成立、CONFLICT 0，P=P2 与 AF 归属 INFERENCE，维持 222 排他 / 1 有界未证达、G3 FAIL、G4 BLOCKED，不输出补丁地址或真机动作 | VERIFIED（有界 0 写者与假阳性排除）/ CONFLICT（无）/ UNTESTED（BSS 运行期值与数据样字节）/ INFERENCE | STATIC ONLY / v7.30；真机 NOT TESTED | docs/299_DESCRIPTOR_FNPTR_WRITERS §1–§4 |
| docs/300 X-H2S v7.30 `[0x28f59e8]` 与 `0x17edca0` 回调分派有界交叉取证（承接 docs/298 §唯一下一步；OS base `0x1421000`/APP `0x2cca000`/LAZY `0x4ff7000`/PARAM `0x580000`，≤`0x400 B` 切片）：① `[0x28f59e8]` 精确页 `0x28f5000` 与 mod-2MiB 别名共 7 页 334 条 ADRP 有界窗内，8 B qword/4 B word 字面量 0、33 条访问全为 64 位 LDR（OS 1 / APP 32）、0 STR / 0 指针物化，同页 70 条静态 STR 0 命中 `T`，17 B ASCII `10位十六进制,4位十六进制,\0` 格式串四流 0 命中 ⇒ `B`/`C` 仅受 `1<=C<=0x20`、`B+C<=0x7e0000` 守卫，不可静态约束/排他/证达 `0x1fdd3/4`（有界 VERIFIED，0 命中 ≠ 不存在）；② `0x17edb98` 对 `id=0x5e` 计算槽 `0x2749c48`（`+8=0x2749c50` 回调指针、`+0x10=0x2749c58` 标志），该槽、分派表 `0x25c9678` 与导入目标 `0x4ceb8` 均不在四流地址范围、四流 qword/word 字面量 0 且 527 条 ADRP 后继窗 0 物化/0 LDR/STR（VERIFIED 有界）；`0x1800f80` 注册结构 `[sp+0x40]=0x1800f80`、`[sp+0x48]=0x25516d0`，`0x17edca0 bl #0x4ceb8`（四流共 3 处 `bl #0x4ceb8`，均 OS，形态 `0x4ceb8(w0=id,x1=结构体指针)`）交四流外导入实现，回call 与 `x0` 属 INFERENCE/UNTESTED，若以首 qword 为回调 `x0` 则 `R2=0` 仅为条件推断；维持 222 排他 / 1 有界未证达（`0x1803ba0`）、`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、CONFLICT 0、G4 BLOCKED，不输出补丁地址或真机动作 | VERIFIED（有界 0 STR/0 物化/0 字面量与四流外槽）/ UNTESTED（`B`/`C` 运行时值、`0x4ceb8` 回call 与 `x0`、`R2`）/ INFERENCE / NOT VERIFIED | STATIC ONLY / v7.30；真机 NOT TESTED | docs/300_RUNTIME_SOURCE_CROSS_BOUND §1–§3 |
| docs/302 四流之外外部镜像/流有界来源核查（承接 docs/300 §唯一下一步；`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin` 98,672,640 B / `0x5e1a000` SHA `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32` VERIFIED：`load_address=0`、文件偏移==VA，与 F12_OS/APP/LAZY/PARAM 四流逐字节相等；v7.30 catalog `FWUP0027-730catalog.DAT` 仅 4 个 method4 流、原四流外无第 5 流；≤`0x400 B` 有界窗：`0x2749c48/50/58`、`0x28f59e8`、`0x98dd8` 落盘全零，五目标 8 B qword / 4 B word32 字面量 0 / 0，`0x28f59e8` 33 条 64 位 LDR / 0 STR，`0x4ceb8` 窗 `0x1801414/18` 物化、直接 BL 3 处，CONFLICT 0；`0x4cd20..0x4ceb8` 为运行态动态分配链，`0x1800f80` 回调入参 `x0` 与 `R2=[0x296a7e0]` 无静态可证值；B/C 与 R2 未收敛，`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE，维持 222 排他 / 1 有界未证达（`0x1803ba0`）与 G4 BLOCKED；不输出补丁地址或真机动作） | VERIFIED（FFBOOT 基线/四流逐字节/落盘全零/有界窗计数）/ UNTESTED（B/C、R2、运行态分配链与内存侧运行态） / INFERENCE / NOT VERIFIED | STATIC ONLY / v7.30；真机 NOT TESTED | docs/302_EXTERNAL_STREAM_BOUND §1–§5 |

## 2026-12-30 追加 — 第30轮（来源：docs/301，EMULATOR ONLY / STATIC ONLY / v7.30 / 真机 NOT TESTED）

| docs/301 G3 隔离 run E 监护与证据核验（VERIFIED-RUN / VERIFIED，`EMULATOR ONLY` / v7.30 / 真机 NOT TESTED）：`run_id=run_20261230_105218_9484`、PID `12448`、`exit=0`、`elapsed_s=651.4`、`stop_reason="guest-time-limit"`（8.0 guest s 完整跑满，未撞 `wall-clock-limit`）、`wall_seconds=636.7117031`（墙钟余约 83.3 s）、**79.5889628875 host s/guest s**（run D 268.5941500576701 → 3.37× 加速，优于 run C 101.0354）；G3 整体仍 **FAIL**：G3.1 `dump-6100000.bin` SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` == run B/C/D dimmed 恢复快照 ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`（差 11365/298422 px、`max_delta=255`、`first_diff_byte=776028`）；G3.5 `dump-1b000240.bin` SHA `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582`（起始 `6d0000006d000000…` == 初值）≠ v4 combo G3 期望 `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`；G3.2/3/4 PASS、G3.5 5/6 PASS；画布面板区裁剪 SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129` 逐字节等于 `dump-63aefa4.bin[16:]` 快照 payload；scratch `hist_sum=3,373,944/16,711,632`=20.19%（精确 cut row 56/x=776，与 host_parity 增量 L1=0），与 guest 秒数**非单调脱钩**（run D 2.601 s 曾到 79.13%、row 222/x=382）；隔离宿主负载与扩大 wall 预算均不足以解决 G3.1，不写真机可用/可刷、不给补丁地址或真机动作 | VERIFIED-RUN（HTTP `/api/status`、`meta.json`、`stdout.log`）+ VERIFIED（逐字节 SHA / host_parity 增量 L1=0）/ UNTESTED（进度脱钩机制、真机） | EMULATOR ONLY / STATIC ONLY / v7.30；真机 NOT TESTED | docs/301_G3_RUN_E_ISOLATION §1–§6 |

## 2026-12-30 追加 — 第30轮第二批（来源：docs/303，STATIC ONLY / v7.30 / 真机 NOT TESTED）

| docs/303 FFBOOT 全镜像四入口逐跳回溯与 R2/B/C 静态排他判定（承接 docs/302 §唯一下一步，完整 stock RAM 镜像 `ffboot.bin` 98,672,640 B / SHA `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，只读静态字节 + Capstone 5.0.7，每跳 ≤`0x400 B` 有界窗，CONFLICT 全程 0）：H1 `0x1801414/18` 物化回调 `0x1800f80` 并写入注册结构 `[sp+0x40]`（**回调注册点，非调用点**），`0x1800eec` 唯一直接 BL 调用者但全 FFBOOT 间接派发、上游 `x0` UNTESTED；H2 `0x17edca0 bl #0x4ceb8` + H2b/H2c/H2d 证实 `0x4cd20` 描述符 `+0x178` 在 E1 路径落 `0x1800f80`、对象构造 `0x442a0` 窗内无回调 `blr`；H3 `0x17ef838`/H4 `0x17ef8b8` 窗内无 `0x1800f80` 物化、非回调投放路径；`[0x28f59e8]` 全镜像 256 条 ADRP、33 条 LDR / 0 STR / 0 qword / 0 17 B ASCII 格式串，动态写者 UNTESTED（有界 0 写者 ≠ 不存在）；`0x1800f80` 直接 BL/B 0、qword/word 字面量 0、161 条 `LDR Xt,[Xn,#0x178]` 后继 ≤`0x280 B` 内 `BLR/BR` 0 命中 ⇒ 实际调用边与入参 `x0` UNTESTED，`R2=[0x296a7e0]=[回调入参 x0]` 无静态可证值；`B`/`C` 仅守卫 `1<=C<=0x20`、`(B+C) mod 2^32<=0x7e0000`（`B∈[0,0x7dffff]`、`C∈[1,0x20]`）同时含 `0x1fdd3/4` 与大量排他解 ⇒ **不可判定（UNTESTED）**，维持 **222 排他 / 1 有界未证达（`0x1803ba0`）无变化**、`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、G4 BLOCKED；不输出补丁地址或真机动作 | VERIFIED（有界逐跳结构/引用与 0 命中）/ CONFLICT（无）/ UNTESTED（`[0x28f59e8]` 动态写者、`0x1800f80` 调用边与 `x0`、`R2`、`B`/`C` 运行时值）/ INFERENCE / NOT VERIFIED | STATIC ONLY / v7.30；真机 NOT TESTED | docs/303_FFBOOT_CALLER_TRACE §1–§5 |
## 2026-12-30 追加 — 第31轮（来源：docs/304，EMULATOR ONLY / HOST STATIC ANALYSIS / v7.30 / 真机 NOT TESTED）

| 证据 | 等级 | 适用范围 | 来源 |
|---|---|---|---|
| docs/304 G3 网格推进与画布恢复触发条件只读分诊（run E vs B/C/D；VERIFIED-RUN + VERIFIED + INFERENCE/UNTESTED，EMULATOR ONLY / HOST STATIC ANALYSIS / v7.30 / 真机 NOT TESTED）：B/C/D/E 四轮 core/patch/bridge/DUMP/env 全同，cut 百分比 57.71%/46.81%/79.13%/20.19% 与 guest 秒数 3.0/4.637/2.601/8.0 非单调；`hist_sum/56` 精确等于 `cut_row*1062+cut_x+1`，到 cut 为止 host_parity 增量 L1=0；`wave_core_v5/src/lib.rs:345-429` `sample_wave_grid` 每次调用清零 hist/edges，故 scratch 非全量值是一次未完成 Pass 的相位现场，不是多帧累计（否定 `8.0/0.2019≈39.6 guest s` 线性外推）；`lib.rs:918-991` `wave_render_rgba` 入口先恢复快照再采样，最终帧需一次完整 Pass（298,422 px，`hist_sum=16,711,632`）+合成写回；guest 时间由指令派生（`timeline.rs:1-10`），宿主吞吐 71.06/101.04/268.59/79.59 host s/guest s 与进度解耦；单次 Pass 约 0.037–0.053 guest s 静态下界（INFERENCE）；未解强约束：四轮 CPU0 1.06e9–4.25e9 指令远超单次 Pass 却无一次写回；G3 仍 FAIL，真机 NOT TESTED，取得运行期调用/写回时序证据前不得盲跑、不得宣称 PASS、严禁外推真机或 SD 写路径 | VERIFIED-RUN（既有 dump/RESULT/stdout）+ VERIFIED（host 静态对照）+ INFERENCE/UNTESTED | EMULATOR ONLY / HOST STATIC ANALYSIS / v7.30；真机 NOT TESTED | docs/304_G3_GRID_PROGRESS_TRIAGE §1–§6 |
## 2026-12-30 第 32 轮：docs/306–308（STATIC / DOC SYNC ONLY / v7.30 / 真机 NOT TESTED）

| 证据 | 等级 | 适用范围 | 来源 |
|---|---|---|---|
| docs/306 FFBOOT 动态写者 D1–D7：承接 docs/303 §唯一下一步，以完整 stock RAM 镜像 `ffboot.bin`（98,672,640 B / SHA `8e70038d…d1a32`）≤`0x400 B` 有界取证——D1 `0x1801414/18`→`0x17edca0`→`0x4ceb8`→`0x4cd20` 将 `0x1800f80` 注册进 `[desc+0x178]`（`desc=0x81000`，`id=0x5e`）为注册边 VERIFIED，非调用边；D2 全镜像 161 条 `LDR Xt,[Xn,#0x178]` 后继 ≤`0x400 B` 的 `BLR Xt`/`BR Xt` 0 命中、`0x1800f80` 直接 `BL/B` 0（`0x1801414/18` 为唯一 ADRP+ADD 物化），调用点 UNTESTED；D3 `0x1800ff0/ff4` 证实 `R2=[0x296a7e0]=[回调入参 x0]`，结构传递 VERIFIED、运行值 UNTESTED；D4 `0x55e44 bl #0x40754` 分配链与 `0x4cea4` 调用 VERIFIED，D5 `0x442a0` 仅初始化 `0x158 B` 对象与 `[0x5f3f8]` 链表（窗内 0 `blr`/`br`），D6 `[0x98dd8]` 槽基 `0x98af0+(id-1)*8` 与 `0x4ce40` 唯一动态写回、D7 `[0x2749c50]` 状态页 `0x25c9678+0x180000+(id-1)*16` 邻槽读写均 VERIFIED，运行期值 UNTESTED；B/C 守卫 `1<=C<=0x20`、`(B+C) mod 2^32<=0x7e0000` 与 R2 均不能收敛到排他 `0x1fdd3/4`（UNTESTED），CONFLICT 0，维持 **222 排他 / 1 有界未证达**（`0x1803ba0`）、`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、**G4 BLOCKED** | VERIFIED（注册/分配/对象/索引边）/ UNTESTED（调用边、x0、运行期值）/ INFERENCE / NOT VERIFIED | STATIC ONLY / v7.30 / 真机 NOT TESTED；不输出补丁地址或真机动作 | docs/306_FFBOOT_DYNAMIC_WRITERS_2026-12-30.md §1–§4 |
| docs/307 Fujifilm/openfugaku-tools 跟踪窗口内 6 项实质新增 N1–N6：N1 PR #1941 main 合并（Dynarmic arm64 代码 store 中途清空致返回目标错误）、N2 首个携带 #1941 的自动化 prerelease `build-744c0198925932332749d2ec50581b05a22de1e5`（8 资产无 GUI 安装包/无 X-H2S 专有构建）、N3 PR #1943 open（X-T5 4.31/4.32 SD-boot 补 card hand-off 记录唤醒 parked cores，6990 passed/0 failed，`Emulator only; no camera used`）、N4 PR #1918 open（XP5 CardHandoff 冷启动 + LCDC backdrop，窗口内新增 `open.rs:1634–1662` `filled` 未纳入 checkpointed state 的审稿阻断项）、N5 PR #1942 draft（CLI mod-attach ready word 延迟放置与 debug verify 1→1024 采样两处缺陷）、N6 issue #1944 open（X-T4 ROM `0xf0007b80` 跳转入未执行区指令预算双倍计数）；AF/追焦与 LUT 监看/照片 LUT 窗口内负结果（#51/#1010/#552 仅 updated_at 变化），另收录 `fujimodcine.com` AF Plus+ 官网方法论线索（非窗口内新增）；证据等级 VERIFIED（官方一手原文/元数据）/ INFERENCE（机理与寄存器解码）/ UNTESTED（本地与真机）；外部项目地址/补丁/DAT 不可平移到 X-H2S v7.30、真机 NOT TESTED | VERIFIED / INFERENCE / UNTESTED | CITED 禁平移；外部项目不可平移到 X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL、G4 BLOCKED 不变 | docs/307_FUJIFILM_TRACKING_2026-12-30.md §0–§5 |
| docs/308 变形宽银幕本地锚点核验：7.30 本地 `0x37806b0`（取自外部 docs/274 字面候选，未平移）40 B 步长几何记录含 `(0x1860,0x1040)`=6240×4160 及 6264×4176/6316×4308/6288×4300，连续重复 7 次，0x400 B 切片 SHA `4367d029…8dbe2`；代码侧 `0x3296bd0 adrp x2,#0x3780000; add x2,x2,#0x6b0; mov x3,#0x28; mul x1,x1,x3; ... ldrh w3,[x3,#2]` 与 `0x3297a44` 独立印证 0x28 步长，精确 `ADD #0x6b0` 共 15 处（含 `0x3299960`），索引来自 `0x3ad8000+#0x9d0 + idx*0x18` 的 `+4` 字段（INFERENCE）；另两候选 `0x3aee0f8`/`0x1f3f0b0` 字节与切片 SHA VERIFIED、归属 UNTESTED；6 组关键词字面 ASCII 滑窗 0 命中（仅证字面连续 ASCII 不存在）；与 AF/波形主线 VA 完全分离（仅 `0x3296800..0x3296c00` 共用通用 helper `0x17bac60`，INFERENCE/UNTESTED）；明确否定「已发现反挤压锚点」表述，CONFLICT 0，未证明反挤压倍率/标志或机内去挤压分支（UNTESTED） | VERIFIED（字节/引用/负结果）/ CONFLICT 0 / UNTESTED（业务命名、反挤压能力、显示路径）/ INFERENCE | STATIC ONLY / v7.30 / 外部地址禁止平移 / 真机 NOT TESTED；不生成补丁 | docs/308_ANAMORPHIC_LOCAL_ANCHOR_2026-12-30.md §3–§7 |

## 2026-12-30 第 32 轮补充：docs/305/309/311（EMULATOR ONLY / STATIC ONLY / DOC SYNC ONLY / v7.30 / 真机 NOT TESTED）

| 证据 | 等级 | 适用范围 | 来源 |
|---|---|---|---|
| docs/305 G3 运行期时序证据（EMULATOR ONLY / HOST / v7.30 / 真机 X-H2S NOT TESTED；本轮未启动新 G3 完整重跑）：既有 B/C/D/E 产物 VERIFIED 解出 combo 桥/核心调用计数器 `0x1b000240` = 27/53/20/109（`0x1b000244` geometry zero 同值、`ctrl1=1`），每 guest 秒 CPU0 PC 分布与函数取样时间戳可用，四轮终止态无最终帧写回（画布 SHA 均恢复快照 `125b102f…14bcc`）；状态行为双触发（guest `--status-every` 默认 30 s `run.rs:216` 或宿主墙钟 10 s `run.rs:251,647-649,785-855`），21/47/34/65 条状态行不是指令级 trace 也不能作逐调用计数；因入口 `panel_snapshot(...,true)` 每次覆盖前帧，**不能仅凭既有产物证明此前从未完成过一次 Pass**（历史 Pass 完成与否 NOT VERIFIED）；最小只读方案 `XT5_WATCH_ALL=1 --watch-pcs` 六见证 PC（`0x9000164`/`0x1b000240`/`0x60017a8`/`0x6001a08`/`0x6000334`/`0x9000178`，`observe.rs:158-229`），判据 `count(0x6001a08)>0` ⇒ 曾完成完整 Pass、`==0` ⇒ 从未完成，不推荐 `--watch-writes`（全核 store hook + note bound）与 `--trace`；G3 仍 FAIL，§5 唯一下一步请总控决定是否批准一次受控最小只读观测跑；本批仅登记 305 既有结论，`0x1b000240` 语义更正留待下一批 docs/312 | VERIFIED（既有产物与源码）/ INFERENCE / UNTESTED（历史 Pass 完成与否） | EMULATOR ONLY / HOST / v7.30；G3 FAIL、真机 NOT TESTED，禁盲跑、禁宣称 PASS、禁外推真机或 SD 写路径 | docs/305_G3_RUNTIME_TIMING_EVIDENCE_2026-12-30.md §1–§6 |
| docs/309 反挤压锚点消费者与上游分派有界静态判定（STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；基线 `ffboot.bin` 98,672,640 B / SHA `8e70038d…d1a32`，Capstone 5.0.7，每窗 ≤`0x400 B`，未平移外部地址）：`0x3ad89d0`（`0x3ad8000+#0x9d0`，24 B 步长）模式索引表、`0x3296b7c..0x3296bcc` 直接索引与能力位掩码、`0x3297248` 通用 helper（APP 调用 7 次）静态链 VERIFIED/业务命名 UNTESTED；几何表 `0x37806b0` 六处消费者 `0x32976d4`/`0x3297a54`/`0x3297c88`/`0x3297dd0`/`0x3299868`/`0x3299970` 有界判定**未进入 HDMI/LCDC 监看缩放**（VERIFIED）；与 AF 阈值 `0x10ba1` 仅共享通用 helper `0x17bac60`→`0x17ba9c0`，属 helper 级间接交集、非实质路径相交；CONFLICT 0，明确维持「**无反挤压锚点**」并**终止该分支**，不输出补丁地址、真机 NOT TESTED | VERIFIED（字节/引用/负结果）/ CONFLICT 0 / UNTESTED（业务命名、跨模块指针语义、显示效果） | STATIC ONLY / v7.30 / 外部地址禁止平移 / 真机 NOT TESTED；不生成补丁 | docs/309_ANAMORPHIC_CONSUMERS_2026-12-30.md §1–§6 |
| docs/311 PR #1942 `Settled::new` 每指令深比较机制与本轮 G3 host CPU 饱和的本地只读对照（DOC/INTEL ONLY / EMULATOR ONLY / X-H2S 真机 NOT TESTED）：本机源码 `emu-src/crates/emulator/src/board/mod.rs:396-454` `Settled::new` 与 `:4667-4696 verify_settled`、`crates/emulator-ip-arm/src/gicv3.rs:903-904` `pub fn save(&self) -> Value { serde_json::to_value(&self.state).unwrap() }` 与 PR #1942 描述同构（VERIFIED 静态），但本机 exe `E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe` 183,819,550 B / SHA `6ef3c189…48771` 为 release（默认 `verify=0`，`docs/147:97` 与 `docs/116:145`），既有 G3 脚本未设 `FUJIMOD_VERIFY_SETTLED` 且日志 0 settled 报错；**结论：本轮 G3 host CPU 饱和与 PR #1942 每指令深比较/采样放大机制「不同构」**（INFERENCE 强，隔离 run E 3.37× 恢复、C→D guest 指令密度 0.9419×、CPU 68/39/58% 与 90% 曲线指向宿主争用）；PR 文本 ~10k 分配/指令、`now=2000000` 时 98.6% CPU 卡死及 cherry-pick `c4e943c35` UNTESTED（本机未复现），不值得为后续重跑调整 `FUJIMOD_VERIFY_SETTLED`；§6 唯一下一步维持不跑，若批准单次受控重跑按 docs/301 §6 只读对比 scratch cut 与推进条件，禁盲跑、禁宣称 G3 PASS、禁外推真机或 SD 写路径 | VERIFIED（静态源码/脚本/日志/二进制属性）/ INFERENCE（对照排除强）/ UNTESTED（PR 数值与动态 verify） | DOC/INTEL ONLY / EMULATOR ONLY / v7.30；外部项目不可平移、真机 NOT TESTED；G3 FAIL、G4 BLOCKED 不变 | docs/311_VERIFY_COST_LOCAL_CROSSCHECK_2026-12-30.md §1–§6 |

## 2026-12-30 第 32 轮更正：docs/312 Combo 调用计数器语义更正（STATIC / ARTIFACT AUDIT ONLY / EMULATOR ONLY / v7.30 / 真机 NOT TESTED）

| 证据 | 等级 | 适用范围 | 来源 |
|---|---|---|---|
| docs/312 对接 docs/305 §1–§2 的只读复核（VERIFIED，CONFLICT 0）：`bridge_v5_combo_core.bin` 468 B / SHA `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f` 反汇编证实 `+0x2c..+0x34` 每次进入 combo 桥**无条件** `[0x1b000240]+=1`，`+0x68..+0x78` 低 16 位为 0 时 `[0x1b000244]+=1`（geometry-zero 计数），`+0x170..+0x17c` 写 `magic=0xdeadbeef, rc=0` 到 `0x1b000100`；四轮 dump `0x1b000240==0x1b000244` = B 27 / C 53 / D 20 / E 109，12 个 u32 中仅前 2 个随调用次数变化、后 10 词与 v4 combo G3 全同（C/D/E SHA `582b21f5…126cd3` / `a4a833d2…eb612b4` / `34f650cb…f582`；B 与 v4 12/12 全同 `73142309…3da904`）；四轮 `dump-1b000100.bin` 均 `magic=0xdeadbeef, rc=0`、`dump-1b000120.bin`/`0x180.bin` 全零、画布 `dump-6100000.bin` 均 dimmed 快照 `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc`，排除「初值」解释；**作废（被 docs/312 推翻）** docs/304:34 与 CONTINUOUS_TASKS.md/PROJECT_STATE.md 旧「== 初值 ≠ v4 combo G3 期望」解读（精确更正清单 C1–C5 按旧原文片段定位）；字面 SHA 比对仍 6/6、5/6，G3 FAIL（G3.1 画布独立成立）、222 排他 / 1 有界未证达（`0x1803ba0`）、G4 BLOCKED、真机 NOT TESTED、历史 Pass 完成与否 NOT VERIFIED 均不变 | VERIFIED（静态反汇编 + 既有 dump 逐词对照）/ CONFLICT 0 / UNTESTED（历史 Pass 完成与否） | STATIC / ARTIFACT AUDIT ONLY / EMULATOR ONLY / v7.30；真机 NOT TESTED，禁盲跑、禁宣称 G3 PASS、禁外推真机或 SD 写路径 | docs/312_COMBO_COUNTER_CORRECTION_2026-12-30.md §1–§5 |
| docs/313 B/C/D/E 四轮 scratch cut 与终态画布只读对照（ARTIFACT AUDIT ONLY / EMULATOR ONLY / HOST / STATIC / v7.30 / 真机 X-H2S NOT TESTED）：四轮 `dump-6100000.bin` 画布 SHA 全同 dimmed 恢复快照 `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc`（≠ C pass1 golden `1758d7ab…dc694`、差 11,365/298,422 px），`hist_sum` 9,644,488 / 7,823,144 / 13,224,232 / 3,373,944 （57.7112% / 46.8126% / 79.1319% / 20.1892%）仅为末次 `sample_wave_grid` 被截止时的单次未完成 Pass 相位，与 guest 秒 3.0/4.637/2.601/8.0、墙钟 213.17/468.50/698.61/636.71 s、CPU0 指令 46.42/42.23/52.92/38.95M 均非单调脱钩，吞吐差异不决定终态；入口 `panel_snapshot(...,true)` 每次覆盖前帧（写头后 26/52/19/108 次入口），四轮末次均停在 `sample_wave_grid`，`os_commit/frame` 桥 0 命中无独立提交路径。**H1「从未完成一次 Pass」= CONFLICT（VERIFIED 反证）**：头 `WAV5/1062/281/0x400069` 唯一由 `wave_render_rgba` 的 `matched=false && rc==0` 分支写入，`0x400069 = Luma` 唯一 `rc==0` 路径在 `lib.rs:894`（位于 `:840` 完整 298,422 px Pass、`:847-892` 合成与 `:893 draw_label` 之后），故首入口至少完成过一次完整 Pass + 合成写回；**H2「完成但被下次入口恢复快照覆盖」= VERIFIED（机制与终态）/ UNTESTED（完成 Pass 次数、紧邻末次前是否刚完成一次）**；G3 FAIL（G3.1 FAIL、G3.5 `dump-1b000240` FAIL、其余 8 项 PASS）、222 排他 / 1 未证达（`0x1803ba0`）、G4 BLOCKED、真机 NOT TESTED 均不变；唯一下一步为按 docs/311 §6 / docs/301 §6 / docs/304 §6 / docs/305 §4 执行 docs/313 §5 六见证 PC 最小只读取证（`XT5_WATCH_ALL=1 --watch-pcs 0x60017a8,0x6000334,0x60009a4,0x6001a08,0x9000164,0x9000178`，若获授权），不引入 `FUJIMOD_VERIFY_SETTLED` 变更、不重跑本对照、不宣称 G3 PASS、不外推真机 | VERIFIED / CONFLICT（H1 反证）/ UNTESTED（H2 次数与覆盖时刻） | ARTIFACT AUDIT ONLY / EMULATOR ONLY / HOST / STATIC / v7.30；真机 NOT TESTED，G3 FAIL、G4 BLOCKED，禁盲跑、禁宣称 PASS、禁外推真机或 SD 写路径 | docs/313_SCRATCH_CUT_CANVAS_COMPARE_2026-12-30.md §1–§5 |
| docs/310 FFBOOT 动态写者 R2（STATIC ONLY / v7.30 / 真机 X-H2S NOT TESTED）：§2 T2.1 以 `0x304a538 ldr x1,[x3,#0x178]`→`0x304a53c blr x1` 反例证伪 docs/306 §2 D2「161 条后 ≤0x400 B 均 0 命中」（已标作废，CONFLICT）；§1 T1.1/T1.2、§5 ① 命令码槽 `0x2d7b1cc` **勘误：应为 `0x29dcbcc`，见 docs/314 §1**（`x22=0x29c3100+0x18000=0x29db100`，`[x22,#0x1acc]=0x29dcbcc`；`ADRP #0x2d7b000` 全镜像 0 条）；补有界事实：`0x2f2c260` 全镜像直接 `BL` 28 处逐处调用前 4 条内均有 `20008052 mov w0,#1`（25 紧邻、3 隔 1 条）、28 窗写者 0 命中，17 B ASCII `[0-9A-Fa-f]{10},[0-9A-Fa-f]{4},\0` 字面量 0（有界 0 命中 ≠ 运行期无写者）；§5 ① x20 传参表述由 docs/314 §1 R3-1.4 订正；仅更正旧有界否定结论，门禁 **222 排他 / 1 有界未证达（`0x1803ba0`）**、`0x1fdd3/0x1fdd4` 运行时写入 NOT VERIFIED、业务命名 INFERENCE、G4 BLOCKED、真机 NOT TESTED 不变 | VERIFIED（有界）/ CONFLICT（旧 D2 与旧命令码槽）/ UNTESTED（运行期写者） | STATIC ONLY / v7.30；真机 NOT TESTED，G4 BLOCKED，禁外推真机或 SD 写路径 | docs/310_FFBOOT_DYNAMIC_WRITERS_R2_2026-12-30.md §1–§5 |
| docs/314 FFBOOT 动态写者 R3（STATIC ONLY / v7.30 / 真机 X-H2S NOT TESTED）：§1 R3-1.1 订正命令码槽为 `0x29dcbcc`（docs/310 `0x2d7b1cc` 算术错误）、`ADRP #0x2d7b000` 0 条 vs `#0x29db000` 11 条；R3-1.2 全镜像 `0x2f2c260` 直接 `BL` 28 处调用者逐处前 4 条内均有 `mov w0,#1`、28 窗写者 0 命中；R3-1.3 三槽字面量 0 与全镜像 17 B ASCII 字面量 0（有界 0 命中 ≠ 运行期无写者）；R3-1.4 x20 均非 `[0x28f59e8]` 回写者；§2 161 条 `+0x178` 载入后 36 组 `BLR/BR` 共现、23 组同源、0 组指向 `desc=0x81000` 或 `0x1800f80`，反例 `0x304a538→0x304a53c blr x1` 证伪 docs/306 §2 D2「均 0 命中」（§4 精确标作废与更正文案）；新增 CONFLICT 2 仅更正旧有界否定结论、未新增排他项，门禁 **222 排他 / 1 有界未证达（`0x1803ba0`）**、`0x1fdd3/0x1fdd4` 运行时写入 NOT VERIFIED、业务命名 INFERENCE、G3 FAIL（G3.1 FAIL、G3.5 dump-1b000240 FAIL、其余 8 项 PASS）、G4 BLOCKED、真机 NOT TESTED 不变；唯一下一步见 docs/314 §6 | VERIFIED（有界）/ CONFLICT 2 / UNTESTED（运行期写者） | STATIC ONLY / v7.30；真机 NOT TESTED，G4 BLOCKED，禁盲跑、禁宣称 PASS、禁外推真机或 SD 写路径 | docs/314_FFBOOT_DYNAMIC_WRITERS_R3_2026-12-30.md §1–§6 |
## 2026-12-30 第 32 轮定稿同步：docs/315 FFBOOT 动态写者 R4 与 docs/316 事件 `0x17e6` 指针消费（STATIC ONLY / EMULATOR ONLY / v7.30 / 真机 NOT TESTED）

| 证据 | 等级 | 适用范围 | 来源 |
|---|---|---|---|
| docs/315 FFBOOT 动态写者 R4（STATIC ONLY / v7.30 / 真机 X-H2S NOT TESTED，≤`0x400 B`，CONFLICT 0，G4 BLOCKED 不变）：① `0x29dcbcc`/`[0x28f59e8]` 非 ADRP 写者扩展检索 557 窗（ADRP `#0x29c3000` 527 窗 + `#0x29dc000` 11 条 + `#0x28f5000` 256 条 + 28 调用者窗 + 缓冲构造窗，覆盖 ADRP/ADR/MOVZ/MOVK/ADD/SUB/lsl#12/字面量池/SP/STR 各类）命中 0、两槽 8 B/4 B 精确字面量 0、页 `0x28f0000..0x29e0000` MOVZ/MOVK 物化 0、全镜像 17 B ASCII `[0-9A-Fa-f]{10},[0-9A-Fa-f]{4}\0` 字面量 0，均 UNTESTED（有界 0 命中 ≠ 不存在）；② `0x55f68`/`0x4d054` 到 `R2=[0x296a7e0]`、`[0x98dd8]`、`[0x2749c50]` 的上游可达性 UNTESTED（`0x457b0` 实为自旋锁 316 调用者、`0x43240` 查表型写入仅 2 调用者 `0x493dc`/`0x55f94`、`0x4d054` 以 `w0<=5` 索引 `0x6007a8+w0*16+8` 后 `blr x1` 落盘为浮点常量对；三槽 ADRP 物化 0、表写者 0、直接 BL/B 0、字面量 0 均 VERIFIED）；③ `0x1800f80` 入参 `x0` VERIFIED 指向任务 `0x5e` 描述符上下文 `0x25516d0`（`0x18013c0(x0)` 存 `0x25516d0` 于 `0x1801428`；`0x1801414/18` 物化 `0x1800f80` 传 `0x17edb98` → `0x4ceb8(w0=0x5e)` → `0x4cd20(x0=入口,x1=描述符)`；`0x1800f98 mov x20,x0`、`0x1800ff0 ldr x1,[x20]`），非 `desc=0x81000` 或 `[desc+0x178]` 派发，既有负结果闭合为 VERIFIED（`0x18013c0` 上游入参与运行期回调实参 UNTESTED）；④ R3 `ADRP #0x29db000` 页号精确化为 `#0x29dc000`（11 条，结论不变）；门禁 **222 排他 / 1 有界未证达（`0x1803ba0`）**、`0x1fdd3/0x1fdd4` 运行时写入 NOT VERIFIED、持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、G4 BLOCKED、真机 NOT TESTED；唯一下一步见 docs/315 §5（追 `0x1800ee0c` 上游入参与 `0x25516d0` 内容；`0x4cd20`/`0x98af0` 与 `0x43240`/`0x6007a8` 写者核验；`0x2f290f0` 17 B 串生成逻辑） | VERIFIED（有界）/ CONFLICT 0 / UNTESTED（运行期写者与上游可达性） | STATIC ONLY / v7.30；真机 NOT TESTED，G4 BLOCKED，禁外推真机或 SD 写路径 | docs/315_FFBOOT_DYNAMIC_WRITERS_R4_2026-12-30.md §1–§6 |
| docs/316 事件 `0x17e6` 下游指针消费（STATIC ONLY / v7.30 / 真机 X-H2S NOT TESTED，承接 docs/259 §5–§6 与 docs/261）：下游搬运链 VERIFIED：`0x3447ab0 ldr x0,[x20,#0x3468]`(P)→`0x3447ab4 add #0x16,lsl#12`→`0x3447ab8 add #0x9a0`=`P+0x169a0`→`0x3447abc str x0,[sp,#0x58]`→`0x3447ae0 add x1,sp,#0x58`→`0x3447aec bl #0x34498b0`→`0x34498bc/0x34498c0 ldp/stp`→`0x34498d8 mov w0,#0x17e6`→`0x34498dc bl #0x344958c`→`0x34495d0 bl #0x17eecb8`；OS `0x17eecb8` 经 `0x17eecfc blr x1` 与 `0x17f20c8` 按字节/字复制 0x20 B payload，未解引用指针作写基址；接收侧 6 块/6 被调直接写 0（`0x344e734..0x344fc8c` 0x1558 B / 1366 条指令 / 146–147 store / x20 直接 load 29 / 经 T 派生写 0；6 个一参被调 `0x3449964`/`0x3449a90`/`0x3449bac`/`0x344aebc`/`0x344bbe0`/`0x344c064` 写 0）；消费者 `0x344e760 ldr x20,[x19]`、`0x344e764 ldr w0,[x20]`、`0x344e768/770/778/780 cmp w0,#2/#3/#5/#4`；`[sp,#0x58]` 窗 0x400 B 仅 2 写/0 直接 reload/0 作 store 基址；`0x4940588` 同读于 Fix1 `0x3448358/35c cmp w1,#2`、caller2 `0x3327828/82c cmp w0,#4`、消费者四值 2/3/5/4（P=P2 ⇒ `0x4940588` 为 INFERENCE）；假阳性排除 `0x344e9ac mov w0,#2`+`0x344e9b0 str w0,[x21]`（写 Q）、`0x344eee54/7c` 写 3/4 到 `0x4d307b4`；AF/追焦业务归属仍 INFERENCE/UNTESTED、拒绝强行命名状态机、AF 补丁冻结/禁刷写建议/真机 NOT TESTED 不变；唯一下一步转向作者侧写 2/4 常量回溯（≤2 级基址、≤`0x400 B`）或 `0x344e734` 四状态分支体 Q/R/P 别名写 2/4 有界符号追踪（docs/261 §6 方向 A/B），同一事件 0x17e6 下游方向已穷尽无新唯一下一步 | VERIFIED（下游搬运链）/ INFERENCE（P=P2 与 AF 归属）/ UNTESTED（作者侧写 2/4 常量与 Q/R/P 别名） | STATIC ONLY / v7.30；AF 归属未证、AF 补丁冻结、真机 NOT TESTED，禁外推真机或刷写路径 | docs/316_AF_EVENT17E6_POINTER_CONSUMPTION_2026-12-30.md §1–§6 |
| docs/317 富士胶片 / X-H2S 外部跟踪（2026-12-30 14:00–14:52 +08:00 窗口，CITED / 只读检索 / X-H2S v7.30 / 真机 NOT TESTED）：**实质新增 2 条第三方仓库 PR**——N1 openfugaku/openfugaku-tools PR #1879（draft，updated 06:12:03Z，作者自述）新增 `prores::check_dimensions`（宽/高 16–8192 且宽偶数）与 6 个拒绝尺寸回归测试，修正 `board/prores.rs:158–179` 在尺寸校验前渲染致 16382×8191 约 768 MiB 临时缓冲的问题，并补 X-M5 1.30 device-graph/checkpoint 兼容测试（XP5 防御性改动，非 AF/波形补丁、未跑 X-M5 固件）；N2 PR #1945（draft，created 06:35:08Z）向 `catalog/firmware/xe4/2.01/firmware.json` 补 `boot_rom` 32 KiB @ `0xfff00000`（SHA `2a8b6998…7b24a4`），未跑 X-E4 ROM 启动。另记 1 条 X-H2S 相关社区请求（N3 issue #1672「X-H2S 7.31 is out」新评论 `issuecomment-8212686419`，06:45:50Z，自称持 7.31 机身并请求分享 7.31 firmware record/SD boot 镜像，无代码/补丁/地址/测试结果，反证 7.31 记录与 SD-boot 镜像仍缺，**不计实质新增**）。官方原文本轮无实质新增（仍 Ver.7.31 / 2026-11-10，官网直连 403 但索引与 docs/307 直查一致）；fujimod.com、OpenGateXT5、Camera Firmware Hacks、Fuji Rumors 均无窗口内新增；`arrebolmedia/xh2s-cine-mod`（docs/307 基线 HEAD `991dd91ce08d`）与 `ocf-archive/fujifilm-x-h2s-firmware-tools`（docs/260 基线 pushed 12-02）因 atom 30 s 超时 + GitHub core 60/h 限流本轮状态未取得，按基线不变处理，不臆测新增。**全部外部机型地址、补丁、boot_rom、DAT 与卡文件一律禁止平移到 X-H2S 7.30；上游/模拟器结果不等于真机可用或安全可刷；G1/G2/G3 FAIL、G4 BLOCKED 不变**；唯一下一步：GitHub core 配额恢复后仅补查上述两仓 HEAD 是否越过基线，并留意 openfugaku-tools 是否出现 X-H2S 7.31 firmware record / SD-boot 镜像（只读元数据，不下载构建、不平移地址或补丁） | CITED（第三方仓库与社区自述）/ VERIFIED（窗口内元数据与官方索引）/ UNTESTED（真机及未取得的两限流仓库） | 只读检索 / X-H2S v7.30；真机 NOT TESTED，禁平移、禁刷写，G3 FAIL、G4 BLOCKED | docs/317_FUJIFILM_WATCH_2026-12-30_LATE.md §1–§5 |
| docs/318 APP 常量 2/4 写者 ≤2 级基址回溯与 `0x4940588` AF 归属判定（STATIC ONLY / v7.30 / 真机 X-H2S NOT TESTED，承接 docs/316 §6 方向 A 与 docs/259 §5–§6）：基线 `ffboot.bin` 98,672,640 B / SHA `8e70038d…d1a32`，APP 切片 `0x2cca000..0x3af2000` 14,843,904 B / SHA `86c8c9f0…41d764f`；14,496 个 ≤`0x400 B` 窗 / 3,710,976 条指令、19,005 条常量 2/4 定义、240,070 条 store 中 4,045 条候选；≤2 级基址回溯 `MATCH_ABS=0`/`MATCH_P_169A0=0`/`CONFLICT=0`（ABS_OTHER=2625、UNRESOLVED_NO_DEF=1199、UNRESOLVED_LOAD=61、UNRESOLVED_OTHER=154、UNRESOLVED_STACK=2、UNRESOLVED_DEPTH=4；有界 0 命中≠不存在）；检测器正对照校准 VERIFIED（`0x3327828` 链命中 `0x4940588`、`0x3447ab8` 后虚拟链命中 `0x169a0`）；`0x344e734..0x344fc8c` 四分支体 6 块/1,366 条指令、以 `x20=T=P+0x169a0` 为基址的 store 0 条，5 组常量 2/4→store 均非目标字（写 Q、`0x4d307b4` 与局部对象）；**AF/追焦归属仍 UNTESTED、拒绝命名，AF 补丁冻结/禁止刷写建议/真机 NOT TESTED 不变**；门禁 **222 排他 / 1 有界未证达（`0x1803ba0`）**、G3 FAIL、G4 BLOCKED 不变；唯一下一步见 docs/318 §6（常量 2/4 源扩展到同基本块算术/查表/寄存器合并并纳入索引 store 有界枚举 + OS/LAZY 相邻初始化流） | VERIFIED（有界 0 命中与正对照校准）/ CONFLICT 0 / UNTESTED（AF 归属与未覆盖写者） | STATIC ONLY / v7.30 / 真机 NOT TESTED，AF 归属未证、AF 补丁冻结、禁刷写建议 | docs/318_AF_CONST2_4_WRITER_BACKTRACE_2026-12-30.md §1–§7 |
| docs/319 任务 0x5e 上下文上游入参与 `0x1800f80` 解引用语义、任务表/间接表一层上游写者有界核验（STATIC ONLY / v7.30 / 真机 X-H2S NOT TESTED，承接 docs/315 §5 ②③，语义 CONFLICT 0）：**勘误 docs/315 §3.1/§5 所记 `0x1800ee0c` 为 1 位数字笔误**——全镜像 BL 目标 `0x18013c0` 的唯一调用者实为 `0x1800eec 35010094`（`0x1800eec+0x135<<2=0x18013c0`），`0x1800ee4` 不修改 `x0..x7`、仅 1 处调用者 `0x1802290`，为纯直通包装；`0x180228c mov x0,#0`→`0x1802290 bl #0x1800ee4`⇒`0x18013cc mov x19,x0`→`0x1801428 str x19,[x1,#0x6d0]` 将 0 写入全局槽 `0x25516d0`（上游 `x0` 指针参数的保存槽，**非**已证的菜单/波形/AF 业务对象，业务语义 NOT VERIFIED、运行期其他写者 UNTESTED）；`0x1800f80` 的 `x0` 经 `0x1800f98 mov x20,x0`、`0x1800ff0 ldr x1,[x20]`、`0x1800ff4 str x1,[x0,#0x10]` 解引用写 R2 `[0x296a7e0]`，即首个 8 B 读指针而非 `desc=0x81000`/`[desc+0x178]` 派发（回调 `x0` 最终绑定与运行期 R2 UNTESTED）；`0x4cd20`/`0x98af0`/`0x43240`/`0x6007a8`/`0x25516d0` 5 页 68 个 ≤`0x400 B` 窗一层写者核验仅 1 命中即已知 `0x1801428→0x25516d0`，四表/代码槽写者 0、精确字面量 0、直接 BL/B 0/2/0/0（有界 0 命中≠不存在）；`0x98af0+(0x5e-1)*8=0x98de0` 落盘 0、入口实参绑定未闭合；门禁 **222 排他 / 1 有界未证达（`0x1803ba0`）**、`0x1fdd3/4` 运行时写入 NOT VERIFIED、持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、G4 BLOCKED、真机 NOT TESTED 不变；唯一下一步见 docs/319 §4（追踪任务记录 `[+0x198]`/`[+0x178]` 到线程启动/`BLR` 的实参传递以闭合 `0x1800f80` 的 `x0` 最终绑定） | VERIFIED（有界静态与地址勘误）/ CONFLICT 0 / UNTESTED（运行期绑定与表项填充）/ NOT VERIFIED（业务语义） | STATIC ONLY / v7.30；真机 NOT TESTED，不输出补丁地址或真机动作 | docs/319_TASK5E_CONTEXT_UPSTREAM_2026-12-30.md §1–§5 |
| docs/323 宿主资源门禁结构性不可能判定（VERIFICATION / HOST MEASUREMENT ONLY / 真机 X-H2S NOT TESTED）：2026-12-30 15:26:19 / 15:26:49 / 15:27:19 三次只读宿主采样（间隔 30 s）：CPU `LoadPercentage` 91%/70%/71%（PerfCounter 总利用率 69.5%/38.42% 口径不同，均不改变结论）、`Win32_OperatingSystem.TotalVisibleMemorySize` 总可见物理内存 **7.85 GiB**、空闲物理内存 1.451/0.748/1.818 GiB、模拟器进程 0（排除命令自身文本误报）；本地查看器 `server.py --port 49773` 持续监听（PID `15044`，`127.0.0.1:49773`；属本地查看服务，非模拟器进程，不计入门禁）。用户门禁 `CPU 连续 3 次 ≤40% ∧ 无模拟器进程 ∧ 空闲内存 ≥10 GiB`：CPU FAIL、无模拟器进程 PASS、空闲内存 ≥10 GiB **FAIL（结构性不可能）**——物理总量 7.85 GiB < 10 GiB，理论上限比阈值至少低 2.15 GiB，即使 CPU 完全空闲、零进程占用也无法满足，非暂时负载波动。未自行放宽或改写阈值；G3 FAIL、G4 BLOCKED、真机 NOT TESTED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。后续不再以「等待内存回升」轮询本机动态门禁，改以静态有界取证为主；若确需动态验证，须先向用户报告此结构性限制，由用户决定更换更高内存宿主或显式修订判据后再评估。 |
| docs/322 Fujifilm 外部进展增量跟踪（2026-12-30 R34，窗口 14:52–15:35 +08:00，RESEARCH / DOC ONLY / CITED / 只读检索 / X-H2S v7.30 / 真机 NOT TESTED，补齐 docs/317 未取得项）：窗口 2026-12-30 14:52–15:35 +08:00（06:52–07:35Z），RESEARCH / DOC ONLY / 纯离线只读检索：**实质新增 1 条**——`openfugaku/openfugaku-tools#1526` 新评论 `issuecomment-8213020971`（`2026-12-30T07:01:31Z`，维护者 `teiermobi`）：X-E5 1.12 第二台未写入机身首次安装并 survives automatic power off、`FUREZ.BIN` 载荷名称字段列入安装程序待办、下一版本 `1.1.10` 处于最后一轮测试、**卸载/移除仍只在模拟器跑过**、要求保留 SD boot v1 卡作为回退路径；证据等级 `未测`（社区一手自述、本项目未复现），**不可平移、真机未测**。官方一手直连 15:30 HTTP 200 确认 Fujifilm X-H2S 固件页 `Version: 7.31 Last Updated: 11.10.2026`、`FWUP0027.DAT`（补齐 docs/317:38 与 docs/265:63 的 403 缺口），官方无实质新增；Fuji Rumors RSS 无 X-H2S 条目；`arrebolmedia/xh2s-cine-mod` HEAD `991dd91ce08d`、`ocf-archive/fujifilm-x-h2s-firmware-tools` HEAD `810db318cac4`、OpenGateXT5 `9bbf0c789ef1`、openfugaku-tools main `744c01989259` 与 release `build-744c0198925932332749d2ec50581b05a22de1e5`、fujimod.com / camerafirmwarehacks.com 均基线不变（补齐 docs/317 两限流仓库核对）。门禁 G1/G2/G3 FAIL、G4 BLOCKED 不变，外部地址/补丁/boot_rom/DAT/卡文件禁平移；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。 唯一下一步：继续只读元数据跟踪 #1526 中 `1.1.10` 是否正式发布及移除/回滚路径是否由模拟器推进到真机验证。 |
| docs/321 常量 2/4 扩展源、索引 store 有界枚举与 OS/LAZY `ctx+0x3468` 邻接初始化流（STATIC ONLY / v7.30 / 真机 NOT TESTED，承接 docs/318 §6）：APP+OS+LAZY 共 40,706 个 ≤`0x400 B` 窗 / 8,510,373 条指令、597,342 条 store（含 12,774 条索引 store）、43,524 条常量 2/4 定义、8,093 条候选；同块算术/位运算/移位/查表/寄存器合并与索引 store 扩展后 `MATCH_ABS=0`/`MATCH_P_169A0=0`/索引变体=0/`CONFLICT=0`（有界 0 命中≠不存在）；正对照 `0x3327754 adrp x19,#0x4929000`→`0x3327758 add #0x7c0`→`0x3327824 add x0,x19,#0x14,lsl#12` 解析 `0x4940588` 与 docs/318 一致；最接近写 `0x3304668 str w1,[x0,#0x510]`⇒`0x4928510`（差 `0x18078`，窗 SHA `b48b4423c0b0efe87f32081ecf4f0d7210889fa940ca4fe8736047f20bcb137a`）；OS `0x161a6dc str w19,[x1,#0x3468]` 与 `0x161a6f8 ldr w0,[x0,#0x3468]` ±`0x400 B` 常量候选 0、LAZY `#0x3468` 0 处，OS/LAZY 无 `0x4940000`/`0x4b13000` 页锚点；直接写者未闭合、AF/追焦归属 UNTESTED、拒绝命名 AF 状态机、门禁（AF 补丁冻结/禁止刷写建议/真机 NOT TESTED）不变。 唯一下一步：按 docs/321 §6 从 OS 两处与 APP 36 处 `#0x3468` 位移出发，对向 `P` 写入的指针做有界 2 级别名闭合，并枚举 `0x4940000..0x4941000` 页全部宽度 1/2/4/8 静态写（含 `[Xn,Xm,{shift}]`）。 |
| docs/320 任务 `0x5e` 记录 `[+0x198]→[+0x178]` 线程启动包装层实参与 `x0` 最终绑定有界追踪（STATIC ONLY / X-H2S v7.30 / VERIFIED / UNTESTED / 真机 NOT TESTED）：包装层 VERIFIED 闭合——`0x560c0 ldr x1,[x19,#0x178]`、`0x560c4 ldr x0,[x19,#0x198]`、`0x560c8 blr x1`（窗 SHA `62cfa0d144a217...377`）；入口 `0x4ce78..0x4ce88` 传 `x20=0x74490+(id-1)*0x230`；`0x442a0` 存 `0x5609c` 与 `0x81000`，`0x45320` 经每 CPU `0x456b8` 当前对象 `blr x1`；**运行期对象恒等 `0x81000` 的 1 跳 UNTESTED**，故 `0x1800f80` 运行期 `x0` 最终绑定 NOT VERIFIED；CONFLICT 0，222 排他 / 1 有界未证达（`0x1803ba0`）与 G4 BLOCKED、真机 NOT TESTED 不变。 唯一下一步：追 `0x456b8` 每 CPU 当前对象槽一层静态写者与 `0x45320` 的函数指针来源。 |
| docs/324 `0x1803ba0` 入口有界定点追查与命令码绑定（STATIC ONLY / X-H2S v7.30 / VERIFIED_STATIC / 真机 NOT TESTED）：第二道相等门 `0x2f24be0`（窗 SHA `714af7ccfabd8d6b2e0e5c1f8e6cb5d8f70ff74667ada3e5f9c1a5a7bebba7c4`）解析 `[0x28f59e8]` 字符串并强制相等门 `[0x29e3584]`(B)/`[0x29e3588]`(C)，确认 `0x1803ba0` 参数 `w0=[0x29e3584]+k (0<=k<C)`；`0x1803b64` 仅 2 处 BL（`0x2d56c30` 排他解、`0x2f24d18`），`0x2f24d18` 唯一直接调用者 `0x2f24be0`、后者唯一直接调用者 `0x2f2cdfc`（窗 SHA `53e2e8dcee91c244d0005f905c75f1935fcaaca9253d19504130ec331f6bb94c`）；跳表索引 432 ⇒ 命令码 `0xd1b1` 经 `[0x29dcbcc]` 分派至 `0x2f24be0`；条件见证：若运行时 `[0x28f59e8]` 为 `000001fdd3,0001,...` 且 `[0x29dcbcc]=0xd1b1` 触发，则 `0x1803ba0` 写 `[0x23dbc30]=0x1fdd3`（非运行时证明）；222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED / 真机 NOT TESTED 不变。 唯一下一步：在 APP 内对 `[0x29dcbcc]` 与 `[0x28f59e8]` 写者做 ≤`0x400 B` 有界定点追查（docs/326 已在产）。 |
| docs/325 `#0x3468` 指针 ≤2 级别名闭合与 `0x4940000..0x4941000` 页全宽度静态写枚举（STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED，承接 docs/321 §6）：APP+OS+LAZY+HEAD 4 区 61,318 个 ≤`0x400 B` 窗 / 12,371,182 条指令、608,819 条 store（含 13,241 条索引 store），两处全零区间共 35.8 MB 未解码；38 处 `#0x3468` = 3 store + 35 load，P 槽静态写者 `0x3447cf0 stp x2,x3,[x24,#0x68]` 源自 `0x3447cec ldp x2,x3,[x19,#0x10]` ⇒ `P=u64[ctx+0x10]=u64[0x4b13630]`，未发现 ≤2 级别名链把 `0x4929be8`/`0x4940588` 静态初始化写入 `ctx+0x3468`，`P=P2` 不能静态证达、仍 INFERENCE；页写 0 命中（有界 0 ≠ 不存在）；AF 不命名、门禁（AF 补丁冻结/禁止刷写建议/真机 NOT TESTED）不变。 唯一下一步：从 `0x3447ce4/0x3447cec` 的 `ldp` 出发对 `ctx=0x4b13620` 前 `0x40 B` 三指针槽尤其 `[ctx+0x10]` 做 ≤2 级别名闭合与 `0x3327a9c` 三调用点参数来源核验。 |
| docs/326 命令码槽与输入结构指针写者定点有界追查（STATIC ONLY / X-H2S v7.30 / VERIFIED_STATIC / CONFLICT +1 / 真机 NOT TESTED，承接 docs/324 §5 与 docs/314 §1）：`[0x29dcbcc]` 经非 ADRP 多步链（`0x29c3000`→`+#0x100`→`+#0x18,lsl#12`→`+#0x1acc`）定位 6 处 STRH 写者 `0x2f0baa8/0x2f0baf8/0x2f0bad0/0x2f0bb14/0x2f2b388/0x2f2b364`，推翻 docs/314 R3-1.1/1.3 与 docs/324 §3 旧「命令码槽写者有界 0 命中」范围性表述（CONFLICT +1，旧文档按片段标作废），但 `0xd1b1` 字面量 0 命中、`0x29dcc70` 半字表全 0；`[0x28f59e8]` 123 窗 STR/STP 0、17 B ASCII 字面量 0、UNTESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED 不变。 唯一下一步：定点回溯 6 处 STRH 上游 `[0x28f59d4/8/e0/f8]` 与 `0x29dcc70` 半字表写者，检验能否静态物化 `0xd1b1`。 |
| docs/327 每 CPU 当前对象槽静态写者、`0x45320` 间接调用与 `0x81000` 恒等判定（STATIC ONLY / X-H2S v7.30 / VERIFIED / NOT VERIFIED / UNTESTED / 真机 NOT TESTED，承接 docs/320 §3）：`0x456b8` 实为字面量池 `0x5f458`，真正每 CPU 当前对象槽 `[0x5f458+cpu*8]` 唯一写者 `0x451d8/0x451dc str x0,[x1,x20,lsl #3]`，上游 `[0x5f498+idx*8]` 写者 `0x461fc/0x4660c`；`0x45320` 唯一间接出处经 `0x45e00` 写线程栈帧并由 `eret`/`elr_el1` 恢复执行（非 BLR）；`0x81000` 恒等 NOT VERIFIED / UNTESTED，`0x1800f80` 运行期 `x0` 绑定未闭合；222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED 不变。 唯一下一步：对 `0x4660c/0x461fc` 上游对象数组与 `0x4ce88` 建对象入数组链做一层 ≤`0x400 B` 定点核验。 |
