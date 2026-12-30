# 290 — T3 `w1` 索引写者有界别名闭包与越界判定（第23轮）

> 口径：**STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED**。仅离线字节读取与 Capstone 5.0.7 线性反汇编；不跑模拟器、不补丁/打包、不写 SD/触真机或原件、不提交或推送 GitHub、不改 `116/CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 旧文档。
> 证据分级：`VERIFIED` = 本轮落盘字节/反汇编可复查静态事实；`CONFLICT` = 与既有文档实质矛盾；`UNTESTED` = 需运行期/真机或未加载切片判定；`INFERENCE` = 静态指针链或业务归属推断。
> 承接：`docs/286_T3_DIRECTORY_TABLE_INTERSECTION_2026-12-30.md` §5 唯一下一步；勘误沿用 `docs/278` §4 的 `0x4c9d08 → 0x4c90d08`（`0x4c90000+0xd08`），并按 `docs/286` §2 订正 `w1` 为目录索引、`w2` 为事件键。

## 0. 结论摘要

1. **写者命中数（VERIFIED，有界）**：`0x4c90d08`（路 2 `w1`）**3 条**精确静态写者（`0x33f4bb4` 写 `0`、`0x33f4c98` 写 `1`、`0x33f4ca4` 写 `0`），值域 `w1∈{0,1}`；`0x4a5cce8`（路 1 `w1`）**0 条**精确写者、仅 1 条读 `0x33f6f38`（相邻 `0x4a5ccec` 有 1 条事件键写 `0x33f6f30` 与 3 条读）；`0x3adaf30/0x3adaf48/0x3adaf60/0x3adaf78` 四个元数据索引槽各 **0 条**精确写者。ADRP+ADD 后零偏移 `str`、寄存器基址传递和按址传递调用参数闭包中均未命中上述 6 个目标地址（223 条派生零偏移 `str`、7 处精确目标地址调用传参、0 处目标 `w1`/元数据地址传参）。
2. **`w1` 是否可能 >2（分层判定）**：路 2 `0x4c90d08` 在有界静态写者闭包内 **不可能 >2**（`{0,1}`，VERIFIED）；路 1 `0x4a5cce8` 有界闭包内 **0 写者**，BSS 零初始化候选 ⇒ 静态闭包内无 >2 的来源，但 BSS 位于 APP end 之外，运行期是否由未加载切片/指针运算写入属 **UNTESTED**，故「`w1` 绝不可能 >2」不能写成全局证明。结构风险明确：若路 1 `w1>2`，`0x3adaf10+w1*8` 即越过 `0x3adaf08/0x3adaf10` 两张有效表，落到 `0x3adaf18`（`0x19` 小整数）、`0x3adaf20`（代码指针）、`0x3adaf28`（`→0x3adaf30` 元数据数组指针）等非表项。
3. **docs/286 NO 结论**：**未推翻**，仍成立（有界静态 VERIFIED；运行期 `w1`/BSS 值 UNTESTED）。两套派发器 `0x32a0b70` 与 `0x33f4e14` 共享任一表/键 = NO；四个元数据数组索引域与 `w1` 的 BSS 写者闭包不交会。`P=P2` 与 AF/追焦业务归属继续 **INFERENCE**，不升级、不给补丁地址或真机动作。
4. **CONFLICT**：本轮 **0 条**；与 docs/286、docs/278（含勘误）无实质矛盾。

## 1. 输入、工具与扫描上限（VERIFIED）

- APP：`E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，APP_BASE `0x2CCA000`，14,843,904 B（end `0x3AF2000`），SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- OS（涉及性核查）：`E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`，OS_BASE `0x1421000`，12,015,376 B，SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`。
- 工具链：`C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7；脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r23_t3_writers/` 下 `s0_scan.py`、`s1_alias_closure.py`、`s2_callers.py`、`s3_closure_strict.py`、`s4_os_bounded.py`、`s5_zero_off_inventory.py`、`s6_slices.py` 及对应 `*.out.txt`。
- **扫描上限（有界，非无界 CFG）**：
  - 全 APP 4 B 对齐 ADRP 单遍扫描（3,710,976 位置，opcode 掩码 `(raw[3]&0x9F)==0x90`，覆盖 immlo=0/1 两类 ADRP），页候选仅 `{0x4a5c000, 0x4c90000, 0x3ada000}` ⇒ **1095 个 ADRP 锚点**；每锚点向前线性符号跟踪 **≤0x400 B**（合计 `0x111c00` = 1,121,280 B）。符号跟踪含 `adrp`、`adr`、`mov`、`add/sub #imm`、`orr xzr`、寄存器复制、ADRP+ADD 后零偏移 `str`、派生基址 `ldr/str/stp` 有效地址；在 `bl/blr` 清除 caller-saved `x0..x18`、在 `ret` 清空状态，避免跨函数假传播。
  - 全 APP 8 B 对齐 qword 字面量单遍扫描（1,855,488 位置），目标为 16 个索引/目录/元数据地址。
  - 全 APP 4 B 对齐 `BL/B` 直接调用点单遍扫描（仅精确目标函数 `0x33f7c78/0x33f7c64/0x33f46e8/0x33f4c18/0x33f4c90/0x33f4ca0/0x33f4b8c/0x33f6f1c/0x33f4bb0/0x33f4e14/0x33f4b74`）。
  - OS 切片同样单遍 4 B ADRP + 8 B qword 字面量扫描；BSS 目标 `0x4a5cce8`/`0x4c90d08` 位于 APP end 之外，落盘无字节。
  - 未建全局 CFG、未求值 BSS 运行期值、未追 `BLR`/`BR` 动态目标、未加载 LAZY/PARAM 切片；**有界 0 命中 ≠ 不存在写者**。

## 2. `0x4a5cce8` 与 `0x4c90d08` 别名/写者闭包（VERIFIED）

### 2.1 `0x4c90d08` — 路 2 `w1` 索引（3 条写者，值域 `{0,1}`）

| 写者地址 | 字节 | 反汇编 | 写入值 | 入口窗口 ≤0x400 B 与 SHA256 |
|---|---|---|---|---|
| `0x33f4bb4` | `1f080db9` | `str wzr, [x0, #0xd08]`（`x0=0x4c90000`） | `0` | `[0x33f4bb0,0x33f4c18)` 0x68 B，`d0702d3b85c167fc013aa08013814b61c5461832d0fc1beddb7ed23d4e031159`；4 B 切片 `[0x33f4bb0,0x33f4bb8)` SHA `0bd2ba938e7a1bf865c6795c118060f41507e2159a14fe34811a58c921d06150` |
| `0x33f4c98` | `01080db9` | `mov w1,#1`（`0x33f4c94`）+ `str w1, [x0, #0xd08]` | `1` | `[0x33f4c90,0x33f4ca8)` 0x18 B，`2bdda5c09dd06b01405273d595848a6a1070fd270b12d975e9ac9d5a8db3126f`；12 B 切片 SHA `d8c37d300c9cab74e5a561abe75734e8bbabf190fd0baf97e5bd5cc58174673f` |
| `0x33f4ca4` | `1f080db9` | `str wzr, [x0, #0xd08]` | `0` | 同上；8 B 切片 `[0x33f4ca0,0x33f4ca8)` SHA `0bd2ba938e7a1bf865c6795c118060f41507e2159a14fe34811a58c921d06150` |

- 读链与目录基：`0x33f4bd4 adrp x20,#0x4c90000` + `0x33f4bd8 add x20,x20,#0xd08`（**寄存器基址传递**，唯一精确 ADRP+ADD 物化）；`0x33f4c00 str w2,[x20,#4]` 写事件键 `0x4c90d0c`；`0x33f4c08 ldr w1,[x20]` 以零偏移读 `w1`；`0x33f4bdc adrp x21,#0x3ada000` + `0x33f4be0 add x21,x21,#0xf00`（`x0=0x3adaf00`）；`0x33f4c10 bl 0x33f4e14`。窗口 `[0x33f4bb0,0x33f4c18)` 逐条反汇编见 `s6_slices.out.txt` W1。
- 包装调用者：`0x33f4cc8 bl 0x33f4c90`（置 1）、`0x33f4cdc bl 0x33f4ca0`（置 0），均由直接 BL 枚举确认；`0x33f4bb0` 在 `0x33f4b8c` 尾部清零后进入消息循环。
- 邻槽负结果：`0x33a9bfc 20180db9 str w0,[x1,#0xd18]`（`0x33a9bf4 adrp x1,#0x4c90000` + `0x33a9bf8 add x21,x1,#0xd18`）写 **`0x4c90d18`**，与 `0x4c90d08` 相差 `0x10`，不重叠 4 B 索引槽；窗口 `[0x33a9bf4,0x33a9c0c)` 0x18 B SHA `db4779fb91833b9ee459d016b24a99843925d84f55bbc398cbb46bd80e5d723d`。

### 2.2 `0x4a5cce8` — 路 1 `w1` 索引（0 条写者，仅 1 条读）

- 唯一物化/读取链 `[0x33f6f1c,0x33f6f50)` 0x34 B SHA `4d9fbab67eafc1facac9f89e34c448f2358c4a36ab8d98ec3a4b40776f2d0ad2`：`0x33f6f28 adrp x0,#0x4a5c000` + `0x33f6f2c add x3,x0,#0xce8`（**ADRP+ADD 零偏移基址**，`x3=0x4a5cce8`）；`0x33f6f30 str w2,[x3,#4]` 写 **相邻 `0x4a5ccec`**（事件键），**未写 `[x3]`**；`0x33f6f34 mov x3,x1` 传递另一参数；`0x33f6f38 ldr w1,[x0,#0xce8]` 读 `w1`；`0x33f6f3c adrp x0,#0x3ada000` + `0x33f6f40 add x0,x0,#0xf10`（`x0=0x3adaf10`）；`0x33f6f44 bl 0x33f4e14`。20 B 切片 `[0x33f6f28,0x33f6f3c)` SHA `4db20934cdf070a031efe8cb9a925587d6953686fe196652996f4b62400799cb`；4 B 读切片 `[0x33f6f38,0x33f6f3c)` SHA `0d57a549175500bc4233eee4d9dcee752dd879bf100b5d0408486f6a976b5cba`。
- `0x4a5ccec` 的另 2 处读：`0x33f552c..0x33f5538`（`0x33f5530 ldr w2,[x0,#0xcec]`，0x10 B SHA `c3ccbdae3b31f35f5136689732d907553f65f2a7f532b06973d27ad146fe3ce6`）与 `0x33f6c0c..0x33f6c18`（`0x33f6c10`，0xc B SHA `8c67ac991e5a768060ba109a23792b576b0d42711d60b30eb6d032f6dfb47f76`）；两处随后均为 `mov w1,#4`，与 `w1` 索引无关。
- `0x4a5cce8` 全 APP 8 B 对齐 qword 字面量 **0 命中**，无其它 ADRP+ADD 精确物化、无寄存基址零偏移 `str`、无精确目标传参调用点 ⇒ **BSS 零初始化候选（UNTESTED 运行期）**。

### 2.3 零偏移 `str`、寄存器基址传递与 OS 切片（VERIFIED）

- 在 1095 个 ADRP 锚点各 +0x400 B 窗口内，共枚举 **223 条**非变址派生零偏移 `str/stp`（`[xN]` / `[xN,#0]`，`s5_zero_off_inventory.out.txt`），**命中上述 6 个目标地址 0 条**；精确 TARGET 内存访问去重统计：5 条 STORE、4 条 LOAD（全在 `0x4c90d08/0x4c90d0c/0x4a5cce8/0x4a5ccec`，均为 §2.1/§2.2 列举项），`NEAR_TARGET_STORES` 仅 `0x33a9bfc` 一条。
- 精确目标地址调用传参（x0..x7）：**7 处** = `0x33f4c10 → 0x33f4e14` 传 `x0=0x3adaf00`（3 个锚点去重）、`0x33f6f44 → 0x33f4e14` 传 `x0=0x3adaf10`（3 个锚点去重）、`0x33f7c6c → 0x185d974` 传 `x0=0x3adaf18`（1 处，OS 侧写入 UNTESTED）；**0 处**传 `0x4a5cce8`/`0x4c90d08`/`0x3adaf30/48/60/78`。
- OS 切片 `s4_os_bounded.out.txt`：ADRP 页 `0x4a5c000/0x4c90000/0x3ada000` 命中 **0**，16 个目标 qword 字面量命中 **0** ⇒ OS 未直接引用这些 APP BSS/目录地址（OS 经指针参数写 BSS 属未展开的 UNTESTED 路径）。

## 3. `0x3adaf30/48/60/78` 四组元数据数组写者与 `w1` 交会（VERIFIED）

目录窗口 `[0x3adaf00,0x3adaf80)` 0x80 B SHA `74c560415ee262cad4e175bfed426b76a0bafeab0283f6a2ff7a826fbb327230`（逐 qword 字节见 `s6_slices.out.txt` W9）：`0x3adaf18=0x19`；`0x3adaf28→0x3adaf30`、`0x3adaf40→0x3adaf48`、`0x3adaf58→0x3adaf60`、`0x3adaf70→0x3adaf78`；四个元数据索引槽落盘值依次为 `1/0/0/0`，其后各跟代码指针 `0x33f7af4/0x33f7bb0/0x33f7a10/…` 与下一组指针。全 APP 8 B 对齐字面量扫描中，`0x3adaf30/48/60/78` 仅各出现 1 次，且都在目录自身 `0x3adaf28/40/58/70`（`0x3adaf40/58/70` 不作为独立 qword 字面量出现于别处）。

- **写者**：`0x3adaf30`、`0x3adaf48`、`0x3adaf60`、`0x3adaf78` 在有界闭包内各 **0 条** STORE，0 条派生零偏移 `str`，0 处按址传参；`0x3adaf48` 连 LOAD 也 0 条。相关只读/借传证据：
  - `0x33f46e8` 拷贝函数窗口 `[0x33f46d4,0x33f47e0)` 0x10c B SHA `77b28ec1b4d97a6ca033bc2ac405366263566dbb5ec43a2003aa730de6d500c9`：`0x33f4754 ldr x0,[x20,#0x48]`（读 `0x3adaf30`）、`0x33f476c ldr x0,[x20,#0x78]`（读 `0x3adaf60`）、`0x33f4774 ldr x0,[x20,#0x90]`（读 `0x3adaf78`），随后 `str x0,[x19,#imm]` 的 `x19=0x45c4780`，**写往另一结构而非元数据数组**；其 4 个直接 BL 调用点 `0x33eed64/0x33eeddc/0x33eedfc/0x33efc38` 均传 `x0=0x45c0500` 区域指针（`s2_callers.out.txt`）。
  - `0x33f7c64 adrp x0,#0x3ada000` + `0x33f7c68 add x0,x0,#0xf18`（`=0x3adaf18`）+ `0x33f7c6c bl 0x185d974`：仅传 `META0_index` 指针给 OS，`0x185d974` 侧写入 **UNTESTED**；窗口 `[0x33f7c64,0x33f7cac)` 0x48 B SHA `27bfa9ba14889dbab4b43389a93c02a84f1cd55aaca117760db0b88b72940ddc`。
  - `0x33f7c78` 含 `0x33f7c98 str w0,[x19]` 零偏移写 `0/1`，但其**唯一**直接调用点 `0x33f7cd0` 传 `x0=sp,#0x2c`（`[0x33f7cb0,0x33f7cf8)` 0x48 B SHA `9ab31ca3e7c0ff705ba855997b5d486823cbc6e9629b125fd87156a5dd51ffb1`），故该写落栈槽，**不是**元数据写者；宽松传播造成的 `0x3adaf18` 假命中已在严格闭包（`bl` 清 caller-saved、`ret` 清空）中排除。
- **与 `w1` 索引域交会**：`w1` 来自 BSS `0x4a5cce8`/`0x4c90d08`，静态写值域仅 `{0,1}` + 零初始化候选；四个元数据索引槽不在该写者闭包的地址集/传参集内 ⇒ **不交会（VERIFIED，有界）**。数值上 `0x3adaf30=1` 与 `w1=1` 相同，但属不同存储单元与不同语义域，不构成共享键。
- **结构越界提示（非写者证据）**：派发器 `0x33f4e14..0x33f4e84`（0x70 B SHA `eb0b5ff8e0c6040922941362681aa652393546cea210590615ad91957f3ea175`）在 `0x33f4e18 ldr x0,[x0,w1,uxtw #3]` 处无显式上界检查。故若路 1 `w1>2`，目录 `0x3adaf10` 之后会依次触达 `0x3adaf18`（`0x19` 小整数）、`0x3adaf20`（`0x33f7a48` 代码指针）、`0x3adaf28`（`→0x3adaf30` 元数据数组指针），脱离两张有效 16 B 记录表；`w1=5` 时 `0x3adaf28` 会被当作 16 B 记录表首项（首键 `1`、handler `0x33f7af4`，非 `0x170` 终止）。

## 4. 最终判定与证据分布

| 判定项 | 结论 | 级别 |
|---|---|---|
| `0x4c90d08` 静态写者 3 条、值域 `{0,1}`，路 2 有界闭包内 `w1≤1` | 是 | VERIFIED |
| `0x4a5cce8` 静态写者 0 条（仅读 `0x33f6f38`）；BSS 零初始化候选 | 有界负结果 | VERIFIED（**不得表述为「不存在写者」**） |
| 四个元数据数组索引槽 `0x3adaf30/48/60/78` 写者各 0 条、与 `w1` 域不交会 | 是 | VERIFIED（有界） |
| `w1` 是否可能 >2 从而越出 `0x3adaf08/0x3adaf10` 两张有效表 | 路 2：不可能（有界）；路 1：有界闭包内无来源，运行期全局不可证 | VERIFIED（路 2）/ **UNTESTED**（路 1 与运行期 BSS） |
| docs/286「两套派发器共享任一表/键 = NO」是否仍成立 | 仍成立，未推翻 | VERIFIED（有界）；运行期 BSS 值 UNTESTED |
| `P=P2`、AF/追焦业务归属 | 不升级、不证 | INFERENCE |
| 与 docs/286 / docs/278（勘误后）矛盾 | 0 条 | VERIFIED（CONFLICT 0） |

- 证据分布：逐条判定 7 行 ⇒ `VERIFIED` 5 行、`UNTESTED` 1 行（路 1 运行期 `w1` 与 OS `0x185d974` 侧写入）、`INFERENCE` 1 行（`P=P2`/AF 归属）；`CONFLICT` 0 行。

## 5. 唯一下一步（STATIC ONLY，有界）

若需把路 1 `0x4a5cce8` 的「有界 0 写者」升级为更强结论，仅对**未加载切片**做有界补扫：LAZY（`stream-00f20274_lazy.bin`，SHA `835c88113270f440d1b3cc628930eb37169fb17f1b0070c6cb65633337909575`）与 PARAM（`stream-024a0274_param.bin`，SHA `a109cbfecb5e1601678df8e6c1b9724bf21a7da22d010006548767d11b1d39cb`）中 `0x4a5c000/0x4c90000/0x3ada000` 页 ADRP 与 `0x4a5cce8/0x4c90d08/0x3adaf30/48/60/78` qword 字面量；以及 OS `0x185d974` 入口 ≤0x400 B 窗口对 `x0=0x3adaf18` 的写/传参行为。在此之前继续冻结 `P=P2` 升级、补丁与真机动作。

## 6. 本轮产物

- 本文：`E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/290_T3_INDEX_WRITER_CLOSURE_2026-12-30.md`（UTF-8 无 BOM / LF）。
- 脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r23_t3_writers/` 下 `s0_scan.py`..`s6_slices.py` 与对应 `*.out.txt`。未追加 116，未改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 旧文档，未提交 GitHub。
