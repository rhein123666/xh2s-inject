# 309 · 反挤压锚点消费者与上游分派有界静态判定（第 32 轮）

> **口径与红线**：STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；只读 host 静态字节 + Capstone 5.0.7 线性反汇编，每窗 ≤0x400 B，禁止全镜像无界 CFG；低 CPU；不跑模拟器、不补丁/打包/写 SD/触真机或原件、不提交或推送 GitHub、不改 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`/`docs/116` 及旧文档。本文件为新建，创建前已核对同名不存在。
> **证据等级**：`VERIFIED`＝亲读本地已校验镜像的静态字节/反汇编/SHA；`CONFLICT`＝与旧结论或外部自述字节级矛盾；`UNTESTED`＝运行时/真机/业务语义未验证。
> **前置与范围**：`docs/308`（73 行）的**唯一下一步**——在 APP 段 15 处精确引用窗 `0x3296bd0..0x3299960`（引用 `0x37806b0` 的 `ADRP #0x3780000 + ADD #0x6b0`）内做三项有界追踪；全部 VA 按字面核对，**未平移任何外部地址**。

## 1. 基线与取证台账（VERIFIED）

| 项 | 值 |
|---|---|
| 基线镜像 | `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B（`0x5e1a000`），`load_address=0`（文件偏移＝VA），只读 |
| 镜像 SHA256 | `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32` |
| 工具链 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7 |
| 脚本/输出 | `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r32_anamorphic_consumers/`：`r32c_lib.py`、`r32c_dump.py`/`.out.txt`、`r32c_dispatch.py`/`.out.txt`、`r32c_dispatch2.py`/`.out.txt`、`r32c_callers.py`/`.out.txt`、`r32c_strings.py`/`.out.txt`、`r32c_profile.py`/`.out.txt`、`r32c_data.py`/`.out.txt`、`r32c_evidence.py`/`.out.txt` |
| 窗口纪律 | 单次读取/切片恒 ≤0x400 B；ADRP+ADD 传播仅取 ADRP 后 ≤0x40 B；不建全局 CFG |

## 2. 判定一：`0x3ad8000+#0x9d0` 模式索引表的上游分派与索引计算（VERIFIED 字节 / UNTESTED 业务命名）

- **表基址与步长**：`0x3ad89d0`（`0x3ad8000 + #0x9d0`），记录步长 `#0x18`（24 B）；首条 0x400 B 窗 `0x3ad89c0..0x3ad8dc0` SHA256 `b7e8b655ad67ff9c42d684bb0941b3b98a924834cffa7a693444d5c889dba9f8`，`0x3ad89d0` 原始字节 `0000001700000001 0000000c00000005 0000000400000000`（小端 u32：`+0=0x17`、`+4=1`、`+8=5`、`+0xc=0xc`、`+0x10=0`、`+0x14=4`）。消费侧恒定 `ADRP #0x3ad8000 + ADD #0x9d0 + mov xN,#0x18 + madd idx,xN,x1` 再取 `[x0,#4]`（作为 `0x37806b0+#0x6b0` 的记录索引）与 `[x0,#8]`（模式分类）。
- **主窗内直接索引**（`0x3296800..0x3296c00`，SHA256 `0e2d0c21201affc55a0785f6ae4564bc7807ebfadba0558ea73532beb489ca16`）：
  `0x3296b7c 014200d0 adrp x1,#0x3ad8000`；`0x3296b80 21402791 add x1,x1,#0x9d0`；`0x3296b84 020380d2 mov x2,#0x18`；`0x3296b88 0004029b madd x0,x0,x2,x1`；`0x3296b8c 150440b9 ldr w21,[x0,#4]`；随后 `0x3296b90 00108052 mov w0,#0x80` + `0x3296b94 8b8f9497 bl #0x17ba9c0`、`0x3296b9c 62149797 bl #0x185bd24`，`0x3296ba0 80010034 cbz w0,#0x3296bd0` 与 `0x3296ba4..0x3296bcc`（`add w0,w19,#0x7c; cmp w0,#0x22; lsl x0,x1,x0; 0x3296bbc 210680d2 mov x1,#0x31; 0x3296bc0 8100c0f2 movk x1,#4,lsl #32; 0x3296bc4 1f0001ea tst x0,x1` 能力位掩码 → `csel w0,#0x24,wzr,ne`）决定是否放行进入 `0x3296bd0` 的几何表引用。
- **通用索引 helper `0x3297248`**（窗 `0x3297200..0x3297600` SHA256 `17403b0d17e7e934a6a6706067fb0a14ca04ea8d18a6bb399eb17d88dd8e2a21`）：`0x329724c 014200b0`、`0x3297250 21402791`、`0x3297254 020380d2`、`0x3297258 0004029b`、`0x329725c 000440b9 ldr w0,[x0,#4]`、`0x3297260 c0035fd6 ret`；APP 段该 helper 被 family 调用 7 次。
- **上游分派 `0x3294cd0`**（窗 `0x3294cc0..0x32950c0` SHA256 `667587c43e319cb5a0488b277e86f9807ee402ea1ef09102886eaed62812981e`）：`0x3294cdc 130040b9 ldr w19,[x0]` 取请求模式值；`0x3294ce0 c0cb9f52 mov w0,#0xfe5e` + `0x3294ce4 25989497 bl #0x17bad78`（通用 16-bit 打包设置读取）得 0x24 个 u16 阈值；`0x3294cf8 01004039 ldrb w1,[x0]`/`0x3294cfc 03f05f38 ldurb w3,[x0,#-1]` 组表；`0x3294d1c 3f00136b cmp w1,w19` 倒序匹配；`0x3294d34 1f840071 cmp w0,#0x21`、`0x3294d44 3f0c0071 cmp w1,#3` 将索引夹逼到 `[3,0x21]` 后返回，作为 `0x3ad89d0` 索引。另有 `0x32979c8`（窗 `0x3297900..0x3297d00` SHA256 `07e6391fd1c6e6624c0eb973a3cef91ec4db27b67be696549b15afcfb17439ec`：`0x32979d8 2108039b madd x1,x1,x3,x2` + `0x32979dc 21204039 ldrb w1,[x1,#8]`）与 `0x3298bcc`（窗 `0x3298bc0..0x3298fc0` SHA256 `89aa341c66ef58b8cec8d9b324854637bb975b42222e5c38ad9e7fa448b472cb`）提供特殊模式/变体分派。
- **定性**：索引链清楚且由静态字节闭环验证（`VERIFIED`）；`0x3ad89d0` 是「模式请求 → 阈值表 → 0x18 B 模式描述记录 → `+4` 几何表索引」的分派表，但其业务命名（录制模式/窗口集合）仍 `UNTESTED`。

## 3. 判定二：`0x37806b0` `ldrh` 字段下游消费者与 HDMI/LCDC 监看缩放判定（VERIFIED 有界负结果 / UNTESTED 业务归属）

- **表与步长**（承 `docs/308 §3`，本轮复核）：`0x37806b0..0x3780ab0` SHA256 `4367d02954fbdc88c6b18eb1e850072a1edec936c46026638f717b8ab0e8dbe2`；40 B（`0x28`）步长，含 `(0x1860,0x1040)=6240×4160` 等 open-gate 周边几何。
- **下游消费者逐处（均为 `ADRP #0x3780000 + ADD #0x6b0` + `madd ...,#0x28` + `ldrh`）**：
  1. `0x32976ac..0x32976e8`（窗 `0x3297580..0x3297980` SHA256 `b16605acd3d194f36ad91e36a460bb6e9f4de76b4fda5306b2869a8065cf61ef`）：`0x32976ac 422700b0`、`0x32976b0 42c01a91`、`0x32976cc 040580d2 mov x4,#0x28`、`0x32976d0 6308049b madd x3,x3,x4,x2`、`0x32976d4 63484079 ldrh w3,[x3,#0x24]`→`strh w3,[x1,#2]`、`0x32976e4 404c4079 ldrh w0,[x2,#0x26]`→`strh w0,[x1]`（几何字段写入 2 元输出）。
  2. `0x3297a0c..0x3297a68`（窗 `0x3297980..0x3297d80` SHA256 `9601ccef0fd5b297a39b7a7adb05c98bc4e76d92bd9e4ca8e41bd65b45df6a18`）：`0x3297a44 412700b0`、`0x3297a48 21c01a91`、`0x3297a4c 020580d2`、`0x3297a50 0004029b`、`0x3297a54 01144079 ldrh [x0,#0xa]`、`0x3297a5c 01104079 ldrh [x0,#8]`、`0x3297a64 01084079 ldrh [x0,#4]`，写 4 元 `[x19..#0xc]`；特殊分支经 `0x3258f8c`/`0x329978c` 换索引后调 `0x3299910`。
  3. `0x3297c40..0x3297c94`（窗 `0x3297c40..0x3298040` SHA256 `721b24ccf1f12aa6551c7d26394d6280a603c1c120eef93dff88f29429bdd89e`）：`0x3297c78 412700b0`、`0x3297c7c 21c01a91`、`0x3297c84 0004029b`、`0x3297c88 01244079 ldrh [x0,#0x12]`、`0x3297c90 01204079 ldrh [x0,#0x10]`。
  4. `0x3297d80..0x3297dd4`（窗 `0x3297d80..0x3298180` SHA256 `e9d97c7fd849da7116e0a3e2a54befa28dce1c81e371fae79899e4503fbd62ae`）：`0x3297dc0 412700b0`、`0x3297dc4 21c01a91`、`0x3297dcc 0004029b`、`0x3297dd0 01384079 ldrh [x0,#0x1c]`；后续 `0x3297da8..0x3297dd4` 用 `#0x64` 做百分比裁剪与 `udiv` 奇偶/尺寸对齐，`0x3297fa8` 枚举 `0..0x23` 汇总，`0x3298104` 清 0x2c B 并生成 0x2c B 描述符。
  5. `0x3299808..0x3299870` 与 `0x3299910..0x3299974`（同窗 `0x3299800..0x3299c00` SHA256 `98f27b9f6eec51dd84dbe0a67e482968b5529190deb55ef78784a3148d04fad5`）：`0x3299858 212700f0`、`0x329985c 21c01a91`、`0x3299864 0004029b`、`0x3299868 1b3c4079 ldrh [x0,#0x1e]`、`0x329986c 19404079 ldrh [x0,#0x20]`、`0x3299870 1a444079 ldrh [x0,#0x22]`；以及 `0x3299960 212700f0`、`0x3299964 21c01a91`、`0x329996c 0004029b`、`0x3299970 1b384079 ldrh [x0,#0x1c]`、`0x3299974 19404079 ldrh [x0,#0x20]`，下游分别调 `0x328359c`/`0x3283768`（窗 `0x3283580..0x3283980` SHA256 `6eb2440c81c63275ee39eddc4ae1eb218ab08f97af45205efcbd23595da1654a`；窗 `0x3283740..0x3283b40` SHA256 `48b5e45a608976dfb2b5b5444edd0c7438202252ee60e9fad514dabdf689b68b`）做裁剪/宽高比计算。
- **有界负结果（HDMI/LCDC 监看缩放）**：
  - family 区 `[0x3296400,0x3299c00)` 仅有 5 个 ADRP 页：`0x1f93000`、`0x3780000`、`0x3ad8000`/`0x3ad9000`、`0x4a5b000`（`r32c_profile.out.txt`，`VERIFIED`）；**0 处** ADRP 指向 `0x34c0000..0x3510000` 的 HDMI/LIVEVIEW/MONITOR/ASPECT 字符串区。
  - APP 段 ≤0x400 B 滑窗关键词扫描（`r32c_strings.out.txt`）：`HDMI` 2055、`LIVEVIEW` 19、`MONITOR` 52、`ASPECT` 24、`CROP` 70 命中**全部**落在 `0x34c4358..0x350af15` 字符串区；`LCDC`、`SCALER`、`ANAMORPHIC`、`DESQUEEZE` 在 APP 段 **0 命中**（`VERIFIED` 字面 ASCII 负结果）。
  - APP 段 BL 扫描（`r32c_callers.out.txt`）：family `[0x3296800,0x3299c00)` 共 1268 条 BL 边、168 个目标，全部为通用设置/内存 helper 与同族几何/裁剪函数；未见向显示输出/HDMI 缩放子系统的直接调用边。
- **判定**：这些 40 B 几何记录进入的是**录制/模式几何、裁剪与分辨率参数计算链**；在可观察的有界静态证据内**未进入 HDMI/LCDC 监看缩放路径**（`VERIFIED` 有界负结果；运行时或跨模块指针传递的业务语义仍 `UNTESTED`）。按 `docs/308 §7` 规定**明确维持「无反挤压锚点」并终止该分支**，不外推、不臆造机内反挤压开关。

## 4. 判定三：`0x3296800..0x3296c00` 的 `BL #0x17bac60` 与 `docs/273` AF 阈值分支交集性质（VERIFIED 字节 / UNTESTED 业务路径）

- **window 内两处调用**（窗 `0x3296800..0x3296c00` SHA256 `0e2d0c21201affc55a0785f6ae4564bc7807ebfadba0558ea73532beb489ca16`）：
  - `0x3296800 18919497 bl #0x17bac60`（同一函数 `0x32967a0` 内 `0x32967c0 20479f52 mov w0,#0xfa39` + `0x32967c4 27919497 bl #0x17bac60`，窗 `0x3296400..0x3296800` SHA256 `e528cb417d90530a064dd54ffacef63aef6d6ec49ea820ede675ecaeef91a33c`），键为 `0xfa32..0xfa37/0xfa39` 族的几何/模式设置项；`0x3296a44 57ffff97 bl #0x32967a0` 是同族唯一 APP 调用者。
  - `docs/273` 第 10 项 AF 阈值分支（窗 `0x3448400..0x3448800` SHA256 `48a4f7e9bdb6cbe809cba656b9969c81b257ec9814f270027c8bf2c37b71d69e`）：`0x3448404 20748152 mov w0,#0xba1`、`0x3448408 2000a072 movk w0,#1,lsl #16`（键 `0x10ba1`）、`0x344840c 15ca8d97 bl #0x17bac60`、`0x3448414 810c8052 mov w1,#0x64`、`0x3448418 007c011b mul w0,w0,w1`、`0x344841c 9f02006b cmp w20,w0`。
- **共用 helper 本体**（`0x17bac60`，窗 `0x17bac40..0x17bb040` SHA256 `78c21c125f308c3720b0186892e3f57e4c9cf2d23f26e43000f278c246cab25b`）：`0x17bac60 fd7bbfa9 stp x29,x30,[sp,#-0x10]!`、`0x17bac64 fd030091 mov x29,sp`、`0x17bac68 56ffff97 bl #0x17ba9c0`、`0x17bac6c fd7bc1a8 ldp x29,x30,[sp],#0x10`（薄包装）；`0x17ba9c0`（窗 `0x17ba9c0..0x17badc0` SHA256 `3f68ca6d1b20ec81963f318cebf87cc50221b5f9d39fba23e240fbb5a48f761e`）：`0x17ba9cc 016100b0 adrp x1,#0x23db000`、`0x17ba9d0 331846f9 ldr x19,[x1,#0xc30]`、`0x17ba9d4 d8ffff97 bl #0x17ba934`、`0x17ba9d8 604a6038 ldrb w0,[x19,w0,uxtw]`——全机通用设置字节读取器。
- **性质判定**：两处仅共享**通用 helper 地址 `0x17bac60`**（`helper 级间接交集`，与 `docs/308 §6` 一致）；读取键完全不同（几何族 `0xfa32..0xfa39` vs AF 阈值 `0x10ba1`），调用者所在函数、数据表与返回用途均不相交，**不是实质路径相交**（无 AF 门控/队列/状态字段共享，`VERIFIED` 静态字节；业务运行时交互 `UNTESTED`）。

## 5. 分级汇总与边界

| 判定 | 核心 VA / 原始字节 | ≤0x400 B 切片 SHA256 | 分级 |
|---|---|---|---|
| 1 上游分派 | `0x3296b7c 014200d0`、`0x3296b80 21402791`、`0x3296b88 0004029b`、`0x3294cdc 130040b9`、`0x3294ce0 c0cb9f52`、`0x3294d1c 3f00136b` | `0e2d0c21201affc55a0785f6ae4564bc7807ebfadba0558ea73532beb489ca16`（`0x3296800`）；`667587c43e319cb5a0488b277e86f9807ee402ea1ef09102886eaed62812981e`（`0x3294cc0`） | 静态链 VERIFIED；业务命名 UNTESTED |
| 2 消费者与监看缩放 | `0x32976d4 63484079`、`0x3297a54 01144079`、`0x3297c88 01244079`、`0x3297dd0 01384079`、`0x3299868 1b3c4079`、`0x3299970 1b384079` | `b16605acd3d194f36ad91e36a460bb6e9f4de76b4fda5306b2869a8065cf61ef`；`9601ccef0fd5b297a39b7a7adb05c98bc4e76d92bd9e4ca8e41bd65b45df6a18`；`98f27b9f6eec51dd84dbe0a67e482968b5529190deb55ef78784a3148d04fad5` | 有界未进入 HDMI/LCDC 缩放 VERIFIED；真机/跨模块指针语义 UNTESTED |
| 3 helper 交集 | `0x3296800 18919497`、`0x32967c4 27919497`、`0x344840c 15ca8d97`、`0x17bac68 56ffff97`、`0x17ba9d8 604a6038` | `0e2d0c21201affc55a0785f6ae4564bc7807ebfadba0558ea73532beb489ca16`；`48a4f7e9bdb6cbe809cba656b9969c81b257ec9814f270027c8bf2c37b71d69e`；`78c21c125f308c3720b0186892e3f57e4c9cf2d23f26e43000f278c246cab25b` | helper 级间接交集 VERIFIED；实质路径不相交 VERIFIED |

- **CONFLICT**：无本地字节级冲突；须防止把「模式索引/几何表消费者闭环」误读为「已发现 HDMI/LCDC 监看反挤压路径」，本轮明确否定该表述。
- **UNTESTED**：表项业务命名、跨模块全局指针传递、运行时/真机录制与监看效果；真机 NOT TESTED；未平移外部地址，未输出补丁地址。

## 6. 唯一下一步

- **`docs/308 §7` 的唯一下一步已完成**：判定几何表未进入 HDMI/LCDC 监看缩放路径，明确维持「**无反挤压锚点**」并**终止该分支**；不追加 `docs/116`，不改状态文件与旧文档，不提交 GitHub，不进行真机/模拟器验证。
