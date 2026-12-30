# 295 — OS BSS 登记表 `0x28ad9e0` 有界读者/写者闭包（STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）

- 日期：2026-12-30；范围：`docs/292_T3_LAZY_OS_BOUNDARY_2026-12-30.md` §唯一下一步的有界静态跟进。
- 约束：低 CPU、禁止全镜像无界 CFG；不跑模拟器、不补丁/打包/写 SD/触真机或原件、不提交或推送 GitHub、不追加 116、不改 PROJECT_STATE.md/旧文档；**不给出补丁地址或真机动作**。
- 基线 OS：base `0x1421000`、`stream-00300274_os.bin` 12,015,376 B、SHA256 `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`；APP：base `0x2cca000`、`stream-00840274_app.bin` 14,843,904 B、SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- 前置证据窗口：`0x185d974` 窗口 SHA256 `c263d72dc9c568f480355ea7fa48f0e364e9509a42e763cb9f2553ee66fdd141`（1024 B）；`0x17b52ac` 窗口 SHA256 `3c4c0e0e8a8cd1871f1d5bc5545be41ea36a3494fe8359c74b6cc30dd54f7378`（512 B）。
- 工具链：`C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7；脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r24_os_bss/`。
- 所有产物 UTF-8 无 BOM / LF；结论标签 VERIFIED / CONFLICT / UNTESTED；**有界 0 命中 ≠ 不存在**。

## §1 表基址 `0x28ad9e0` 的精确页 ADRP 引用检索（VERIFIED）

方法：按 ARM64 4 B 对齐 `ADRP` 掩码 `(w & 0x9f000000) == 0x90000000`（不得约束低 5 位 Rd；ADR 的 bit31=0），页目标严格等于 `0x28ad000` 或 `0x28ae000`，排除 mod-2MiB 别名；字面量按 8 B qword 精确匹配。命中点切片统一 `[va-0x100, va+0x300)`（1024 B，≤0x400 B），逐条记录 SHA256。

| 项 | OS | APP |
|---|---:|---:|
| ADRP 指令总数 | 112,873 | 126,612 |
| 精确页命中（0x28ad000 / 0x28ae000） | **295**（122 / 173） | **15**（0 / 15） |
| 精确物化 `0x28ad9e0`（ADRP+ADD `#0x9e0`） | **15** | **0** |
| 直接 `[xN, #0x9e0]` 访问（ADRP 到 `0x28ad000`） | **6** | **0** |
| 指向 `0x28ad9e0`/`0x28ad000`/`0x28ad9e8/9ec/9f0`/`0x28ae000` 的 8 B qword 字面量 | 0 | 0 |
| 合计精确表基址 ADRP 引用 | **21** | **0** |

APP 的 15 个精确页命中全部物化 `0x28aeb90..0x28aeb9c`（页 `0x28ae000` 内的另一对象），与 `0x28ad9e0` 无关；OS 的 295 个精确页命中中 21 个以 `0x28ad9e0` 为目标，其余为邻页/同页其他偏移（`0x28ada88` 并行计数数组、`0x28ada80` 等）。

### §1.1 15 条 ADRP+ADD 精确物化 `0x28ad9e0`（OS，VERIFIED）

索引计算：`ADRP xD, #0x28ad000` → `ADD xD, xD, #0x9e0` → `0x28ad000 + 0x9e0 = 0x28ad9e0`；后续槽位索引为 `T + i*0x10`（`i<0xa`，即 `0x28ad9e0..0x28ada70`）。逐条原始字节与 ≤0x400 B 切片 SHA256：

| VA | ADRP 原始字节 | Rd | 物化 ADD（VA / 指令） | ≤0x400 B 切片 `[va-0x100, va+0x300)` SHA256 | 读写属性（≤0x400 B 内） |
|---|---|---|---|---|---|
| `0x17b5124` | `d5870090` | x21 | `0x17b5128 add x21,x21,#0x9e0` | `3a2988cfcfc7d391167a3a4efe666657219c297feb52696db251c290ab67ce30` | R：`0x17b51d4 ldr w2,[x21,#8]`（槽0 `+0x8`）；无经 `+0x10` 写 |
| `0x17b52c0` | `c0870090` | x0 | `0x17b52e4/0x17b532c/0x17b5370/0x17b539c/0x17b53bc` | `98d493f12b8a868799019c21767365600af7515641e114de17f927fcbe2f1f2c` | R/W 登记写者：槽 `+0x8`/`+0xc`/`+0x10`；头 `+0x0` R/W |
| `0x17b52e0` | `c2870090` | x2 | `0x17b52e4 add x2,x2,#0x9e0` | `5d09b470adc834a678c72a3f11d8b96e9c8d8b4323f24d348b3780204b077596` | R：`0x17b52ec ldr w3,[x2,#8]`；后接登记写 |
| `0x17b5328` | `c3870090` | x3 | `0x17b532c add x3,x3,#0x9e0` | `afe5a36ac19b16f77a6896e0c5e85d2857c0984a71b2cd543a5a3e3dfabaa465` | R/W 登记写者（同 `0x17b52ac` 体） |
| `0x17b5350` | `c2870090` | x2 | `0x17b5370 add x1,x0,#0x9e0` | `4fd2393d21ae50e8c5a24d77ae3594e186dc81fd9cf584604706ab6193adcbfc` | R/W 登记写者（同 `0x17b52ac` 体） |
| `0x17b536c` | `c0870090` | x0 | `0x17b5370 add x1,x0,#0x9e0` | `21ad31deca796ae1d54c09ba587aee7936dd09b5c8135948f57b3101cd0e795d` | R/W 登记写者（同 `0x17b52ac` 体） |
| `0x17b5398` | `c1870090` | x1 | `0x17b539c add x1,x1,#0x9e0` | `340d2a0041ced684967f0df36995ac6906b3059befeaef13e604a89362947268` | R/W 登记写者（同 `0x17b52ac` 体） |
| `0x17b53b8` | `c1870090` | x1 | `0x17b53bc add x0,x1,#0x9e0` | `41236c78b663d41fecbd5e4a647288ef1482517dbfc3df08ca122ab07e67a06b` | R/W 登记写者（同 `0x17b52ac` 体） |
| `0x17b5404` | `c1870090` | x1 | `0x17b5408 add x1,x1,#0x9e0` | `33b386d843aed62e1b267d5ae970170773d95c349694d4a5d0b7a45aa3b9765e` | R/W 清理者 `0x17b5460` 入口页计算 |
| `0x17b54cc` | `c4870090` | x4 | `0x17b54d0 add x19,x4,#0x9e0` | `96df7ba7c6932df0902087f6a693e45a503e5aefbb9e5f01a967e4deec1882f4` | R/W：`0x17b54fc ldr w3,[x1,#8]` + 清 `+0x8`/头状态 |
| `0x17b54e0` | `c2870090` | x2 | `0x17b5574 add x1,x1,#0x9e0` | `b4a52700fa61c1cb4b2a77a3e92ec58e6ba3db6831075c440ac25737830b961e` | R/W 清理者 `0x17b5460` 尾部 |
| `0x17b551c` | `c0870090` | x0 | `0x17b5574 add x1,x1,#0x9e0` | `95b2f93895100504ecdd83efc22458950f730c7bb3f1a839fb620c2be4cdd9dc` | R/W 清理者 `0x17b5460` 尾部 |
| `0x17b5530` | `c0870090` | x0 | `0x17b5574 add x1,x1,#0x9e0` | `31f3dec5fe5145bc31724989b5e5ac301732101cca429266f44af3f358d183d5` | R/W 清理者 `0x17b5460` 尾部 -> getter |
| `0x17b5554` | `c2870090` | x2 | `0x17b5574 add x1,x1,#0x9e0` | `c842f112d9b1bf47eea606e4e6a38cdd2f9778f962a796586f2063c8ee5515c4` | R：getter `0x17b5540` 读 `+0x10` |
| `0x17b5570` | `c1870090` | x1 | `0x17b5574 add x1,x1,#0x9e0` | `92c6b1663e6b4482474cb6b73057a78f703bee849b67b851b1b35a57e2c86b28` | R：getter `0x17b557c ldr x0,[x0,#0x10]` |

### §1.2 6 条直接 `[xN, #0x9e0]` 访问（OS，VERIFIED）

索引计算：`ADRP xD, #0x28ad000`（页基 `0x28ad000`，非 2MiB 别名）后直接用 12 位无符号立即数 `#0x9e0` 偏移 → `0x28ad9e0`（表头 `+0x0` 状态字）。

| ADRP VA | 原始字节 | Rd | 访问 VA / 原始字节与指令 | R/W | ≤0x400 B 切片 `[va-0x100, va+0x300)` SHA256 |
|---|---|---|---|---|---|
| `0x17b50fc` | `c0870090` | x0 | `0x0x17b5100` `00e049b9 ldr w0, [x0, #0x9e0]` | R | `480e27f04d84aa73b56a4eac6c415a96a1572bbbf18a4b955e2ad60feb0c37c3` |
| `0x17b5218` | `c0870090` | x0 | `0x0x17b521c` `00e049b9 ldr w0, [x0, #0x9e0]` | R | `ae526346bbb511ce97ef86ee27002734afac6addc2a111f7b99f1f55f10221cc` |
| `0x17b522c` | `c0870090` | x0 | `0x0x17b5234` `01e009b9 str w1, [x0, #0x9e0] (w1=1)` | W | `490b5af2bd4f9e619a31315385763b983e031ba6b0cb238e49c40e24388a4dcd` |
| `0x17b5264` | `c1870090` | x1 | `0x0x17b526c` `22e009b9 str w2, [x1, #0x9e0] (w2=1)` | W | `d6b6582a121e939e2a83dbe26ff983696555e11705990fd35a0ecd90241e451c` |
| `0x17b5284` | `c0870090` | x0 | `0x0x17b5288` `00e049b9 ldr w0, [x0, #0x9e0]` | R | `6a3154918a9e8a5bc968c99e0199fe04cee8146a8cbf0dd7147d224bbd8473cf` |
| `0x17b542c` | `c0870090` | x0 | `0x0x17b5434` `01e009b9 str w1, [x0, #0x9e0] (w1=2)` | W | `8ecec0e6eb91885224cc0756175ff3a0c461e6c31207b0de6ea15fa48c764bdd` |

## §2 有界读者/写者闭包（VERIFIED，仅限 ≤0x400 B 命中切片）

核心闭包区 `[0x17b50fc, 0x17b5820)`（1828 B，SHA256 `7a95bb0b700fb5b25e2973101f726cebf6ed8157d39c8eb224b35cde142ef14e`，457 条指令）。所有 21 条精确表基址引用均落在此区；去重后表内 `[0x28ad9e0, 0x28ada70)` 的 MEM 访问共 **23** 条，全部在 `[0x17b50fc, 0x17b557c)`、全部属 OS。表布局：`+0x0` 头状态（0/1/2），10 槽 ×16 B（`+0x8` 占用、`+0xc` 初值/计值、`+0x10` APP `0x3adaf18` 指针）；并行计数数组 `0x28ada88`（`+0xa8` 相对 `0x28ad9e0`）。

| 闭包入口 | 触发/路由 | 表内读 | 表内写 | 结论 |
|---|---|---|---|---|
| `0x17b50fc`（守卫 `[0x28ad9e0]==2`）→ `0x17b5110` | 逐槽 `x20 = 0x28ad9e0 + i*0x10`（`i<0xa`） | `0x17b519c ldr w0,[x20,#8]`；`0x17b51a8 ldr w0,[x20,#0xc]`；`0x17b51d4 ldr w2,[x21,#8]`；`0x17b5144 ldr x0,[x19,#0x10]`；`0x17b5148 ldr x0,[x0,#0x10]`；`0x17b5154 ldr w0,[x0]` | `0x17b51b0 str w0,[x20,#0xc]`（`w0-1`）；`0x17b5184 str wzr,[x19,#8]`；`0x17b5150 str x0,[x19,#0x10]`（推进登记表自身指针）；`0x17b5158 str w0,[x19,#0xc]`（拷节点首 u32 入登记表） | 仅递减/占用清零/推进指针；**无 `str` 经 `+0x10` 指针写 `[0x3adaf18]`**（VERIFIED）；`0x17b516c blr x0` 间接析构目标 UNTESTED |
| `0x17b52ac`（登记写者） | `x21=x0`（`0x3adaf18`）、`x22=x1`（输出指针）；有界直接 BL 调用者 32 条 OS（含 `0x185d9b0` 薄封装 `0x185d9a8`）、0 条 APP | `0x17b5100/0x17b521c/0x17b5288` 头状态；`0x17b52ec ldr w3,[x2,#8]`；`0x17b537c ldr w2,[x2,#0xa8]`；`0x17b538c ldr w2,[x21]`（读 `[0x3adaf18]`，磁盘值 `0x19`） | `0x17b5234/0x17b526c/0x17b5434` 头；`0x17b5338 str w0,[x2,#8]`（2）；`0x17b5388 str x21,[x0,#0x10]`（写 `0x3adaf18` 指针入登记表）；`0x17b53a4 str w2,[x0,#0xc]` / `0x17b5414 str w1,[x0,#0xc]`；`0x17b53cc str w0,[x19,#8]`（1） | 登记表中 `+0x10` 只被**写入** APP 指针；对 `[0x3adaf18]` 只 `ldr` 不 `str`（VERIFIED） |
| `0x17b5460`（清理者） | 直接 BL 调用者 3 条 OS（`0x173142c`、`0x17319bc`、`0x185d9e0`） | `0x17b54fc ldr w3,[x1,#8]`（逐槽占用计数） | `0x17b54dc str wzr,[x1,#8]`（`ubfiz x1,x0,#4,#0x20; add x1,x19,x1`）；头状态 `0x17b5538` / `0x17b551c` 读、`0x17b5434` 写 | 无 `+0x10` 解引用、无 APP 写（VERIFIED） |
| `0x17b5540`（指针 getter） | OS/APP 有界直接 BL 调用者 **0** | `0x17b557c ldr x0,[x0,#0x10]` | `0x17b5580 str x0,[x20]`（写调用方给出的输出指针） | 仅把 `+0x10` 指针复制到 `x20`；`x20` 具体来源 UNTESTED，未在 OS/APP 静态命中 `0x3adaf18` 或 `0x4c90d08`/`0x4a5cce8` |

补充：OS 薄封装 `0x185d9a8`（`bl 0x17b52ac`）与 `0x185d9d8`（`bl 0x17b5460`）原样转发 `x0/x1`，与 docs/292 `0x185d974` 证据窗口相邻但独立。

## §3 一跳调用/寄存器流与 ≤0x400 B 污染追踪

1. **`+0xc` 值传播（VERIFIED = 0 外泄）**：核心区内唯一 `+0xc` 检出读取 `0x17b51a8 ldr w0,[x20,#0xc]`（槽 `+0xc`），≤0x400 B 前向污染 `[0x17b51a8,0x17b55a8)`（SHA256 `ca8a95bc8f3063d6303b2d578b5b119ce92d35f86df498eee879133791b3d35d`）仅命中 1 条受污染存储：`0x17b51b0 str w0,[x20,#0xc]`（`sub w0,w0,#1` 后写回登记表自身 `+0xc`）。**无** `str`/`bl` 将 `+0xc` 值传入 `0x4c90d08` 或 `0x4a5cce8`，亦无 `w1` 参数化传递证据（VERIFIED on bounded window）。
2. **`+0x10` 指针写 `[0x3adaf18]`（VERIFIED = 0 检出）**：三条 `+0x10` 加载的 ≤0x400 B 污染追踪：
   - `0x17b5144 ldr x0,[x19,#0x10]`（登记槽 `+0x10`）窗口 `[0x17b5144,0x17b5544)` SHA256 `fd046a646c80cdc27313cd27449f7bd9db51d28dc5d6b7805414a28e764edde9`：污染存储/调用事件 **0**；后续 `0x17b5148 ldr x0,[x0,#0x10]` 窗口 `[0x17b5148,0x17b5548)` SHA256 `c9d493f18c2d7228e5a1f89b591667575bbe355fb11307ec3434e62b5e8c587d`：事件 **0**；随后仅 `0x17b5150 str x0,[x19,#0x10]`（写登记表自身）、`0x17b5154 ldr w0,[x0]`（读节点首字）、`0x17b5158 str w0,[x19,#0xc]`（写登记表 `+0xc`）、`0x17b5164 ldr x0,[x0,#8]`、`0x17b516c blr x0`。
   - `0x17b557c ldr x0,[x0,#0x10]`（getter）窗口 `[0x17b557c,0x17b597c)` SHA256 `e4ba1f651bf177a0c2a35d095966287fd7bd47cbeb90e58b9261e611cfdbf0aa`：仅 1 条 `0x17b5580 str x0,[x20]`（`data_taint=True`），写调用方输出槽而非 `[0x3adaf18]`。
   - 全核心区 23 条表内 MEM 操作中，唯一指向 `[0x3adaf18]` 的访问是 `0x17b538c ldr w2,[x21]`（**读**）；无直接 `str` 到 `0x3adaf18`/`0x4c90d08`/`0x4a5cce8`（VERIFIED）。
3. **OS 侧目标页负向检查（VERIFIED on bounded scan）**：OS 全镜像精确页 ADRP 与 8 B qword 字面量对 `0x3ad0000`、`0x4c90000`、`0x4a5c000`、`0x32a0000`、`0x33f4000`：精确页 ADRP 全为 **0**；qword 字面量仅 `0x1de2b70` 命中 `0x32a0000` 页（非 APP BSS）。故 OS 无直接物化路 1/路 2 `w1` 槽或 `0x3adaf18` 的静态引用。
4. **一跳调用者清单（VERIFIED）**：OS/APP 中对闭包函数 `0x17b50fc`/`0x17b5110`/`0x17b5218`/`0x17b523c`/`0x17b527c`/`0x17b52ac`/`0x17b5460`/`0x17b5540`/`0x17b578c`/`0x17b57fc` 的直接 BL 共 **40** 条（OS 40，APP 0）；`0x17b5540` 与 `0x17b5110` 有界直接 BL 调用者均 **0**。40 条调用点的 ≤0x400 B 反向窗口内 x0..x3 无法静态定值（窗口起点位于函数中部且 `bl` 破坏 caller-saved 寄存器），故调用方实参归属 UNTESTED。
5. **未覆盖边界（UNTESTED）**：`0x17b516c blr x0` 的间接析构目标、`0x17b5540` 的 `x20` 来源、以及经函数指针/跨分区（LAZY/PARAM/APP）的二跳以上传播均不在本轮有界闭包内；有界 0 命中≠不存在。

## §4 判定汇总

| 命题 | 判定 | 依据与边界 |
|---|---|---|
| OS 静态持有 `0x28ad9e0` 精确表基址引用 | **VERIFIED** | OS 21 条（15 ADRP+ADD、6 直接 `[x,#0x9e0]`），APP 0 条 |
| OS 经 `+0x10` 指针 `str` 写 `[0x3adaf18]` | **VERIFIED = 有界 0 命中** | 23 条表内 MEM + 3 条 `+0x10` 加载 ≤0x400 B 追踪；仅 `0x17b5388` 写指针入表、`0x17b538c` 读 `[0x3adaf18]` |
| OS 把 `+0xc` 值传播到 `0x4c90d08` / `0x4a5cce8` 的 `w1` | **VERIFIED = 有界 0 命中** | `0x17b51a8` ≤0x400 B 唯一污染存储 `0x17b51b0` 写回表自身；OS 对目标页 ADRP=0 |
| 登记表读写/清理语义（头状态 0/1/2、10 槽×16 B、占用/初值/APP 指针） | **VERIFIED** | 核心区 `[0x17b50fc,0x17b5820)` 全量反汇编 |
| `0x17b516c blr x0` 间接目标及 `0x17b5540` 调用者实参 | **UNTESTED** | 有界静态未追踪间接跳转/二跳以上调用链 |
| 与上轮结论冲突 | **CONFLICT = 无** | 本轮未发现与 docs/290、docs/292 相悖的静态证据 |

## §5 对 docs/286 / P=P2 / AF 归属的影响

- docs/286「两派发器共享任一表/键 = NO」：**仍成立（VERIFIED，在有界静态范围内）**。本轮 `0x28ad9e0` 属 OS BSS 注册表，OS 经 `+0x10` 持有 APP `0x3adaf18` 指针，但既未发现经该指针回写 `[0x3adaf18]`，也未发现把 `+0xc` 值传到路 1 `0x4a5cce8`（`0x33f4e14`）或路 2 `0x4c90d08`（`0x32a0b70`）的 `w1`。
- `P=P2` 升级判定与 AF 归属：**仍为 INFERENCE**，本轮未升级、不提供补丁地址或真机动作；继续冻结 `P=P2` 升级、补丁与真机动作。

## §6 唯一下一步（冻结态）

若后续获授权开展下一轮有界静态跟进，仅考察两处 UNTESTED 边界：`0x17b516c blr x0` 间接析构目标的一跳解析，以及 `0x17b5540`（getter）经函数指针可能的调用方 `x20` 来源；在得到直接证据前继续冻结 `P=P2` 升级、补丁与真机动作。本轮不执行上述动作。

## §7 脚本与输出清单（均在 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r24_os_bss/`）

- `s1_page_hits.py` → `s1_page_hits.out.txt` / `s1_results.json` / `s1_console.txt`：精确页 ADRP 检索。
- `s2_hit_classify.py` → `s2_classify.json` / `s2_classify.out.txt`：命中分类与 ≤0x400 B 切片 SHA。
- `s3_registry_ops.py` → `s3_registry_ops.out.txt`：23 条去重表内 MEM 操作。
- `s4_exact_refs.py` → `s4_exact_refs.out.txt` / `s4_results.json`：310 条精确页命中、15 条 `0x28ad9e0` 物化明细与一跳调用参数。
- `s5_region_dump.py` → `s5_region_dump.out.txt`：核心区 `[0x17b50fc,0x17b5820)` 全量反汇编。
- `s6_callers.py` → `s6_callers.out.txt` / `s6_callers.json`：40 条直接 BL 调用者清单。
- `s7_taint.py` → `s7_taint.out.txt`：`+0xc`/`+0x8` 字段 ≤0x400 B 污染追踪。
- `s8_pointer.py`：`+0x10` 指针污染追踪、APP 目标页负向检查、15 条切片 SHA 核对。
- `make_doc.py`：本文件生成器；脚本/输出未触真机、未改 116/状态文件/旧文档。
