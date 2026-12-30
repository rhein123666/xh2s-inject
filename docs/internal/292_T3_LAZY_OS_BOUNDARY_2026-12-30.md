# 292 — T3 LAZY/PARAM 未加载切片与 OS `0x185d974` 入口边界补扫闭合（第23轮）

> 口径：**STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED**。仅离线字节读取与 Capstone 5.0.7 有界线性反汇编；不跑模拟器、不补丁/打包/写 SD/触真机或原件、不提交或推送 GitHub、不改 `116/CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 旧文档。
> 证据分级：`VERIFIED` = 本轮落盘字节/反汇编可复查静态事实；`CONFLICT` = 与既有文档实质矛盾；`UNTESTED` = 需运行期、真机或未加载/零初始化切片判定；`INFERENCE` = 静态指针链或业务归属推断。
> 承接：`docs/290_T3_INDEX_WRITER_CLOSURE_2026-12-30.md` §5 唯一下一步；前置 `docs/286_T3_DIRECTORY_TABLE_INTERSECTION_2026-12-30.md`、`docs/278_TABLE_DISPATCHER_STATIC_2026-12-30.md`。沿用 `docs/278` §4 勘误 `0x4c9d08 → 0x4c90d08` 与 `docs/286` §2 订正（`w1` 为目录索引、`w2` 为事件键）。

## 0. 结论摘要

1. **LAZY/PARAM 补扫命中数（VERIFIED，有界）**：LAZY（14,823,424 B）与 PARAM（7,307,744 B）共 22,131,168 B 落盘字节内，对三页 `0x4a5c000`/`0x4c90000`/`0x3ada000` 的精确 ADRP 页命中 **0**（LAZY 共 491 条 ADRP，PARAM 0 条），对 6 个目标 qword `0x4a5cce8`/`0x4c90d08`/`0x3adaf30`/`0x3adaf48`/`0x3adaf60`/`0x3adaf78` 的 8 B 小端字面量命中 **0**（8 B 对齐与未对齐均为 0）。两条解码流均无 ELF magic，段界按 `xh2s-730.plan` 装载口径核对（§1）。
2. **OS `0x185d974` 入口 ≤0x400 B（VERIFIED，有界）**：入口函数体 `[0x185d974,0x185d9a8)` 0x34 B；`x0=0x3adaf18` **未被写入**，也**未对 `[x0]` 执行任何 store**；在 `0x185d980 bl 0x17b52ac` 原样作为第 1 参数转传（另置 `x1=sp+0x1c`）。0x400 B 窗口内其余代码为相邻独立函数，其中 `0x185dad4 ldr w0,[x0]` 仅读不写且不可由入口函数在窗口内到达。
3. **扩展有界复核（VERIFIED，非 0x400 B 窗口内）**：直调 `0x17b52ac` 入口 ≤0x200 B 显示 `x0` 保留于 `x21`，`0x17b538c ldr w2,[x21]` 读取 `[0x3adaf18]`（落盘值 `0x19`），`0x17b5388 str x21,[x0,#0x10]` 将 **`0x3adaf18` 指针本身转存进 OS BSS 注册表 `0x28ad9e0 + w19*0x10 + 0x10`**，并在 `0x17b53a4`/`0x17b5414` 写该表 `+0xc` 值域。→ 「OS 侧写 `[0x3adaf18]`」在入口 ≤0x400 B 与直调 ≤0x200 B 内 **0 命中**；但存在「指针转传/登记到 OS 可写表」的明确静态证据（UNTESTED 部分：OS 表后续读者是否回写该 APP 槽）。
4. **docs/286 的 NO 结论（VERIFIED，未推翻）**：`0x32a0b70` 与 `0x33f4e14` 共享任一表/键 = **NO** 仍成立；`w1` 路 2 `0x4c90d08` 静态写者值域 `{0,1}`、路 1 `0x4a5cce8` 在 APP/LAZY/PARAM/OS 已扫有界闭包内仍 **0 写者**，未出现 >2 的新静态来源。`P=P2` 与 AF/追焦归属继续 **INFERENCE**，不给补丁地址或真机动作。

## 1. 段边界核对（VERIFIED，不臆造）

### 1.1 「ELF program header」核对结果

- 四份解码流与 ffboot RAM 镜像在 offset `0` 均**不是 ELF 文件**：`\x7fELF` magic 0 命中；LAZY 前 16 B `04780005000000000000000000000000`，PARAM 前 16 B `140018001e0024003000000098011e00`；LAZY/PARAM 前 `0x1000` B 内 `\x7fELF` 命中 0。APP 流头 0x40 B 为自定义 image header（docs/01 §6：`values[1]=0x2cca000`、`values[2]=0xe28000`、`values[3]=0x2d0efa4`、`values[7]=0xaaaaffff`），**不存在可读取的 ELF program header**。
- 因此段界以既有记录交叉核对：`E:/AIWorkspace/2026-12-15-14-25-59/emu-src/catalog/recovery/recipes.generated.json` 中 `xh2s-730.plan`、`docs/01_CONTAINER_FORMAT.md:116,144`、`docs/88_*.md:66-70`、`docs/126_F12_F0_STATIC_STRING_XREF_AUDIT_2026-12-23.md`、`docs/171_IMAGE_SPAN_PERMISSIONS_2026-12-25.md`；ffboot RAM 镜像 SHA `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`（98,672,640 B = `0x5E1A000`，`load_address=0`，冷段表 @`0x13e0000`，0x38 B/条）。

### 1.2 plan 装载区、文件大小与哈希（VERIFIED）

| 镜像区 | plan 名称 | 装载 VA 范围 | 已落盘初始化大小 | SHA256（前 16） | 对应解码流 |
|---|---|---|---:|---|---|
| section1（PARAM） | `section1` | `[0x580000, 0xc781e0)` | 7,307,744 B = `0x6f81e0` | `a109cbfecb5e1601` | `stream-024a0274_param.bin` |
| section4（OS） | `section4` | `[0x1421000, 0x1f96710)` | 12,015,376 B = `0xb75710` | `a32a90b7efefaebc` | `stream-00300274_os.bin` |
| section5（APP） | `section5` | `[0x2cca000, 0x3af2000)` | 14,843,904 B = `0xe28000` | `86c8c9f01ae6840f` | `stream-00840274_app.bin` |
| overlays（LAZY） | `overlays` | `[0x4ff7000, 0x5e1a000)` | 14,823,424 B = `0xe23000` | `835c88113270f440` | `stream-00f20274_lazy.bin` |

- 冷段表 @`0x13e0000` 对应项亦记 `0x2cca000`/`0xe28000`（APP）与 `0x4ff7000`/`0xe23000`（LAZY）；`docs/126` 独立确认 LAZY 映射于 `0x4ff7000`，与 plan 一致。
- BSS（**零初始化，落盘无字节，UNTESTED**）：`section0 [0x5e340,0x4be000)`、`section4 [0x1f97000,0x2cca000)`、`section5 [0x3af2000,0x4ff7000)`（61,808,640 + 22,040,576 = 83,849,216 B = `0x1505000`）。
- 目标页与 6 个目标 qword 的落盘状态：
  - `0x4a5c000` / `0x4c90d08` 所在 `0x4c90000`、以及 `0x4a5cce8` 均落在 **APP BSS `[0x3af2000,0x4ff7000)`**：APP 文件端 `0x3af2000` 结束，**落盘无字节 ⇒ UNTESTED**（不是 0 命中证明）。
  - `0x3ada000` 与 `0x3adaf30/48/60/78` 落在 **APP 已加载段 `[0x2cca000,0x3af2000)`**（文件偏移 `0xe0e000`），有落盘字节；前轮 `docs/290` 已全 APP 扫过。
- LAZY/PARAM 是**独立解码流**，其指令/数据 VA 口径按 `xh2s-730.plan` 装载基址 LAZY=`0x4ff7000`、PARAM=`0x580000` 计算；若实际运行时另有重定位基址，精确页命中结论需按该基址重算（见 §2.2 的 mod-2MiB 稳健性复核）。

## 2. LAZY / PARAM 有界补扫（VERIFIED）

### 2.1 方法与命中数

脚本：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r23_t3_lazy/s1_lazy_param.py`；输出 `s1_lazy.out.txt`、`s1_param.out.txt`、`s1_results.json`。单遍 4 B 对齐 ADRP 掩码 `(word & 0x9f00001f)==0x90000010`（覆盖 immlo=0/1），按 `page=(pc & ~0xfff)+(imm21<<12)` 计算精确页，命中候选再用 Capstone 5.0.7 反汇编复核；8 B 小端字面量同时做 8 B 对齐与未对齐 `bytes.find` 全量扫描。无无界 CFG。

| 切片 | 大小 | ADRP 总数 | 三页精确 ADRP 命中 | 6 个 qword 字面量命中（对齐/未对齐） |
|---|---:|---:|---:|---:|
| LAZY | 14,823,424 B | 491 | **0**（`0x4a5c000`:0 / `0x4c90000`:0 / `0x3ada000`:0） | **0 / 0**（6 项全 0） |
| PARAM | 7,307,744 B | 0 | **0**（3 页全 0） | **0 / 0**（6 项全 0） |
| 合计 | 22,131,168 B | 491 | **0** | **0** |

### 2.2 基址稳健性复核（VERIFIED，非精确命中）

按低 21 bit 页签名（`page & 0x1fffff`，对 2 MiB 对齐基址变化不变）LAZY 共 4 条候选：
- off `0xdb4e8c` VA `0x5dabe8c` `adrp x16,#0x3325c000`（与 `0x4a5c000` 同低 21 bit）
- off `0xcc4e8c` VA `0x5cbbe8c` `adrp x16,#0xfffffffff8290000`（与 `0x4c90000` 同低 21 bit）
- off `0xcc6230` VA `0x5cbd230` `adrp x16,#0x612da000`、off `0xd5acc4` VA `0x5d51cc4` `adrp x16,#0x342da000`（与 `0x3ada000` 同低 21 bit）

四者按 plan 基址均**不是目标页**，仅为 2 MiB 别名巧合；PARAM 0 条。因此不存在「换基址即需重判」的精确命中遗漏（若运行时基址非 plan 值仍需按实际基址复核，属 UNTESTED）。

## 3. OS `0x185d974` 入口 ≤0x400 B（VERIFIED）

### 3.1 切片与原始字节

- 输入：`E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00300274_os.bin`（12,015,376 B，SHA `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16`，OS_BASE `0x1421000`）。
- 窗口：`[0x185d974, 0x185dd74)`，文件偏移 `0x43c974`，1024 B = 256 条 AArch64 指令；**切片 SHA256 `c263d72dc9c568f480355ea7fa48f0e364e9509a42e763cb9f2553ee66fdd141`**；首 4 B `fd7bbea9`，末 4 B `46fcf897`。
- 入口函数体 `[0x185d974,0x185d9a8)` 0x34 B，**SHA256 `d1064decde1377205f783c63859b09128065722561c921ef93662e842597320e`**。
- 入口前 64 B 原始字节（`s2_os_entry.out.txt` 含全部 1024 B hex dump 与 256 行反汇编）：
  `fd 7b be a9 fd 03 00 91 e1 73 00 91 4b 5e fd 97 e0 00 00 34 1f 50 00 31 60 10 80 52 21 10 80 52 00 00 81 1a fd 7b c2 a8 c0 03 5f d6 00 00 80 52 fd ff ff 17 fd 7b bf a9 fd 03 00 91 3f 5e fd 97 e0 00 00 34`

### 3.2 入口反汇编与 `x0=0x3adaf18` 判定

```
0x185d974  fd7bbea9  stp  x29, x30, [sp, #-0x20]!
0x185d978  fd030091  mov  x29, sp
0x185d97c  e1730091  add  x1, sp, #0x1c          ; 输出槽（栈）
0x185d980  4b5efd97  bl   #0x17b52ac             ; x0=0x3adaf18 原样传参，x0 未改写
0x185d984  e0000034  cbz  w0, #0x185d9a0
0x185d988  1f500031  cmn  w0, #0x14
0x185d98c  60108052  mov  w0, #0x83
0x185d990  21108052  mov  w1, #0x81
0x185d994  0000811a  csel w0, w0, w1, eq
0x185d998  fd7bc2a8  ldp  x29, x30, [sp], #0x20
0x185d99c  c0035fd6  ret
0x185d9a0  00008052  mov  w0, #0
0x185d9a4  fdffff17  b    #0x185d998
```

- 入口 ≤0x400 B 窗口内对 `x0=0x3adaf18` 的**写 = 0**（无 `str/stp` 以 `x0` 或其派生为基址）；`x0` 传给可写内存/表 = 仅 `0x185d980 bl 0x17b52ac` 一处（原样转传指针，非直接写 `[x0]`）。`0x185d97c` 4 B SHA `3547ff2e8f0612a73ac256a9085e8b070add8774a40bc355e9efdb630c4de459`；`0x185d980` 4 B SHA `78f2a883db0ca1dc1d182a6e5cb65f9b8f10043d2b3c1d7a3d3db2c7d95597d1`。
- 窗口 `[0x185d9a8,0x185dd74)` 是若干**相邻独立函数**（各自有 `stp x29,x30` 序言），非入口函数可达体；其中 `0x185dad4 000040b9 ldr w0,[x0]`（4 B SHA `87a03339eefee811caf11b065675508f1a0633c4c52651a1eb930c719e158f50`）是**从 `[x0]` 读**，非写；窗口内任何函数均未对 `x0` 派生地址执行 store。

### 3.3 扩展有界复核：直调 `0x17b52ac` ≤0x200 B（VERIFIED）

脚本 `s3_callee.py` / `s4_x0_flow.py` / `s5_evidence.py`；切片 `[0x17b52ac,0x17b54ac)` 512 B，**SHA256 `3c4c0e0e8a8cd1871f1d5bc5545be41ea36a3494fe8359c74b6cc30dd54f7378`**（首 4 B `fd7bbda9`）。关键链：

- `0x17b52bc f50300aa mov x21, x0`（SHA `ba3964ac8c0c75dacbd176a1a92a3f1a9a40ee439129c06995434dc2bd02d9c6`）：保存 `0x3adaf18`。
- `0x17b5378 2208008b add x2, x1, x0, lsl #2`（x1=`0x28ad9e0`，x0=槽号 `w19`）+ `0x17b537c ldr w2,[x2,#0xa8]` + `0x17b5380 c20200b9 str w2,[x22]`（SHA `1e5ca505...`）：写调用方栈槽 `sp+0x1c`，入口函数未再读取该槽。
- `0x17b5384 2010008b add x0, x1, x0, lsl #4`（SHA `30944833...`）+ `0x17b5388 150800f9 str x21, [x0, #0x10]`（SHA `3a066048ca4261ca1dc340f0cb21af62307cde25539834a116fb52738bfab748`）：**将 `0x3adaf18` 指针转存进 OS BSS 表 `0x28ad9e0 + w19*0x10 + 0x10`**（可写内存/表）。
- `0x17b538c a20240b9 ldr w2, [x21]`（SHA `f6c32dd589de50f73ecf38de86548ba7cdd3516293f2216079ec3df5fd43f3e9`）：**读 `[0x3adaf18]`**；APP 目录槽 `[0x3adaf18,0x3adaf20)` = `1900000000000000`（`0x19`，SHA `bf5b0e89f1caed18c8d6ff15d17ecc5c6e0c89510b4bc6d7b4b51d4ed30999cb`）。随后 `0x17b53a4 str w2,[x0,#0xc]`（SHA `f55d76e2...`）或零值分支 `0x17b5414 str w1,[x0,#0xc]`（SHA `a5813f28...`）写该 OS 表 `+0xc` 值域；`0x17b53cc str w0,[x19,#8]` 写占用标志 `+0x8`。
- 结论：在入口 ≤0x400 B + 直调 ≤0x200 B 内 **0 条写 `[0x3adaf18]`**；存在明确的「指针与初值登记到 OS BSS 表 `0x28ad9e0`（16 B stride）」转传行为。该 OS 表后续读者是否回写 APP 槽/目录 ⇒ **UNTESTED**（未展开 OS 表读者闭包）。

## 4. 逐条判定与 docs/286 复核

| 条目 | 本轮证据 | 判定 |
|---|---|---|
| LAZY/PARAM 三页 ADRP 补扫 | 491 + 0 条 ADRP，精确命中 0；4 条 2 MiB 别名非目标页 | **VERIFIED**（有界 0；≠不存在） |
| LAZY/PARAM 6 个 qword 字面量补扫 | 22,131,168 B 对齐/未对齐命中均 0 | **VERIFIED**（有界 0；≠不存在） |
| APP BSS `[0x3af2000,0x4ff7000)` 落盘字节 | `0x4a5cce8`/`0x4c90d08` 所在页落盘无字节 | **UNTESTED**（非 CONFLICT） |
| OS `0x185d974` 入口 ≤0x400 B 写 `[0x3adaf18]` | 0 store；`x0` 原样转传 `0x17b52ac`；相邻 `0x185dad4` 仅读 | **VERIFIED**（有界 0；≠不存在） |
| OS `0x17b52ac` ≤0x200 B 对 `x0` 的转传/登记 | `str x21,[x0,#0x10]` 存指针到 OS BSS `0x28ad9e0+w19*0x10+0x10`；`ldr w2,[x21]` 读 `0x19`；无写 `[0x3adaf18]` | **VERIFIED**；OS 表后续回写 **UNTESTED** |
| 路 2 `w1` (`0x4c90d08`) 静态来源 >2 | 仍仅 `docs/290` 3 条写者 `{0,1}`；LAZY/PARAM/OS 新增 0 | **VERIFIED**（有界不可能 >2） |
| 路 1 `w1` (`0x4a5cce8`) 静态来源 >2 | APP/LAZY/PARAM/OS 已扫闭包新增写者 0；BSS 落盘无字节 | **VERIFIED**（有界 0 新来源）/ 运行期 **UNTESTED** |
| `0x3adaf30/48/60/78` 元数据槽新写者 | LAZY/PARAM qword 字面量 0、OS 窗口无 APP 地址写入 | **VERIFIED**（有界 0）/ 运行期 **UNTESTED** |
| docs/286「两套派发器共享任一表/键 = NO」 | 补扫未产生新的共享表/键或 `w1` 来源 | **VERIFIED，未推翻**（CONFLICT 0 条） |
| `P=P2` / AF·追焦业务归属 | 本轮未做业务语义升级 | **INFERENCE**（保持冻结） |

- **明确回答**：docs/286 的 NO **没有被推翻**；`w1` 路 1 在有界静态闭包内**未出现 >2 的新来源**（路 2 保持 `{0,1}`）；OS 侧未证实写 `[0x3adaf18]`，但证实把该指针登记进 OS BSS 表。全表 `VERIFIED` 8 行、`UNTESTED` 3 行（含子项）、`CONFLICT` 0 行、`INFERENCE` 1 行。
- **负结果限制**：所有 0 命中均为有界扫描结论（LAZY/PARAM 精确页 ADRP + 8 B 字面量、OS 入口 0x400 B + 直调 0x200 B），**有界 0 命中 ≠ 不存在**；未建全局 CFG、未追 `BLR`/`BR` 动态目标、未求值 BSS 运行期值、未展开 OS `0x28ad9e0` 表读者闭包。不给补丁地址或真机动作。

## 5. 唯一下一步（STATIC ONLY，有界）

仅对 OS `0x17b52ac` 写入的 OS BSS 注册表 `0x28ad9e0`（16 B stride，`+0x8` 占用、`+0xc` 初值、`+0x10` APP `0x3adaf18` 指针）做有界读者/写者闭包，核查 OS 是否通过 `+0x10` 指针回写 `[0x3adaf18]` 或把 `+0xc` 值传播到路 1 `0x4a5cce8` / 路 2 `0x4c90d08`；在此之前继续冻结 `P=P2` 升级、补丁与真机动作。

## 6. 本轮产物

- 本文：`E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/292_T3_LAZY_OS_BOUNDARY_2026-12-30.md`（UTF-8 无 BOM / LF）。
- 脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r23_t3_lazy/` 下 `s1_lazy_param.py`、`s1_lazy.out.txt`、`s1_param.out.txt`、`s1_results.json`、`s2_os_entry.py`、`s2_os_entry.out.txt`、`s3_callee.py`、`s3_callee.out.txt`、`s4_x0_flow.py`、`s4_x0_flow.out.txt`、`s5_evidence.py`、`s5_evidence.out.txt`。未追加 116，未改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 旧文档，未提交 GitHub。
