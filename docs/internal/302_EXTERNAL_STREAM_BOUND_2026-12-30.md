# 302 · 四流之外外部镜像/流有界来源核查（STATIC ONLY）

- 口径：STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；低 CPU；禁止全镜像无界 CFG；所有读取/扫描窗 ≤0x400 B；不跑模拟器、不补丁/打包/写 SD/触真机或原件、不提交或推送 GitHub、不改 116/状态文件/旧文档；不输出补丁地址或真机动作。
- 工具链：`C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。脚本与结构化输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r28_ext_streams/`（`s0_inventory.*`、`s1_ffboot_baseline.*`、`s2_windows.*`、`s3_main.*`、`s4_chain.*`、`s5_callback.*`、`s6_adrp_prop.*`）。
- 基线（未改）：OS `0x1421000` SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`；APP `0x2cca000` SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- 承接：`docs/300_RUNTIME_SOURCE_CROSS_BOUND_2026-12-30.md` §唯一下一步；本文件为新建，创建前已核对同名不存在。

## 1. 外部镜像/流可用性核实（VERIFIED）

`E:/AIWorkspace/cache/tmp/f12_audit_730/manifest.json` 与 `dat_inspect.py` 确认 v7.30 catalog `FWUP0027-730catalog.DAT` 仅含 4 个 method4 流（`0x300274/0x840274/0xf20274/0x24a0274`）；原四流之外并不存在第 5 个流。但本地确有可建立 VA 基址的完整 stock RAM 镜像：

| 标识 | 路径 | 字节数 | SHA256 | VA 可建性 |
| --- | --- | --- | --- | --- |
| FFBOOT（关键） | `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin` | 98,672,640 (`0x5e1a000`) | `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32` | **VERIFIED**：`load_address=0`，文件偏移 == VA（见 docs/90/92/94/95）；`0x1705344` 字 `60164079` = stock `0x79401660`；覆盖 `0x4ceb8`、`0x2749c48/50/58`、`0x28f59e8`、`0x98dd8`、`0x29e3584/8`、`0x296a7e0` |
| F12_OS | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin` | 12,015,376 | `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` | `0x1421000..0x1f96710` |
| F12_APP | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin` | 14,843,904 | `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` | `0x2cca000..0x3af2000` |
| F12_LAZY | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00f20274_lazy.bin` | 14,823,424 | `835c88113270f440d1b3cc628930eb37169fb17f1b0070c6cb65633337909575` | `0x4ff7000..0x5e1a000` |
| F12_PARAM | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-024a0274_param.bin` | 7,307,744 | `a109cbfecb5e1601678df8e6c1b9724bf21a7da22d010006548767d11b1d39cb` | `0x580000..0xc781e0` |
| DAT_730 / DAT_730D | `E:/AIWorkspace/projects/XH2S_firmware/legacy-working/富士フィルム/FWUP0027-730catalog.DAT`、`FWUP0027.DAT` | 110,302,568 | `87c566c1ff6343e4c7463a4ef968183f41d1f24cc63d610433d3a387b13f731b` | 容器，无直接 VA 基址 |
| DAT_IMG | `E:/AIWorkspace/projects/XH2S_firmware/legacy-working/extract/FWUP0027.image.bin` | 110,301,940 | `d22375c47d6cf5e16a8dbbae0bcf9369872753927a7778aa7d85c55c23b5dd2f` | 无直接 VA 基址 |
| MARBLE | `E:/AIWorkspace/out/sdtest/xh2s-build/marble_init.bin` | 141,824 | `dded67addf7d7a2325ee4cb32cef79ea8524b040bdd13db04ccbf8dd1c6d4492` | 引导片，不含目标区 |
| RAM_2900000（历史转储） | `E:/AIWorkspace/2026-12-17-15-48-25/af-inject/run_ramdump/dump-2900000.bin` | 2,097,152 | `09e79011e1dd1a54022e0d75ee7f51a8da4911d83112e0ca1c2d1b6ba099dc73` | `@0x2900000`；非 stock 落盘镜像，不含三目标区 |
| RAM_28000000 / RAM_29000000（历史转储） | `E:/AIWorkspace/2026-12-17-15-48-25/af-inject/waveform/diag1/dump-28000000.bin` / `dump-29000000.bin` | 4,194,304 / 4,194,304 | `bb9f8df61474d25e71fa00722318cd387396ca1736605e1248821cc0de3d3af8` / `6de304238193ad8f50f29c8bb461dcb9b25a3a327d1e1c4555d40a6abd53d80e` | 同上，非 stock 落盘镜像 |
| 其他机型 | `GXUP0007.image.bin`、`GXUP0006_251.DAT`、`FPUPDATE_X100VI_131.DAT`、`FWUP0024_XT4_212.DAT` | — | `671e3568d63e6e43ac921247a2d69c2280888f11369aff563272a3bec6fe7a78`、`cae1d15051466b1fb1467e5910269a4056aba05ad7c0c3181668bc78530cbc59`、`0d48d2ae26ac7ebab9b0e4cac56324807ec1ea8ae30df06b0b9e79066dc0a14a`、`853d273b5603d3a2b93493f0ebd6a762b0b4b6bdc70317777775ae5f8ed93bc5` | 非 X-H2S v7.30，排除 |

`s1_ffboot_baseline.py` 逐段比对：FFBOOT 内 `0x1421000`、`0x2cca000`、`0x4ff7000`、`0x580000` 四段与上述 OS/APP/LAZY/PARAM 四流逐字节相等（VERIFIED）。故 FFBOOT 即四流之外可读、可建 VA 基址的 stock 落盘镜像；FASTBOOT/PARAM 等内存侧运行态仍为 UNTESTED（无真机/模拟器转储）。

## 2. ≤0x400 B 有界窗口精确检索（全项 VERIFIED）

窗口记法 `[lo..hi)`，切片 SHA256 为该 0x400 B 窗内容。所有计数在 FFBOOT 全 98,672,640 B 上以定长 4 B 对齐扫描完成（只做字节/指令模式匹配，不做无界 CFG）。

| 目标 VA | 原始字节（落盘） | 0x400 B 切片 SHA256 | ADRP+ADD/SUB 物化 | 8 B qword / 4 B word32 字面量 | 精确写者 | 判定 |
| --- | --- | --- | --- | --- | --- | --- |
| `0x2749c48` | `0000000000000000` | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`（`2749b48..2749f48`） | 0（`0x2749000` ADRP 计数 0） | 0 / 0 | 0 | **VERIFIED**（静态零、无静态写者） |
| `0x2749c50` | `0000000000000000` | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`（`2749b50..2749f50`） | 0 | 0 / 0 | 0（仅运行态 `0x4cd74` 条件写回） | **VERIFIED**（静态零） |
| `0x2749c58` | `0000000000000000` | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`（`2749b58..2749f58`） | 0 | 0 / 0 | 0 | **VERIFIED**（静态零） |
| `0x4ceb8` | `fd7bbda9fd030091f50300a9f763...` | `276ef911823238637a61fe35a4fa498d55e7b71816530622d92e609e7aa9b83f`（`4cdb8..4d1b8`） | `0x1801414/18` `e1fffff0`/`21003e91`（窗 `1322a3139f0673f4536ebdfa24c0213256c4b7180c82a8191532cdaae1cfe0c4`） | 0 / 0 | 代码段，不适用 | **VERIFIED**，CONFLICT 0 |
| `0x28f59e8` | `0000000000000000` | `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`（`28f58e8..28f5ce8`） | 0（`0x28f5000` ADRP 256 条，后继 ≤0x40 B 传播 0 条物化该 VA） | 0 / 0 | **0 STR** / 33 条 64 位 LDR | **VERIFIED**（静态零、只读引用） |

`0x28f59e8` 的 33 条 LDR 分布（`s6_adrp_prop.py`，按 ADRP VA 升序，均为 `LDR X?, [Xbase, #imm]`）：
- 首个 OS 侧引用：`0x163eb64 adrp x0,#0x28f5000` `a09500f0` + `0x163eb68` `01f444f9`（切片 `a2a02c7e316bc05bc63ae2c13f609f6947e7787130c0957b516a73360ce1cacd`）。
- `0x2f08d90`、`0x2f0a610`、`0x2f1dec8`、`0x2f1eec4`、`0x2f20328`、`0x2f204c0`、`0x2f20c64`、`0x2f20d1c`、`0x2f21768`、`0x2f21a34`、`0x2f21d98`、`0x2f21e84`、`0x2f22618`、`0x2f22694`、`0x2f2291c`、`0x2f2316c`、`0x2f237c8`、`0x2f23914`、`0x2f23af0`、`0x2f23ca8`、`0x2f2424c`、`0x2f247a8`、`0x2f24940`、`0x2f24c48`、`0x2f24e00`、`0x2f253f4`、`0x2f25564`、`0x2f25dac`、`0x2f26054`、`0x2f261c8`、`0x2f2c274`、`0x2fd0140`。
- 其中 B/C 写者旁证 `0x2f24940`/`0x2f24944` `80ceffb0`/`01f444f9`（切片 `595dbb9df1d682972825870b7adf188919ca57c7f62553b11abd99b04d652bfc`）；模式入口 `0x2f2c274`/`0x2f2c278` `40ceffb0`/`14f444f9`（切片 `837485817bfbe41c2f6dc3bb17775565d7913cea07f2d5dd3faf0fd956ebe97e`）。

其他精确计数：
- 对 `{0x2749c48,0x2749c50,0x2749c58,0x4ceb8,0x28f59e8}` 的 8 B qword 与 4 B word32 字面量命中数 **0 / 0**。
- 直接 `BL/B #0x4ceb8` 恰 3 处：`0x17edca0 867ca197`（窗 `2bf24c567085e471d6cce83503ce97fe48e915c1d804dd5372e8004c9677feaf`）、`0x17ef838 a075a197`（`ad843b0ee9fdf327e9a50a58a4a128e7a9a2ead45097a7b5f68786afd58042d2`）、`0x17ef8b8 8075a197`（`e838c334d381d45d1217590bd20aacf158b61364dad5932c9960f139d0264409`）。
- 17 B ASCII 正则 `(?i)([0-9a-f]{10}),([0-9a-f]{4})\x00` 全 FFBOOT **0 命中**。
- `0x98dd8`（id=0x5e 描述符槽，`0x98af0+0x5d*8`）落盘零，切片 `5f70bf18...3c6ef`（`98cd8..990d8`）；全镜像 ADRP `#0x98000` 10 条，对该 VA 0 物化/0 STR。

## 3. 静态可证链与 B/C、R2 收敛判定

**已证链（VERIFIED，定长有界反汇编）：**
1. `0x4ceb8` 窗 `276ef911...`：`w20=id`、`x19=结构体指针`；`0x4cf70..0x4cf7c` 从 `[0x98af0+(id-1)*8]` 取描述符指针（id=`0x5e` → `0x98dd8`，落盘 0），为空则 `0x4cfcc bl #0x4cd20` 动态分配。
2. `0x4cd20..0x4ceb8`（0x198 B，SHA `feede287fb9d57f909d2295a0de999b716a9274459aa2500a7be21db9936ebf7`）：`0x4cd9c ldr x4,[x19,#0x28]` 取槽 `+8`（对 `0x2749c40` 即 `0x2749c50`）；`0x4ce18 cbz x4,#0x4cea4`，为 0 则 `0x4cea4 bl #0x55e44` 分配并写回；`0x4cd74` 将 `[x19]`（回调指针 `0x1800f80`）写入 `[x20+0x168]`（窗 `1c6d2d7958d6b1fcca00a727e13afbcb5a5fa66f377241f359676f964c72e3ab`）；`0x4ce40` 将新描述符 `x20` 写回 `[0x98af0+(id-1)*8]`（窗 `4ff5289437d26333059cba9508d9b32d13f7a4ed47898affd1f101eb34186782`）；`0x4ce88 bl #0x442a0`（窗 `7a7bc1de25421d0e2cde9a2755f58b1656e1198b0f2b8d89a55f07bb1f084753`）。
3. 回调 `0x1800f80` 窗 `2147617eb8ca352b031f3e912084fc03d067415662ae2c57b368ae5b30209c79`：`0x1800f98 mov x20,x0`；`0x1800fd0/4` 物化 `0x296a7d0`；`0x1800ff0 ldr x1,[x20]`、`0x1800ff4 str x1,[x0,#0x10]`（窗 `bd4fc446e8638a9466404a47350ff3635a4168bc931a46bf14a1021472762f1a`）⇒ `R2=[0x296a7e0]=[x20]`，即回调入参首 qword。全 FFBOOT 中 `0x1800f80` 直接 BL/B 命中 0、qword/word32 字面量 0，`ldr x?,[x?,#0x168]; blr` 组合 0 命中。

**判定：B/C 与 R2 均未收敛（NOT VERIFIED / UNTESTED，CONFLICT 0）。** 静态只能证明落盘全零与动态分配链存在，无法给出 B/C 或 R2 的静态可证值，也无法给出排他区间（目标常量 `0x1fdd3/0x1fdd4` 未排除亦未证实）。具体未知量：
- `[0x28f59e8]` 运行时字符串指针由哪个写者、何时赋入（33 条 LDR 只读，0 STR）。
- `[0x2749c50]`/`[0x98dd8]` 描述符与对象指针由 `0x55e44`/`0x442a0` 运行态分配的具体地址与顺序。
- `0x1800f80` 的实际调用边及入参 `x0`（决定 `R2=[x20]`）。
- `B=[0x29e3584]`、`C=[0x29e3588]` 运行期写入链及与 `0x28f59e8` 字符串值的等价性；`0x1fdd3/4` 运行时写入。

## 4. 结论与状态（明确回答）

- **222 排他 / 1 有界未证达（`0x1803ba0`）：无变化。** 本轮未新增排他项，也未证达该唯一未证达项；CONFLICT 保持 0。
- 新增的是外部流可用性证据：FFBOOT stock 整镜像可建 VA 基址且四流逐字节一致，但其 BSS 落盘全零，动态分配链在静态口径下无法闭合运行时值。
- `0x1fdd3/4` 运行时写入：**NOT VERIFIED**；持久化/菜单归属：**NOT VERIFIED**；业务命名：**INFERENCE**；**G4 BLOCKED**。
- 不提供补丁地址、不提供真机动作；222/1 计数、116 与旧文档均未改动，未提交 GitHub。

## 5. 唯一下一步

在同等 STATIC ONLY / 低 CPU / ≤0x400 B 有界口径下，以 FFBOOT 为 VA 基址，沿已证边界做**有界调用点回溯**：从 `0x1801414/18`、`0x17edca0`、`0x17ef838`、`0x17ef8b8` 四个已证引用点向外逐跳（每跳 ≤0x400 B，禁止全镜像无界 CFG）追踪 `0x1800f80` 入参 `x0` 与 `[0x28f59e8]` 的动态写者，目标是给出 `R2=[0x296a7e0]` 与 `B/C=[0x29e3584/8]` 的静态排他区间或明确不可判定证明；在此之前继续维持 222 排他 / 1 有界未证达与 G4 BLOCKED。
