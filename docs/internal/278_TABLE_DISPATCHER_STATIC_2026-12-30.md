# 278 — T1/T2/T3 函数指针表统一派发器有界判定（第22轮）

> 口径：**STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED**。仅离线字节读取与 Capstone 5.0.7 线性反汇编；不跑模拟器、不补丁/打包、不触真机/真实 SD 卡/固件 DAT 原件/刷写路径、不提交或推送 GitHub、不改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md` / 116，不覆盖已有文档。
> 证据分级：`VERIFIED` = 本轮落盘字节/反汇编可复查静态事实；`INFERENCE` = 静态指针链或业务归属推断；`UNTESTED` = 需运行期/真机或未加载切片判定。
> 承接：`docs/275_AF_P_PARENT_CONTEXTS_STATIC_2026-12-30.md` §6 唯一下一步；前置 `docs/263`、`docs/270`。

## 0. 结论摘要

1. **T1/T2 选择键 VERIFIED（有界静态读链），但不等于运行时键值 VERIFIED**：`0x32a0b70` 以 `idx=w0&0xffff` 统一索引 41 项并行表，idx=27（十进制，=0x1b）选 T1、idx=32（=0x20）选 T2；控制字节索引 `k=w19*w26+w27`，其中 `w19=u16[0x4af3f38+idx*2]`、`w26=u16[0x3789bb8+idx*2]`、`w27=u16[0x4b19068+idx*2]`（后两处中 w19/w27 落在 BSS，实际取值靠静态写者集合约束）。
2. **T3 消费链找到（VERIFIED），但不是 `0x32a0b70`**：唯一精确 qword 引用 `0x3adaf10 → 0x3a22cb8` 由 `0x33f6f3c`（函数 `0x33f6f1c`）送入另一套 16 字节记录派发器 `0x33f4e14`；`0x33f4c10` 处也可经 `0x3adaf00` 目录以 `w1=2` 选中同一 `0x3a22cb8`。T3 的键来自 `u32[0x4a5cce8]` / `u32[0x4c9d08]` / `u16[0x4b13530]`，与 `0x4af3f38` / `0x4b19068` 无交集。
3. **单一派发器判定的准确表述：部分覆盖，T3 未证**。`0x32a0b70` 只覆盖 T1/T2 并读出其事件/模式键；T3 由独立 `0x33f4e14` 目录派发器消费，不存在本轮可见的单一派发器同时索引 T1/T2/T3。`P=P2` 与 AF/追焦业务归属继续 **INFERENCE**，不升级、不产出补丁或真机动作。

## 1. 输入、工具与边界（VERIFIED）

- APP：`E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`，base `0x2CCA000`，14,843,904 B（end `0x3AF2000`），3,710,976 ins，SHA256 `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。
- 工具链：`C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7；脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r22_dispatcher/r22_*.py` 与 `*.out.txt`。
- 回溯上限：BL 调用点窗口 `[0x32a6c00,0x32a8020)`（0x1420 B，线性）；`0x3adaf10` 周边 `[0x3adab10,0x3adb310)`（0x800 B）；消费者函数以 `stp x29,x30,[sp,#-imm]!` + 直接 CFG 可达性定界（≤0x400 B）；ADRP 到页 `0x03ada000..0x03adb000` 全 APP 扫描（63 命中），8 字节对齐 qword 全 APP 扫描。未建无界全局 CFG；`BLR`/`BR` 目标与 BSS 运行期值未动态求值。

## 2. `0x32a0b70` 与 idx=27/32 调用方（VERIFIED）

- 调度器本体 `0x32a0b70..0x32a0c70`（SHA `55ae60d700521f0c144c005e1ba5c8c92d4a1b03a1a7d86c29004e0abe0ab5f8` 为 `0x32a0b30..0x32a0cb0`）：
  `0x32a0b84 and w22,w0,#0xffff`；`0x32a0b94 ldr x24,[x3,x0,lsl #3]`（`x3=0x3789c10`，空则 `w19=0` 返回）；`0x32a0bbc ldr x25,[x1=0x3789a70,x0,lsl #3]`；`0x32a0bc8 ldr x23,[x1=0x3789d58,x0,lsl #3]`；`0x32a0bd4 ldrh w19,[x1=0x4af3f38,x0,lsl #1]`；`0x32a0be0 ldrh w26,[x1=0x3789bb8,x0,lsl #1]`；`0x32a0bec ldrh w27,[x1=0x4b19068,x0,lsl #1]`；`0x32a0bfc bl 0x3328570(idx,w27,w19)`；`0x32a0c00 madd w19,w19,w26,w27` + `ubfiz x19,w19,#1,#0x10`；`0x32a0c0c ldrb w0,[x24,x19]` → `0x32a0c10 ldr x2,[x25,x0,lsl #3]` → `0x32a0c24 blr x2`；`0x32a0c2c ldrsb w1,[x26,#1]`（x26=x24+x19）→ `0x32a0c3c ldr x2,[x23,x1,lsl #3]` → `0x32a0c4c blr x2`；若 `w1<=0` 则 `0x32a0c80 strh -w1,[x0=0x4b19068,x22,lsl #1]` 回写。
- 全 APP 4 字节对齐 `BL 0x32a0b70` 共 **741** 处；窗口 `[0x32a6c00,0x32a8020)` 内 **136** 处。十进制/十六进制对齐（勿混淆）：`idx=27 = 0x1b`（25 处，`0x32a6c3c..0x32a6e34`，字节 `60038052 mov w0,#0x1b`）；`idx=28 = 0x1c`（23 处，`0x32a6f0c..0x32a7174`）；`idx=32 = 0x20`（15 处，`0x32a750c..0x32a76d8`，字节 `00048052 mov w0,#0x20`）；`idx=39 = 0x27`（9 处，`0x32a7e28..0x32a7f58`）。
- `idx=27` 调用点 w1/w2 来源：w1 多为立即数事件码（`0x153`/`0x14c`/`0x14d`/`0x14b`/`0xf6`/`0xf8`/`0x81`/`0x82`/`0xf9`/`0x72`…至 `0x84`/`0xfc`），首处 `0x32a6c34 mov w1,w0`（w0 来自上游 `cmp w0` 链），w2 在源码级为未初始化/沿用寄存器（capstone 切片内无显式 w2 定义）。
- `idx=32` 调用点 w1/w2 来源：`0x32a7500 mov w2,w20; mov w1,w19; mov w0,#0x20; bl 0x32a0b70`（默认分支，w19/w20 来自上层入参）；其余 14 处固定 `mov w2,w20`，w1 为立即数事件码 `0x129/0x12a/0x12b/0x12e/0x48/0x71/0xf6/0xf8/0xf9/0x4a/0x58/0x73/0xfc/0x47`。

### 2.1 关键调用点切片（VERIFIED 字节/SHA）

| 调用点 | idx | 前序键写入与传参切片 | 切片 SHA256 |
|---|---|---|---|
| `0x32a6c3c` | 27 (0x1b) | `0x32a6c28 adrp x1,#0x4af3000; 0x32a6c2c mov w3,#0x12; 0x32a6c30 strh w3,[x1,#0xf6e]; 0x32a6c34 mov w1,w0; 0x32a6c38 mov w0,#0x1b` | `0x32a6c0c..0x32a6c40` 见 `r22_s2_idx.out.txt` |
| `0x32a6ce4` | 27 (0x1b) | `0x32a6cd0 adrp x0,#0x4af3000; 0x32a6cd4 mov w1,#5; 0x32a6cd8 strh w1,[x0,#0xf6e]; 0x32a6cdc mov w1,#0xf8; 0x32a6ce0 mov w0,#0x1b` | 同上 |
| `0x32a6e18` | 27 (0x1b) | `0x32a6e04 adrp x0,#0x4af3000; 0x32a6e08 mov w1,#0x10; 0x32a6e0c strh w1,[x0,#0xf6e]; 0x32a6e10 mov w1,#0x84; 0x32a6e14 mov w0,#0x1b` | `03d58b990d141c569c5351d4eac7e2d1b9064d6c87235d91c8087dfc89ce6ecf`（`0x32a6e04..0x32a6e40`） |
| `0x32a750c` | 32 (0x20) | `0x32a74f4 adrp x0,#0x4af3000; 0x32a74f8 mov w1,#0xe; 0x32a74fc strh w1,[x0,#0xf78]; 0x32a7500 mov w2,w20; 0x32a7504 mov w1,w19; 0x32a7508 mov w0,#0x20` | `fe68129bc4aedbaadd779f7fe480f870e13f834555465e59393f9b07ad08c718`（`0x32a74c0..0x32a7558`） |
| `0x32a76d8` | 32 (0x20) | `0x32a76c0 adrp x0,#0x4af3000; 0x32a76c4 mov w1,#0xd; 0x32a76c8 strh w1,[x0,#0xf78]; 0x32a76cc mov w2,w20; 0x32a76d0 mov w1,#0x47; 0x32a76d4 mov w0,#0x20` | `1df8d18cf643e78b104c716e94c8cef93920c9470d9d79d2ebce40c4132c50f7`（`0x32a76c0..0x32a7700`） |

- 注意：`0x32a6f0c..0x32a7174` 的 23 处 `mov w0,#0x1c` 属 **idx=28**，不是 idx=27；`0x32a7e28..0x32a7f58` 的 9 处 `mov w0,#0x27` 属 **idx=39**，不是十六进制 27。误把 `0x27` 当十进制 27 会把 T1/T2 映射整体错配。

## 3. T1/T2 控制字节与事件/模式键映射（VERIFIED 读链；运行期取值 INFERENCE）

- 表基与 stride：`x25[27]=0x3787090`（T1），`x25[32]=0x37846a8`（T2）；`w26=u16[0x3789bee]=15`（idx=27）、`w26=u16[0x3789bf8]=9`（idx=32）。`x24[27]=0x3786e50`、`x24[32]=0x3784598`，记录为 2 字节 `(b0,b1)` 对，`off=2*k`，`k=w19*w26+w27`。
- T1 表项与控制字节（8 字节步长）：`b0=0x10 → 0x32c0ad0`（P1-A 父函数，内含 BL `0x32c0b30`）；`b0=0x14 → 0x32c0be8`（P1-B，`0x32c0c64`）；`b0=0x1a → 0x32c10b8`（P1-C 自身）。x24 命中：`0x3786e50+0xa0`（k=80，`10 01`）、`+0xdc`（k=110，`14 01`）、`+0x136`（k=155，`1a 01`）、`+0x2f0`（k=376，`14 0d`）。
- T2 表项与控制字节：`b0=0x11 → 0x32c2ce8`（P2-A，内含 BL `0x32c2d98`）；`b0=0x15 → 0x32c2e3c`（P2-B，`0x32c2e7c`）。x24 命中：`0x3784598+0x5c`（k=46，`11 01`）、`+0x82`（k=65，`15 01`）。
- 事件/模式键 VERIFIED 写者（全 APP 基本块内 ADRP+ADD+`movz`+`strh` 解析）：
  - `w19(27)=u16[0x4af3f6e]`：19 条 `strh` 位于 `0x32a6c30..0x32a6e28`，值 0..0x12；例 `0x32a6cd4 mov w1,#5; 0x32a6cd8 strh w1,[x0,#0xf6e]; 0x32a6cdc mov w1,#0xf8; 0x32a6ce4 bl 0x32a0b70`（k=80 解 `(w19,w27)=(5,5)` → P1-A），`0x32a6d0c mov w1,#7`（k=110 解 `(7,5)` → P1-B），`(10,5)` → P1-C，`(25,1)` → P1-B 次选。
  - `w19(32)=u16[0x4af3f78]`：15 条 `strh` 位于 `0x32a74fc..0x32a76c8`，值 0..0xe；例 `0x32a74fc strh #0xe` 默认分支、`0x32a7518 strh wzr`、`0x32a753c strh #1`。k=46 解 `(w19,w27)=(5,1)` → P2-A；k=65 解 `(7,2)` → P2-B。
  - `w27(27)=u16[0x4b1909e]`：68 条 `strh` 位于 `0x32a808c..0x32c16ac`，值 1..0xe（含 5 共 8 处、6 共 5 处）；`w27(32)=u16[0x4b190a8]`：22 条 `strh` 位于 `0x32a80a0..0x32c2f78`，值 1..8（含 1 共 4 处、2 共 1 处、3 共 2 处）。docs/275 的 P1 六次写 `=6` 与 P2 写 `=3` 均在此集合内，但不等于选择 P1/P2 父入口时的 w27 值。
- 边界：`0x4af3f38` / `0x4b19068` 均在 APP end `0x3AF2000` 之外（BSS），落盘无初始化字节；`(w19,w27)` 组合由静态写者集合与表项反解得到，时刻对应关系属 `INFERENCE`，不做运行期断言。

## 4. T3 唯一 qword 引用 `0x3adaf10` 的消费链（VERIFIED）

- `0x3adaf10` 内容为 `0x0000000003a22cb8`（全 APP qword 字面量唯一命中，SHA 邻域 `0x3adae00..0x3adaf80` 中 `0x3adaf18=0x19`、`0x3adaf20=0x33f7a48`）。页 `0x03ada000` 的 ADRP 命中 63 处。
- **直接消费者 1**：`0x33f6f1c..0x33f6f4c`（0x38 B，SHA `fe2d7b1f5f364785acafcf45089bf5bfdea76a4e21819dd5bce1d30815062cb6`）：`0x33f6f28 adrp x0,#0x4a5c000` + `0x33f6f2c add x3,x0,#0xce8` 存 `w2` 到 `0x4a5ccec`；`0x33f6f38 ldr w1,[x0,#0xce8]`（`u32[0x4a5cce8]`）；`0x33f6f3c adrp x0,#0x3ada000`；`0x33f6f40 add x0,x0,#0xf10`（`=0x3adaf10`）；`0x33f6f44 bl 0x33f4e14`。其唯一 BL 调用者 `0x33f4b7c`（`0x33f4b74..0x33f4b88`，`bl 0x33f6f1c; mov w0,#2; ret`），该函数以 qword 形式在 `0x3a22b28..0x3a22c08` 被引用 14 次（另一张表）。
- **直接消费者 2**：`0x33f4be4..0x33f4c14` 循环：`x19=0x4b13528`、`x22=0x4b13530`、`x20=0x4c9d08`、`x21=0x3adaf00`；`w0=[x19]`、`x1=x22`、`w2=-1`、OS 调用 `0x17eeee8`；`w2=u16[0x4b13530]-0x1467`（`0x33f4bf8 sub w2,w2,#1,lsl #12` + `0x33f4bfc sub w2,w2,#0x467`）；`w1=[x20]`；`0x33f4c10 bl 0x33f4e14(x0=0x3adaf00, w1=[0x4c9d08], w2=事件键, x3=[0x4b13528])`。当 `w1=2` 时 `[0x3adaf00+2*8]=0x3adaf10→0x3a22cb8`。
- **派发器本体 `0x33f4e14..0x33f4e80`**（SHA `0e0a254a9857a4064863f88c574549fc4eba7f57e7a2d9b03c08ab25417b7a39` 覆盖 `0x33f4dc0..0x33f4f00`）：`0x33f4e18 ldr x0,[x0,w1,uxtw #3]`；`0x33f4e30 ubfiz x4,x6,#4,#0x20`（16 字节步长）；`0x33f4e38 ldr w5,[x4]`；`0x33f4e3c cmp w5,#0x170` + `0x33f4e40 ccmp w5,w2,#4,ne` + `0x33f4e44 b.ne`（匹配 `key==0x170` 或 `key==w2`）；`0x33f4e48 ldr x4,[x4,#8]`；`0x33f4e60 blr x4`（`w0=w2, x1=x3`）。
- T3 记录自 `0x3a22cb8` 起为 16 字节 `{u64 key, u64 handler}`：`{0x98,0x33f6adc}`、`{0xf8,0x33f62a4=P3-A 父}`、`{0x99,0x33f6970=P3-B 父}`、`{0xab,0x33f5ce4}`、`{0xac,0x33f693c}`、`{0xad,0x33f6c60}`。docs/275 的 `(handler,id)` 描述与此等价但整体偏移 8 字节，本轮以 `0x33f4e14` 的 `[x4]`/`[x4,#8]` 读法为准。

## 5. 单一表驱动派发器判定与纪律

1. **T1/T2**：由 `0x32a0b70` 单一入口统一索引并读出 `u16[0x4af3f38+idx*2]` 与 `u16[0x4b19068+idx*2]`，选择键与表项映射 **VERIFIED**。
2. **T3**：`0x3a22cb8` 仅作为 qword 出现在 `0x3adaf10`，未出现在 41 项数组 `0x3789a70`；其派发器为 `0x33f4e14`，键来自 `0x4a5cce8`/`0x4c9d08`/`0x4b13530`，与 `0x32a0b70` 读链无交集。**部分覆盖，T3 未证（未被 `0x32a0b70` 覆盖）**。
3. 结论：**不存在本轮可见的单一表驱动派发器能同时索引 T1/T2/T3 并读出统一事件/模式键**。`P=P2` 与 AF/追焦归属继续 **INFERENCE**；不升级、不出补丁、不触真机。

## 6. 负结果边界与唯一下一步

- 边界：未建全局 CFG、未求值 BSS 运行期键值、未追 `0x33f4e14` 目录 `0x3adae58..0x3adaf80` 其余表与 `0x3a22b28..0x3a22c08` 14 项表、`BLR` 动态目标及 OS/LAZY/PARAM 切片均排除；「0 命中 ≠ 不存在」。
- **唯一下一步（STATIC ONLY，有界）**：以已 VERIFIED 的 `0x33f4e14` 目录 `0x3adaf00/0x3adaf10` 为起点，枚举其 `w1` 索引对应的全部表基并核对是否与 T1 `0x3787090`/T2 `0x37846a8` 或 BSS 键表 `0x4af3f38`/`0x4b19068` 存在交集，从而闭合「两套派发器是否共享任一表/键」的最后有界判定；在此之前继续冻结 P=P2 升级与补丁/真机动作。

## 7. 本轮产物

- 本文：`E:/AIWorkspace/projects/XH2S_firmware/research-history/docs/278_TABLE_DISPATCHER_STATIC_2026-12-30.md`（UTF-8 无 BOM / LF）。
- 脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r22_dispatcher/r22_{common,s1_callsites,s2_idx,s3_tables,s4_keys,s5_writers,s6_t3,s7_t3ref,s8_t3consumer,s9_dispatcher,s10_t3upper}.py` 与对应 `*.out.txt`。未追加 116，未改 `CONTINUOUS_TASKS.md` / `PROJECT_STATE.md`，未提交 GitHub。
