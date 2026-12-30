# 291 · X-H2S v7.30 动态 `add/sub` id 簇源寄存器上界回溯（第23轮）

> **性质与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`。仅只读切片字节、Capstone 5.0.7 有界静态反汇编与线性字节模式检索；未跑模拟器、未补丁、未打包、未写 SD / 原件、未触真机 / 刷写路径、未提交或推送 GitHub、未改 `116/CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 旧文档。按 docs/266 §L4 执行：不输出补丁地址、不进入 G2/G3/G4，G4 维持 `BLOCKED`。业务命名一律 `INFERENCE`；「有界未证达」≠「不可达」，不得写成「无写入」。

## 1. 输入口径与承接锚点（VERIFIED）

| 项 | 值 |
|---|---|
| OS（stream_00） | `E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，12,015,376 B，base `0x1421000`，VA `[0x1421000,0x1F96710)`，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`（本轮复核一致） |
| 承接 docs/283 §2.2 | OS `0x17baba4..0x17babe4`（64 B，SHA256 `887d5e4557fc47f111223f2eed36cf1e417b814bdedf549859a7adc897ff5add`）= `and w20,w1,#0xff; adrp x1,#0x23db000; ldr x19,[x1,#0xc30]; bl #0x17ba934; strb w20,[x19,w0,uxtw]`，`*(0x23dbc30)=0x27008000`，为 `strb w20,[*(0x23dbc30)+w0]` 写入方 |
| 承接 docs/283 §2.2 / docs/287 §2.1 | `0x17ba934..0x17ba994`（96 B，SHA256 `5afa6a78c4db3f047ee774c0e1c262daed79ae84ec9e5919bec4461d09b54467`）对 `w0<0x720000` 直通（`mov w0,w19` 原样返回）；`0x1fdd3/4 < 0x720000`，若传入 SET 将直通写 `0x27008000+0x1fdd3/4` |
| 承接 docs/287 §5 唯一下一步 | OS `0x17a84xx` 动态 `add/sub` id 簇 223 处（OS 311 个 `0x17baba4` 直接 BL 中 `w0` 末写者为 `add`（204）/ `sub`（19）者）做源寄存器上界回溯 |
| 工具 | `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7 |

**有界口径（无全局 CFG）**：223 处入口逐一取 `[BL-0x300, BL+0x100]` **精确 0x400 B/入口**窗口（223 窗均 1024 B，223 个互异 SHA256，逐窗原始字节留存 `r23_entries.json`）；从 `w0` 末次写入者逆序回溯定义链（≤8 跳 / ≤0x400 B 窗），遇函数序言或窗内无前驱定义即标记 `CROSS_FUNCTION_PARAM_OR_NO_DEF` 并按规则停止；再用**有界一跳调用方 + 循环出口条件**消解跨函数参数。所有低于 OS 基址的 VA 不解释为段内偏移。

## 2. 223 个入口的分组上界回溯（VERIFIED 有界 / UNTESTED 分列）

### 2.1 分组汇总

| 组 | 入口数 | VA 范围 / 形态 | 静态可证 `w0` 区间 | 对 `0x1fdd3/4` | 等级 |
|---|---:|---|---|---|---|
| A | 62 | `0x17a8760..0x17a8b64` 单大簇 | `[0x741000, 0x743fff]` | 下界排除 | **VERIFIED（有界）** |
| B | 72 | 8 个 9 入口常值循环（如 `0x17a8d38..0x17a8dc0`） | `[0x741f00, 0x74f000]` | 下界排除 | **VERIFIED（有界）** |
| C | 72 | 8 个 9 入口一跳参数循环（如 `0x17a8480..0x17a8508`） | `[0x723a00, 0x74f000]` | 下界排除 | **VERIFIED（有界，含一跳调用方证据）** |
| D | 3 | `0x185b7d8..0x185b804` | `[0x761c00, 0x76249a]` | 下界排除 | **VERIFIED（有界）** |
| E | 1 | `0x1803ba0` | `[0x0, 0x7e0000]`（上界可证，区间含两 id） | 有界未证达 | **UNTESTED** |
| F | 13 | `0x1853568`、`0x1853ccc..0x1853d28`、`0x1853ed8..0x1853f34` | `[0x0, 0xffffffff]`（表加载 32-bit 不可界） | 有界未证达 | **UNTESTED** |

**总计**：223 入口中 **209 处**静态区间下界 `> 0x1fdd4`（可证排除 `0x1fdd3/4`）；**14 处**有界未证达（`UNTESTED`）。223 窗内原始 4 B 对齐字面量 `0x001fdd3/0x001fdd4` 命中 **0 处**（VERIFIED 有界）。

### 2.2 各组证据切片（VA / 原始字节 / SHA256 / 等级）

| 组 | 证据 VA 与反汇编要点 | 切片 | SHA256 | 等级 |
|---|---|---|---|---|
| A | `0x17a8714`: `mov w26,#0; mov w27,#0x125d; movk w27,#0x74,lsl #16; add w20,w26,#0x741,lsl #12; add w20,w20,#0x200; add w22,w26,#0x741,lsl #12; add w22,w22,#0x7eb; add w21,w26,#0x741,lsl #12; add w21,w21,#0xdd6; mov w25,#0x1200; mov w24,#0x1201; mov w23,#0x1202`；`0x17a8834 cmp w20,w27; b.ne`；`0x17a8b68 add x28,#0x7c; add w27,#0x65; add w26,#0x65; subs w0,w0,#0x848`（外循环 15 次 ⇒ `w26<=0x5ba`） | `0x17a8714..0x17a874c`（56 B） | `34aeba46211a8145096b6f5e51082fcf2451911ee9db704c9df825e06c0e7930` | VERIFIED |
| A | 循环尾/出口条件 | `0x17a8b68..0x17a8b80`（24 B） | `020a77f3c3eb6a29b592f7c7416f444c0b2bc092f0b73859fa612ea621ccda54` | VERIFIED |
| B | `0x17a8ca8 mov w22,#0x365d; movk w22,#0x74,lsl #16`（8 组基值 `0x74245d..0x74ea5d`）；`0x17a8d2c sub w19,w22,#0x5c`；`0x17a8dcc sub w0,w22,#0x743,lsl #12; subs w0,w0,#0x8bb; b.ne` 精确循环出口 ⇒ `w22` 收敛至常量且始终 `>0x742000` | `0x17a8ca8..0x17a8d38`（144 B） | `8c2d13230eb67aa7e796dfd85e8f20a27cbf176151560d1ee80faa6d28de4214` | VERIFIED |
| B | 代表出口条件 12 B | `0x17a8dcc..0x17a8dd8`（12 B） | `dbb94c16a16995c09aec6f87fc1f7e4834d5de90fb41cfed3b1fe9358a9c4399` | VERIFIED |
| C | `0x17a8370 mov x25,x2`（局部链止于跨函数参数）；一跳唯一调用方 `0x18577ec..0x1857858` 7 次均为 `mov x2,#0; mov w1,#0x64; mov w0,#1; bl`；`0x17a8450 mov w0,#0x5d; movk w0,#0x74,lsl #16; str w0,[sp,#0x88]`（8 组基值 `0x74..5d`） | `0x17a8370..0x17a847c`（268 B） | `d86abec6e0fbb309b4c61ef19ee88e8d443054209f9a22c514d5afdc814b6eea` | VERIFIED（一跳） |
| C | 外循环 `0x17a8600..0x17a864c`：`add x0,#0x8ac`、 `[sp+0x88]+=0x5eb`、`cmp w0,#0x2d`（`j<=45`）、`w22=0x723a65+(j<<4)`、`w25=[sp+0x88]` ⇒ 内/外循环全区间 `[0x723a00,0x74f000]` | `0x17a8600..0x17a8650`（80 B） | `438c22abdd722cb6fde21754d32c4f0013df91a164866b80c44342f1d2013ea7` | VERIFIED（一跳） |
| C | 唯一一跳调用方分派器 | `0x18577ec..0x185785c`（112 B） | `e59349e39d19bc5b3d6ff2d355da695fb280972c0d42f69358dd3ba77f29e3e3` | VERIFIED |
| D | `0x185b774 mov w23,#0x1c38; movk w23,#0x76,lsl #16`；`w24=w23+0x70*j`、`cmp w21,#0xf`（`j<=14`）；`w19=w24-0x38/-0x37/w24/w24+1` | `0x185b774..0x185b820`（172 B） | `431933df517b665481caca4eaac3295b13717530d4bd99e6f6791c34d5b16903` | VERIFIED |
| E | `0x1803b7c add w0,w1,w0; cmp w0,#0x7e0,lsl #12; b.hi` + `0x1803b9c add w0,w19,w0`；`w19<[x20+4]` ⇒ 上界 `<=0x7e0000`，但含 `0x1fdd3/4` | `0x1803b70..0x1803bb4`（68 B） | `43115f6814bed8db2e9f48555d23b71eb62c681fcacbd623513b26d9584520c4` | UNTESTED |
| F | `0x1853f00 add w0,w25,w0` + `ldr w0,[x26,#8/0xc/0x10/0x14]`（`x26=0x1e18278+(x19<<6)`，表值 32-bit 未界） | `0x1853f00..0x1853f38`（56 B） | `f23949a302b788402ecb75358ccb4c026a50483fb7b6ac0c21cd58a0aba4c32a` | UNTESTED |
| F | `0x1853b80 mov w0,#0x3a65; movk w0,#0x72,lsl #16; str w0,[sp,#0x88]` 等表初值 | `0x1853b80..0x1853b9c`（28 B） | `2c019bb62be817ad1ff42d9f0441b0ab7fed4e04a20a95e6b712ec470ce22a3b` | UNTESTED |

### 2.3 每入口定义链样例（VA / 原始字节 / 0x400 B 窗 SHA256）

| BL VA | `w0` 末写者（VA / 原始字节 / 指令） | 逆序定义链（≤0x400 B） | 窗口 `[BL-0x300,BL+0x100]` SHA256 | 等级 |
|---|---|---|---|---|
| `0x17a8480` | `0x17a847c` `60060051` `sub w0, w19, #1` | 0x17a847c `sub w0, w19, #1` → 0x17a8474 `sub w19, w25, #0x5c` → (边界) `CROSS_FUNCTION_PARAM_OR_NO_DEF` | `0ab108ca109137185b25e9850a16bd9c1dbd62a2236d8dd09cf85f82f3e705ef` | VERIFIED 排除 |
| `0x17a84c0` | `0x17a84bc` `20070011` `add w0, w25, #1` | 0x17a84bc `add w0, w25, #1` → (边界) `CROSS_FUNCTION_PARAM_OR_NO_DEF` | `f2bd4862e37c7fb51fc2dcdf642104596e0cd68020fe30bc4c66a10644f4e352` | VERIFIED 排除 |
| `0x17a8760` | `0x17a875c` `80060011` `add w0, w20, #1` | 0x17a875c `add w0, w20, #1` → 0x17a8728 `add w20, w20, #0x200` | `ba6bdf255d9ce1d9f6bec9df2a9d7d5af03216a569f7bc3b83db6bbb27fbf94e` | VERIFIED 排除 |
| `0x17a87c0` | `0x17a87bc` `8002190b` `add w0, w20, w25` | 0x17a87bc `add w0, w20, w25` → 0x17a8728 `add w20, w20, #0x200` | `407e3bae1acb3fecb0e3f0897501c3e747b7b3bb05a699a10e1061f5ca62f942` | VERIFIED 排除 |
| `0x17a8d38` | `0x17a8d34` `60060051` `sub w0, w19, #1` | 0x17a8d34 `sub w0, w19, #1` → 0x17a8d2c `sub w19, w22, #0x5c` → 0x17a8cac `movk w22, #0x74, lsl #16` | `963899eb753f5e09f0117b03fa9e86bc33deb613300b3368bb1ca18843b5b1c3` | VERIFIED 排除 |
| `0x17a8dc0` | `0x17a8dbc` `c01e0011` `add w0, w22, #7` | 0x17a8dbc `add w0, w22, #7` → 0x17a8cac `movk w22, #0x74, lsl #16` | `639c2d87079ec9859854d23999cc047ad7955af0c00d07dea7b32c424f674dfe` | VERIFIED 排除 |
| `0x17a8f3c` | `0x17a8f38` `60060051` `sub w0, w19, #1` | 0x17a8f38 `sub w0, w19, #1` → 0x17a8f30 `sub w19, w25, #0x5c` → (边界) `CROSS_FUNCTION_PARAM_OR_NO_DEF` | `44e78d2e825a4d5021b32435416916adf04938329f2b588b3deb9a0f77ecf2be` | VERIFIED 排除 |
| `0x17ab540` | `0x17ab53c` `c01e0011` `add w0, w22, #7` | 0x17ab53c `add w0, w22, #7` → 0x17ab430 `movk w22, #0x74, lsl #16` | `35898e12277c0665f3d949b06d6651a6d476475fd53cb0cba5b0227a965502ed` | VERIFIED 排除 |
| `0x1803ba0` | `0x1803b9c` `6002000b` `add w0, w19, w0` | 0x1803b9c `add w0, w19, w0` → 0x1803b8c `mov w19, #0` | `7b3bef0c6119eed6e80c461f0984ff18eadde42677588636b25f6e757c4b7786` | UNTESTED |
| `0x1853568` | `0x1853564` `60060051` `sub w0, w19, #1` | 0x1853564 `sub w0, w19, #1` → 0x1853558 `mov w19, w26` → (边界) `CROSS_FUNCTION_PARAM_OR_NO_DEF` | `a742b3bdb4021368b584bdd3b781dcca2c8d29cd081b64e912347c6826a91818` | UNTESTED |
| `0x1853cf8` | `0x1853cf4` `0003000b` `add w0, w24, w0` | 0x1853cf4 `add w0, w24, w0` → 0x1853c6c `add w24, w27, w21` → 0x1853c58 `sub w27, w27, w0` | `893b8ddbcd264715852f8e226c5461419ff789c25ac013832071f401a161c8a0` | UNTESTED |
| `0x1853f04` | `0x1853f00` `2003000b` `add w0, w25, w0` | 0x1853f00 `add w0, w25, w0` → 0x1853eb4 `mov w25, w22` → (边界) `CROSS_FUNCTION_PARAM_OR_NO_DEF` | `c1fd0c642106a027691a3f4e04bc41779d81bcebdac565220672f2b7e32e8305` | UNTESTED |
| `0x185b7d8` | `0x185b7d4` `60e20051` `sub w0, w19, #0x38` | 0x185b7d4 `sub w0, w19, #0x38` → 0x185b7cc `mov w19, w24` → 0x185b794 `mov w24, w23` | `2bc51093dd0cbb5b693017c29050b46c8d595dd4d3e3faf35f46077f2bc40d01` | VERIFIED 排除 |

## 3. 14 处有界未证达入口逐条清单（UNTESTED）

以下入口的静态区间未能排除 `0x1fdd3/0x1fdd4`；**「有界未证达」≠「不可达」，亦不得写成「无写入」或「已写入」**。每窗精确 0x400 B，SHA256 对应 `[BL-0x300,BL+0x100]`。

| BL VA | `w0` 末写者（VA / 原始字节 / 指令） | 窗口 SHA256 | 等级 / 未决原因 |
|---|---|---|---|
| `0x1803ba0` | `0x1803b9c` `6002000b` `add w0, w19, w0` | `7b3bef0c6119eed6e80c461f0984ff18eadde42677588636b25f6e757c4b7786` | UNTESTED / 上界 0x7e0000 含两 id |
| `0x1853568` | `0x1853564` `60060051` `sub w0, w19, #1` | `a742b3bdb4021368b584bdd3b781dcca2c8d29cd081b64e912347c6826a91818` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853ccc` | `0x1853cc8` `60060011` `add w0, w19, #1` | `71b394f6dbd88381f41d777d44c7ab801b3291c5f7cfc929adab33e472b02511` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853cdc` | `0x1853cd8` `600a0011` `add w0, w19, #2` | `c677353e9ffc7e9aa5badd9dfd64c291558900e816fcb7dd13ae3e92a8884d76` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853cf8` | `0x1853cf4` `0003000b` `add w0, w24, w0` | `893b8ddbcd264715852f8e226c5461419ff789c25ac013832071f401a161c8a0` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853d08` | `0x1853d04` `0003000b` `add w0, w24, w0` | `0fb45e164911b68e678812e6b1a22347d7222a757ba3491e239369222e985750` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853d18` | `0x1853d14` `0003000b` `add w0, w24, w0` | `3585126f4b1cd417e22897ddb27e67d0ffd2ac217332d90efbdd8e8a245313a3` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853d28` | `0x1853d24` `0003000b` `add w0, w24, w0` | `5c08f12a48b0a5fbbf7e72dcddd625d691dc8204139d52c2ce27411f854b3b47` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853ed8` | `0x1853ed4` `60060011` `add w0, w19, #1` | `ef328816f30a865708ffd6220b8897498e58548dd056f3b45505d258579827c6` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853ee8` | `0x1853ee4` `600a0011` `add w0, w19, #2` | `d49af2cd6c7fb9e95fc96161d3b76031e40727d44b15435ac4a82f075787edd9` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853f04` | `0x1853f00` `2003000b` `add w0, w25, w0` | `c1fd0c642106a027691a3f4e04bc41779d81bcebdac565220672f2b7e32e8305` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853f14` | `0x1853f10` `2003000b` `add w0, w25, w0` | `c24a2eaf19988a670009f6d414d8365e763b86088dd77dd67d7ec76257c13867` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853f24` | `0x1853f20` `2003000b` `add w0, w25, w0` | `977f9c54235feac64953bc4af714637c4d586c32a208b074c3c707dea228c0b1` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |
| `0x1853f34` | `0x1853f30` `2003000b` `add w0, w25, w0` | `279104996bb56697a254cc595c0af87578c01b97535a556bf75107c6738aa308` | UNTESTED / 32-bit 表加载参与加法，模 2^32 不可界 |

## 4. 结论与证据分级

| 条目 | 结论 | 等级 |
|---|---|---|
| 回溯入口数 | **223**（OS `0x17baba4` 直接 BL 中 `w0` 末写者 `add` 204 + `sub` 19；每入口 0x400 B，223 窗 SHA256 互异） | **VERIFIED** |
| `w0` 静态可证上界 / 区间 | 209/223 入口下界 `>0x1fdd4`（A `[0x741000,0x743fff]`、B `[0x741f00,0x74f000]`、C `[0x723a00,0x74f000]`、D `[0x761c00,0x76249a]`）；E 可证上界 `0x7e0000` 但含两 id；F 32-bit 表加载不可界 | **VERIFIED（209）/ UNTESTED（14）** |
| 是否存在任一路径使 `w0=0x1fdd3` 或 `0x1fdd4` 到达 `0x17baba4` | **未发现静态可证路径**：209 处由静态区间排他；14 处**有界未证达（UNTESTED）**。故「静态已证达」= 否；「有界未证达」≠「不可达」，不得写成全机无写入 | **NOT VERIFIED / UNTESTED** |
| `0x1fdd3/4` 运行时写入是否 VERIFIED | **否（NOT VERIFIED）**；GET 读 VERIFIED（docs/283 §2），SET 写入无直接常量证据且 14 处动态路径未排除 | **NOT VERIFIED** |
| 持久化 / 菜单归属是否仍 NOT VERIFIED | **是（仍 NOT VERIFIED）**；`0x14535c4/0x14535ec` ID 上界 `0xd68` 结构性排他（docs/283 §3），docs/287 §3 有界未见 `0x27008000`→非易失同步链，低 VA 入口 UNTESTED；不得写成「无持久化」 | **NOT VERIFIED** |
| 「照片 LUT 两槽选择」业务命名 | 继续 **INFERENCE**（G1 静态线索，非已证事实） | **INFERENCE** |
| G4 状态 | 维持 **BLOCKED**；不输出补丁地址、不进入 G2/G3/G4、不给出真机动作 | **BLOCKED** |
| CONFLICT（与 docs/279、docs/283、docs/287） | **0 处** | **VERIFIED** |

**红线声明**：本轮未触真机、真实 SD 卡、固件 DAT 原件或刷写路径；未跑模拟器、未补丁、未打包、未提交 GitHub；全部结论限于 X-H2S v7.30 静态字节，不得写成真机可用或安全可刷。

## 5. 唯一下一步

在同等 `STATIC ONLY` / 低 CPU / ≤0x400 B 有界窗口内，对 §3 的 **14 处有界未证达入口**做源表值有界取证：核查 OS `0x1e18278+(x<<6)` 表（E/F 组 32-bit 加载）在静态镜像内的取值范围与 `0x1803ba0` 路径 `[x20]`/`[x20+4]` 约束，尝试把 `[0x0,0x7e0000]` / `[0x0,0xffffffff]` 收敛到可排他区间；仍属 G1 静态线索，不输出补丁地址、不进 G2/G3/G4。

## 6. 复现脚本与输出

目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r23_lut_dyn/`：`r23a_dump.py` / `.out.txt`（`0x17a8300..0x17a8520` 首簇反汇编）、`r23b_survey.py`（223 入口 22 段分组普查）、`r23c_dump2.py`、`r23d_tails.py`、`r23e_inits.py`、`r23f_dump3.py`、`r23g_funcs.py`、`r23h_callers.py`、`r23i_disp.py`、`r23j_dump4.py`、`r23k_rest.py`、`r23l_rest2.py`、`r23m_paramfuncs.py`、`r23n_base8.py`（循环初值/出口/一跳调用方取证）、`r23_main.py` / `.out.txt` / `r23_entries.json`（223 入口逐条 0x400 B 原始字节、SHA256、定义链、区间与等级）、`r23_report.py` / `.out.txt`、`r23_shas.py`（证据切片 SHA 与窗内字面量核查）、`r23_doc.py`（本文生成）。固定解释器 `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。

