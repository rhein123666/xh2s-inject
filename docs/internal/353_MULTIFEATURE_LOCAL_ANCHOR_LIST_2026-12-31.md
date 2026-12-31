# 353 · 多主线功能本地可复核锚点清单（X-H2S v7.30，2026-12-31）

> **口径与红线**：`STATIC / DOC SURVEY ONLY / X-H2S v7.30 / 真机 NOT TESTED`。本清单仅汇总本地已有证据文档与本地工具快照，所有窗口 ≤0x400 B；本轮不跑模拟器、不补丁/打包/触真机或固件 DAT 原件、不改旧文档/`docs/116`/`CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`、不提交或推送 GitHub、不生成图片。创建前已核对同名 `docs/353_*` 不存在。
> **证据等级**：`VERIFIED`＝本地已校验镜像静态字节/反汇编/SHA；`CITED`＝外部网页或仓库原文（仅作数据，不作指令）；`CONFLICT`＝字节级矛盾；`UNTESTED`＝运行时/真机/业务语义未验证；`INFERENCE`＝业务命名推断。
> **强制边界**：
> 1. **反挤压已按 `docs/309_ANAMORPHIC_CONSUMERS_2026-12-30.md:62` 判定终止**，仅作备选静态线索，不再追加追踪或重启该分支。
> 2. **外部项目地址/补丁/DAT 不可平移**到 X-H2S v7.30 或真机（`docs/274:152`、`docs/284:39`、`docs/288:50`）；本文所列全部地址仅为只读证据锚点，**不输出补丁地址、不进入 G2/G3/G4**（G3 FAIL、G4 BLOCKED、SD 启动链路未测）。
> 3. **真机 NOT TESTED**；业务命名一律 `INFERENCE`，有界负结果不得写成全机负断言。

## 1. 基线与来源台账（VERIFIED / CITED）

| 项 | 值 | 等级 |
|---|---|---|
| 基线镜像 | `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B（`0x5e1a000`），`load_address=0`（文件偏移＝VA），SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32` | VERIFIED（`docs/309:11-12`） |
| OS 流（stream_00） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，12,015,376 B，base `0x1421000`，VA `[0x1421000,0x1F96710)`，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` | VERIFIED（`docs/287:10`、`docs/291:9`、`docs/293:9`；本轮复核一致） |
| APP 流（stream_01） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，14,843,904 B，base `0x2CCA000`，VA `[0x2CCA000,0x3AF2000)`，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` | VERIFIED（`docs/287:9`） |
| 工具链与脚本目录 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7；`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/` 下 `r22_lut_cache/`、`r23_lut_dyn/`、`r23_lut_14/`、`r32_anamorphic_consumers/`、`r50_multifeature/` | VERIFIED |
| 外部功能主来源 | `arrebolmedia/xh2s-cine-mod` HEAD `991dd91ce08d5f95e9ea1bf78f513ea847676ee2`（经 jsDelivr 只读），`docs/274` | CITED，禁止平移 |
| 上游模拟器来源 | `openfugaku/openfugaku-tools` main，`docs/284`、`docs/288` | CITED，禁止平移 |

## 2. 主线 A：反挤压（Anamorphic De-squeeze）——**已终止，仅备选静态线索**

锚点来源：`docs/309_ANAMORPHIC_CONSUMERS_2026-12-30.md`（承接 `docs/308 §7`）。**已证精确锚点 15 个（2 表基 + 5 分派/索引 + 6 消费者 + 2 helper），另有 3 项 VERIFIED 有界负结果；CONFLICT 0 处。**

| 组 | VERIFIED 锚点（只读证据地址） | 关键条件/结构 | 等级 |
|---|---|---|---|
| 表基 2 | `0x3ad89d0`（`0x3ad8000+#0x9d0`，步长 `0x18`）；`0x37806b0`（步长 `0x28` / 40 B，含 `(0x1860,0x1040)=6240×4160`） | `0x3ad89d0` 首条 16 B `0000001700000001 0000000c00000005 0000000400000000`，消费侧恒定 `ADRP #0x3ad8000 + ADD #0x9d0 + mov x2,#0x18 + madd idx,x2,x1`，取 `[x0,#4]` 作 `0x37806b0` 记录索引、`[x0,#8]` 作模式分类；模式索引夹逼 `[3,0x21]` | 静态链 VERIFIED；业务命名 UNTESTED |
| 分派/索引 5 | `0x3294cd0`（上游分派）、`0x3296b7c`（主窗直接索引）、`0x3297248`（通用索引 helper，APP 段 7 次）、`0x32979c8`、`0x3298bcc`（特殊模式/变体） | `0x3294cdc ldr w19,[x0]` + `0x3294ce0 mov w0,#0xfe5e; bl #0x17bad78` 读 0x24 个 u16 阈值，`0x3294d1c cmp w1,w19` 倒序匹配；`0x3296ba0 cbz w0,#0x3296bd0` + `0x3296bbc..0x3296bc4` 能力位掩码 `mov x1,#0x31; movk x1,#4,lsl #32; tst x0,x1` → `csel w0,#0x24,wzr,ne` 门控 | VERIFIED |
| `0x37806b0` 消费者 6 | `0x32976ac`、`0x3297a0c`、`0x3297c40`、`0x3297d80`、`0x3299808`、`0x3299910` | 均为 `ADRP #0x3780000 + ADD #0x6b0` + `madd ...,#0x28` + `ldrh`：偏移 `#0x24/#0x26`、`#0xa/#8/#4`、`#0x12/#0x10`、`#0x1c`（`#0x64` 百分比裁剪/udiv 对齐）、`#0x1e/#0x20/#0x22`、`#0x1c/#0x20`；下游 `0x328359c`/`0x3283768` 做裁剪/宽高比计算 | VERIFIED（字节） |
| helper 交集 2 | `0x17bac60`（薄包装 `bl #0x17ba9c0`）、`0x17ba9c0`（全机通用设置字节读取器，`adrp x1,#0x23db000; ldr x19,[x1,#0xc30]; ldrb w0,[x19,w0,uxtw]`） | `0x3296800`/`0x32967c4` 几何族键 `0xfa32..0xfa37/0xfa39` vs `docs/273` `0x344840c` AF 阈值键 `0x10ba1`；仅 helper 级间接交集，非实质路径相交 | VERIFIED（不相交） |
| 有界负结果 3 | family 区 `[0x3296400,0x3299c00)` 仅 5 个 ADRP 页（`0x1f93000`、`0x3780000`、`0x3ad8000`/`0x3ad9000`、`0x4a5b000`）；APP 关键词 `HDMI` 2055 / `LIVEVIEW` 19 / `MONITOR` 52 / `ASPECT` 24 / `CROP` 70 全落 `0x34c4358..0x350af15`，`LCDC`/`SCALER`/`ANAMORPHIC`/`DESQUEEZE` 0 命中；family 1268 条 BL 边/168 目标无显示输出调用 | 窗口 ≤0x400 B；`r32c_profile.out.txt`/`r32c_strings.out.txt`/`r32c_callers.out.txt` | VERIFIED 有界负结果 |

**结论**：几何表进入录制/模式几何、裁剪与分辨率参数计算链，在可观察有界静态证据内**未进入 HDMI/LCDC 监看缩放路径**；按 `docs/308 §7` / `docs/309:62` 明确维持「无反挤压锚点」并**终止该分支**。官方菜单亦无内建项，外部仅「HDMI 外接监视器去挤压 + 后期一次校正」工作流（`docs/274:60/:141`）。业务命名、跨模块全局指针传递与运行时效果仍 `UNTESTED`；不外推、不臆造机内反挤压开关、`CONFLICT 0`。

## 3. 主线 B：照片 LUT（RAM 缓存与动态 ID 上界）

锚点来源：`docs/287_LUT_RAM_CACHE_WRITERS_STATIC_2026-12-30.md`、`docs/291_LUT_DYNAMIC_ID_UPPER_BOUND_2026-12-30.md`、`docs/293_LUT_14_ENTRIES_BOUND_2026-12-30.md`。**核心 VERIFIED 精确地址/表基 19 个 + 756 调用窗/223 入口逐窗统计；CONFLICT 0 处。**

| 组 | VERIFIED 锚点 | 关键条件/数值 | 等级 |
|---|---|---|---|
| 缓存写入/读写/直通 8 | `0x17baba4`（SET `strb w20,[x19,w0,uxtw]`）、`0x17ba934`（`w0<0x720000` 直通 `mov w0,w19`）、`0x17ba9c0`（GET）、`0x17babd0`（清零/恢复循环，`cmp w0,#0xfffe; b.hi`）、`0x23dbc30`（`*(0x23dbc30)=0x27008000`）、`0x27008000`（8 MiB RAM 缓存基）、`0x171fb6c`（直读 `ldrb w0,[x1,x0]`，`mov x0,#0x8000; movk x0,#0x2700,lsl #16`）、`0x1c89320`（443 项、步长 `0x3c` 表，`+0x38` 仅 `0x720000`/`0x722000`） | `0x17baba4` 直接 BL 共 **756** 个（OS 311 + APP 445，无尾跳 B），结构上均写 `0x27008000+w0`；OS `ADRP #0x23db000` 72 处集中于 `[0x17b9a3c,0x17c04a4)`；目标 id `0x1fdd3/0x1fdd4 = 130259/130260 < 0x720000`，若传入 SET 将直通写 `0x27008000+id` | VERIFIED（有界） |
| 设置 ID 上界 2 | `0x14535c4`（通用 SET）、`0x14535ec`（通用 GET） | 限定 ID `1..0xd68`；`0x1fdd3/4` 越出上界 ⇒ 结构性排他 | VERIFIED |
| 动态簇 A–D 与源函数 8 | `0x17a8714`（A 组 62 入口 `[0x741000,0x743fff]`）、`0x17a8ca8`（B 组 72 入口 `[0x741f00,0x74f000]`）、`0x17a8370`（C 组 72 入口 `[0x723a00,0x74f000]`，一跳唯一调用方 `0x18577ec..0x1857858`）、`0x185b774`（D 组 3 入口 `[0x761c00,0x76249a]`）、`0x1803b64`（E 组 1 入口函数）、`0x1853438`（F 组 `0x1853568`，收敛 `[0x75e000,0x75e348]`）、`0x1853a98`（函数 A，`cmp w0,#0xc` 限索引 `[0,12]`，一跳调用 `w0={0,3,4,5,6,7}`）、`0x1853da8`（函数 B，一跳调用 `w0={8,9,0xa,0xb,0xc}`） | 223 入口（OS 311 个 SET 中 `w0` 末写者 `add` 204 + `sub` 19），每入口精确 0x400 B 窗 `[BL-0x300,BL+0x100]`；223 窗内字面量 `0x001fdd3/4` 命中 **0**；`docs/291` 首轮 209 排他/14 有界未证达，`docs/293` 收敛 13/14 | VERIFIED（209 + 13 = 222 排他） |
| 源表 1 | `0x1e18278 + (x<<6)`，`0x40 B`/项，索引 `[0,12]`（13 项） | 1024 B 切片 `0x1e18278..0x1e18678` SHA256 `01cd297285d4afcdc847aec3728449f2fec130b4d017f3c5c19e2b47ebe3466e`；`+8/+0xc/+0x10/+0x14` 共 52 个 32-bit 表值全部 ∈ `[0x0074f05d,0x0075da60]`；`0x1e185b8` 起（项 13+）变为 16-bit 打包数据、非该 id 表且索引不可达 | VERIFIED |
| 唯一开放入口 | `0x1803ba0`（位于 `0x1803b64..0x1803bc4`） | 见 §5 一层复核；`base+count<=0x7e0000`、`count!=0`，`w0=base+i` 是否含 `0x1fdd3/4` 取决于运行时 `x0` 的 `[x20]`/`[x20+4]` | **UNTESTED**（有界未证达 ≠ 不可达） |

**结论**：`0x1fdd3/4` **GET 读 VERIFIED**，**SET 写入 NOT VERIFIED**（222/223 静态排他，仅 `0x1803ba0` 有界未证达）；`0x27008000` 缓存→NVRAM/SD/设置文件同步链在 19 窗 + 30 一跳窗内有界未检出，低 VA 系统调用/其他流 `UNTESTED`，**不得写成「无持久化」**；菜单归属与「照片 LUT 两槽选择」继续 `INFERENCE`，G4 维持 `BLOCKED`。

## 4. 主线 C：LUT 监看改善 / 外部借鉴 / 上游 GUI 边界

### 4.1 LUT 监看改善（`docs/274 §1.2`）

- **本地 VERIFIED 锚点 2 个（仅 G4 探针寄存器读法，非改动）**：`0xff990060`（bank0）、`0xff9a0068`（bank1），`format=(ctrl>>16)&3`（format 2/3 禁 RGBA 直写；`docs/274:69` 引 `docs/266` §G4）。
- **外部 CITED 候选（禁止平移、不得作为补丁地址）**：`0xff990000` bank0、`0xff9a0000` bank1（后置 LCD 900×600）、`0xffd22000` HDMI 发射器；OSD0 `+0x58` / OSD1 `+0x1e4`、enables `+0x08` bit20/bit16、stride 3600 B、buffer ~2.06 MiB；FLUSH `0x1757d20`/`0x1757e00`、COMMIT `0x1757f00`（category2 每帧回调，无 `bl` xref）、shadow `0x29b9320 + bank*0x10f0`、MMIO store `0x5de10`；movie 3D LUT work-area `0x7fd00000`、getter `0x3180244`；离线 13 带 IRE LUT 范式 `tools/falsecolor-preview/ire_lut.py`。
- **结论**：银行/OSD 布局与 HDMI 分流在 7.30 均未做字节级复核；「监看 LUT」须与「录制色彩科学」解耦；任何显示层改动需先过 bank1 format probe，门禁 `G1 → G2 → SD 启动 → G3 → G4`，真机 NOT TESTED。

### 4.2 更多功能备选（`docs/274 §1.0/§1.3–1.8`，均 CITED 方法论 / 禁止平移）

| 备选 | 外部方法论要点（CITED） | 本地 VERIFIED 状态 |
|---|---|---|
| ④ Color Chrome 视频 | `selective_colour` 42×4B `0xffd08100..0xffd081a4`，movie 逐帧写中性 0；外部订正 `0x31793f8`/`0x3185fec`/`0x318a468`，以 7.31 为主 | 无 7.30 字节级锚点；仅软件 gate 结论记录 |
| ⑤ False Color / OSD-SW | HW zebra 仅 1 带/4 区；全 IRE 须 OSD-SW ABGR8888 PREMULTIPLICATED；13 带 IRE 离线原型 | 仅 bank0/bank1 format 读法；OSD producer 唯一 VA 未定 |
| ⑥ Shutter Angle | GET/SET 双 jump table + fps→SS 算术 hook + readout；外部明示 7.30 无原生角度函数 | 仅 dispatch 机制级交叉核对；external emulator 演示不构成 G3 |
| ⑦ S-curve / ⑧ 虚拟稳定器 | 纯 host 控制律 `v_cmd = v_max·min(r/d_brake,1)^p`；反用 DIS/EIS crop 偏移概念（外部「sin RE aún」） | 固件注入锚点未证；host 原型不触门禁 |
| ③ 照片 FilmSim/3D LUT 候选 | 外部订正 X-T5 旧锚点 `0x1d1dd88` 不适用；X-H2S 外部自报库 `0x1f3eaa8`（file_off `0xB1DAA8`）/stride `0xb640`/count=4、chokepoint `0x169b750`；`filmsim-harness` 纯色模型 | **全部 CITED/待本地字节级复核**，禁止默认与 7.31 一致；本地已证仅 `docs/266` M4 §94「C1–C7 仅保存 develop 参数、无独立 LUT；rec7/rec20 惰性占位」 |

### 4.3 外部项目与上游 GUI 边界（`docs/284`、`docs/288`）

- **本地工具快照 VERIFIED 锚点 3 组**：`E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe`（183,819,550 B，SHA256 `6ef3c18924dc6af6fd374df16c108358a4938e7d965136d6a3e1398128a48771`）；`E:/AIWorkspace/2026-12-15-14-25-59/emu-src` 及 `catalog/bodies/xh2s/controls.json`（38,286 B，SHA256 `94ff24d602c7226f70c0bb9e8b830e2610e5eeac8664db0d4140ab16b827f21f`）；`E:/AIWorkspace/cache/tmp/wave_gui_v5/fuji_shell.html`（`:6`「WEB SHELL MOCKUP · v5 证据查看器外壳」、`:223`「非官方 fujimod GUI · 非真实相机菜单/UI」）。
- **上游 CITED 边界**：`openfugaku/openfugaku-tools` main 已公开 `apps/emulator-gui/`（Tauri 2、`@fujimod/emulator-gui`）+ `packages/emulator-ui/` + `apps/web/`；其为官方会话客户端与物理按键面板，**不是富士菜单渲染器**；`packages/emulator-ui/src/panels` 无 `xh2s.json`（HTTP 404），X-H2S 走 `defaultLayout(inputs, controls)`；上游未取得具体 commit SHA/tag、远端逐字节哈希与预编译 GUI 二进制；`fujimod.com/bodies/x-h2s/` 进度 Emulator 4/15、`FujiMod 2/82`；本机构建上游 Tauri 前端工具链与资源均 `UNTESTED` 且当前负载不具备条件。
- **统一口径**：`docs/84`「不可复用/前端源码不在仓库」仅对 2026-12-15/16 本地快照成立；本机波形交互继续按 `docs/84` 路线 A；**禁止平移上游地址、补丁、固件 DAT 或 `Room` 端点**，本机 `/fuji` 假菜单与 `--actions` 导出 JSON 不得冒充官方 UI 或实时 WebRTC 协议。

## 5. 可选一层只读复核（唯一明确仍开放的精确锚点）

- **开放锚点**：`docs/293 §6` 唯一下一步指定的 `0x1803ba0`（E 组唯一 `UNTESTED` BL，位于 OS `0x1803b64..0x1803bc4`）。未新建地址族，仅对已记录地址做一层 ≤0x400 B 只读复核。
- **脚本/输出**：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r50_multifeature/r50_open_anchor_check.py` / `.out.txt`。
- **复核结果（VERIFIED，与 docs/293 完全一致）**：
  - OS 镜像 SHA256 复算一致 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`；
  - 96 B 函数切片 `0x1803b64..0x1803bc4` SHA256 `30ceb1cbb96b05a7006afcbe5a9535cba63a42012dd954d08769e372fbc15e14` **MATCH**；68 B 守卫窗 `0x1803b70..0x1803bb4` SHA256 `43115f6814bed8db2e9f48555d23b71eb62c681fcacbd623513b26d9584520c4` **MATCH**；
  - 单层 0x400 B 窗 `0x1803a64..0x1803e64` SHA256 `12fc9e981eeb7a2454216e9fb34dd3a93944378eea437b63fb6d10f4d69a05ab`；窗内 `0x1803b70 mov x20,x0`、`0x1803b74 ldr w1,[x0,#4]`、`0x1803b78 ldr w0,[x0]`、`0x1803b7c add w0,w1,w0`、`0x1803b80 cmp w0,#0x7e0,lsl #12`、`0x1803b84 b.hi #0x1803bc4`、`0x1803b90 ldr x1,[x20,#8]`、`0x1803b98 ldrb w1,[x1,w19,uxtw]`、`0x1803b9c add w0,w19,w0`、`0x1803ba0 bl #0x17baba4`、`0x1803bac cmp w0,w19`、`0x1803bb0 b.hi #0x1803b90` 逐字节一致。
- **结论**：`x0` 在该窗内仍为入口参数，窗内无构造 `x0` 的 `ADRP`/字面量定义；`base`（`[x20]`）与 `count`（`[x20+4]`）未定，且 `docs/293 §3` 的 `bl/b #0x1803b64` 分块线性检索为 0 处、`0x1803b64` 64-bit 指针 0 处。`0x1803ba0` 维持 **UNTESTED（有界未证达）**，未新增锚点、未推进至 G2/G3/G4。

## 6. 汇总与唯一下一步

| 主线 | 本地 VERIFIED 精确锚点数 | 结论与等级 |
|---|---:|---|
| A 反挤压 | 15（2 表基 + 5 分派 + 6 消费者 + 2 helper）+ 3 项有界负结果 | **已终止**（`docs/309:62`），仅备选静态线索；未进入 HDMI/LCDC 监看缩放；CONFLICT 0 |
| B 照片 LUT | 19（8 缓存链 + 2 ID 上界 + 8 动态簇/函数 + 1 源表）+ 756 窗/223 入口统计 | `0x1fdd3/4` GET VERIFIED、SET NOT VERIFIED（222 排他 / 1 `0x1803ba0` UNTESTED）；持久化/菜单归属 NOT VERIFIED；INFERENCE；G4 BLOCKED |
| C1 LUT 监看改善 | 2（G4 探针 `0xff990060`/`0xff9a0068` 格式读法） | 7.30 显示路径字节级未核对，外部候选 CITED 禁止平移；真机 NOT TESTED |
| C2 更多功能备选 / 外部借鉴 | 本地工具快照 3 组 VERIFIED；外部功能锚点 0 个本地 VERIFIED | 方法论可借鉴，外部地址一律 CITED 禁止平移；G3 FAIL / G4 BLOCKED |
| 上游 GUI 边界 | 归入 C2 本地工具快照 | 上游前端源码已公开但本机未取得/未构建；本机 `/fuji` 为 WEB MOCKUP；禁止平移 |

- **CONFLICT 总计**：0 处（与 `docs/279/283/287/291/293/309` 一致）。
- **唯一下一步**：向父代理回报本清单与「反挤压已终止、仅静态线索」的边界结论；在获得明确新授权与门禁评估前，**不新增地址族、不输出补丁地址、不进入 G2/G3/G4、不触真机**；若后续仍要收敛照片 LUT 唯一开放项，仍严格限定 `docs/293 §6` 对 `0x1803ba0` 的 `x0` 来源静态取证（本轮一层复核未闭合）。
