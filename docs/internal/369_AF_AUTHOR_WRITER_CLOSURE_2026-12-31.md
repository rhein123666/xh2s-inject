# 369 · `0x4940588` 作者侧写者与指针参数链闭合取证（v7.30，STATIC ONLY，2026-12-31）

> **纪律与分级**：仅 host 只读静态字节 + Capstone 5.0.7 反汇编；**STATIC ONLY / X-H2S v7.30**，**真机 NOT TESTED**。单窗 `<=0x400 B`，不建全局 CFG；不跑模拟器、不补丁/打包/写 SD、不触真机或固件 DAT 原件、不改旧文档/`116`/状态文件、不提交推送。证据分级：`VERIFIED`（静态字节/反汇编与有界值流）、`INFERENCE`（跨函数指针恒等的结构推断）、`UNTESTED`（有界未覆盖/业务归属）。**有界 0 命中 ≠ 全局不存在**；无官方符号或可核验格式字符串时一律**不命名 AF/追焦状态机**，AF 补丁冻结、禁止补丁地址与刷写建议、真机 NOT TESTED 均不变。
> **承接**：`docs/368_AF_GATE_SEMANTIC_ANCHORS_2026-12-31.md` §5 唯一下一步。基线只读 `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`（98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，本轮复算 VERIFIED）；工具 Python `C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7。本文所有窗 SHA 为对齐 `0x400 B` 全窗 SHA256。

## 1. 逐窗指针参数传递闭合（VERIFIED 字节 / INFERENCE 跨函数恒等）

记 `ctx = 0x4b13620`（`adrp x20,#0x4b13000` + `0x620`）、`T = P+0x169a0`（`0x3447ab0` 从 `[ctx+0x3468]` 派生；当 `P=P2=0x4929be8` 时 `T=0x4940588`，`P=P2` 仍为 INFERENCE）、`Q2 = u64[ctx+0x3478]`、`Q3 = u64[ctx+0x3480]`。三者分别从 `ctx` 的 `0x4b16a88/0x4b16a98/0x4b16aa0` 三个**不同槽位**加载，这些槽位在静态镜像中初始化字节全为 `00`（`0x4b16800..0x4b16c00` SHA `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`），运行时取值 UNTESTED。

### 1.1 发射侧：`T` 作为指针数据进入 4 槽数组与事件记录

| VA | 原始字节 | 指令 | 窗（`<=0x400 B`）SHA256 | 分级 / 角色 |
|---|---|---|---|---|
| `0x3447aa8` | `74b60090` | `adrp x20, #0x4b13000` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · ctx=adrp(0x4b13000)+0x620 constant formation |
| `0x3447aac` | `94821891` | `add x20, x20, #0x620` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · x20=0x4b13620 (ctx) |
| `0x3447ab0` | `80365af9` | `ldr x0, [x20, #0x3468]` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · ldr x0,[x20,#0x3468] -> runtime P base |
| `0x3447ab4` | `00584091` | `add x0, x0, #0x16, lsl #12` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · add x0,x0,#0x16,lsl#12 (+0x16000) |
| `0x3447ab8` | `00802691` | `add x0, x0, #0x9a0` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · add x0,x0,#0x9a0 -> T=P+0x169a0 |
| `0x3447abc` | `e02f00f9` | `str x0, [sp, #0x58]` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · str x0,[sp,#0x58] pointer spill (not field write) |
| `0x3447ac0` | `803e5af9` | `ldr x0, [x20, #0x3478]` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · ldr x0,[x20,#0x3478] -> Q2 base (distinct slot) |
| `0x3447ac4` | `e03300f9` | `str x0, [sp, #0x60]` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · str x0,[sp,#0x60] -> Q2 spill |
| `0x3447ac8` | `80425af9` | `ldr x0, [x20, #0x3480]` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · ldr x0,[x20,#0x3480] -> Q3 base (distinct slot) |
| `0x3447acc` | `e03700f9` | `str x0, [sp, #0x68]` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · str x0,[sp,#0x68] -> Q3 spill |
| `0x3447ad0` | `9f1234b9` | `str wzr, [x20, #0x3410]` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · str wzr,[x20,#0x3410] ctx write, not T |
| `0x3447af0` | `40008052` | `mov w0, #2` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · mov w0,#2 |
| `0x3447af4` | `80e233b9` | `str w0, [x20, #0x33e0]` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · str w0,[x20,#0x33e0] ctx+0x33e0, not T |
| `0x3447ae0` | `e1630191` | `add x1, sp, #0x58` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · add x1,sp,#0x58 argument pointer array |
| `0x3447ae4` | `00000090` | `adrp x0, #0x3447000` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · adrp x0,#0x3447000 |
| `0x3447ae8` | `00000a91` | `add x0, x0, #0x280` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · add x0,x0,#0x280 -> 0x3447280 slot0 callback |
| `0x3447aec` | `71070094` | `bl #0x34498b0` | `0x3447800..0x3447c00`：`717a72c41777c309ae7c1ed68d1acb8db0a69556b4f8c3adcca8a1406838f36f` | **VERIFIED** · bl #0x34498b0 wrapper |
| `0x34498b0` | `fd7bbda9` | `stp x29, x30, [sp, #-0x30]!` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · wrapper prologue |
| `0x34498b8` | `e00b00f9` | `str x0, [sp, #0x10]` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · str x0,[sp,#0x10] slot0=0x3447280 |
| `0x34498bc` | `241440a9` | `ldp x4, x5, [x1]` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · ldp x4,x5,[x1] load slots1,2 (T,Q2) |
| `0x34498c0` | `e49701a9` | `stp x4, x5, [sp, #0x18]` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · stp x4,x5,[sp,#0x18] store slots1,2 |
| `0x34498c4` | `200840f9` | `ldr x0, [x1, #0x10]` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · ldr x0,[x1,#0x10] load slot3 (Q3) |
| `0x34498c8` | `e01700f9` | `str x0, [sp, #0x28]` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · str x0,[sp,#0x28] store slot3 |
| `0x34498cc` | `e303022a` | `mov w3, w2` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · mov w3,w2 caller param |
| `0x34498d0` | `02048052` | `mov w2, #0x20` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · mov w2,#0x20 payload bytes (4 slots) |
| `0x34498d4` | `e1430091` | `add x1, sp, #0x10` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · add x1,sp,#0x10 4-slot array pointer |
| `0x34498d8` | `c0fc8252` | `mov w0, #0x17e6` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · mov w0,#0x17e6 event id |
| `0x34498dc` | `2cffff97` | `bl #0x344958c` | `0x3449800..0x3449c00`：`e7ee529955b2bfcc2e3c2c82efb0f286b7155208dcadabac82f91713e515f72f` | **VERIFIED** · bl #0x344958c event emitter |
| `0x34495b0` | `e0630079` | `strh w0, [sp, #0x30]` | `0x3449400..0x3449800`：`1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4` | **VERIFIED** · strh w0,[sp,#0x30] record+0 event id |
| `0x34495b4` | `bd928e97` | `bl #0x17ee0a8` | `0x3449400..0x3449800`：`1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4` | **VERIFIED** · bl #0x17ee0a8 |
| `0x34495b8` | `e0cb0039` | `strb w0, [sp, #0x32]` | `0x3449400..0x3449800`：`1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4` | **VERIFIED** · strb w0,[sp,#0x32] record+2 |
| `0x34495bc` | `f3cf0039` | `strb w19, [sp, #0x33]` | `0x3449400..0x3449800`：`1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4` | **VERIFIED** · strb w19,[sp,#0x33] record+3 (0x93/0x94) |
| `0x34495c0` | `f53700b9` | `str w21, [sp, #0x34]` | `0x3449400..0x3449800`：`1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4` | **VERIFIED** · str w21,[sp,#0x34] record+4 size=0x20 |
| `0x34495c4` | `f41f00f9` | `str x20, [sp, #0x38]` | `0x3449400..0x3449800`：`1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4` | **VERIFIED** · str x20,[sp,#0x38] record+8 pointer to 4-slot array |
| `0x34495c8` | `e1c30091` | `add x1, sp, #0x30` | `0x3449400..0x3449800`：`1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4` | **VERIFIED** · add x1,sp,#0x30 record pointer |
| `0x34495cc` | `e003132a` | `mov w0, w19` | `0x3449400..0x3449800`：`1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4` | **VERIFIED** · mov w0,w19 category 0x93/0x94 |
| `0x34495d0` | `ba958e97` | `bl #0x17eecb8` | `0x3449400..0x3449800`：`1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4` | **VERIFIED** · bl #0x17eecb8 generic dispatcher |
| `0x17eecb8` | `fd7bbca9` | `stp x29, x30, [sp, #-0x40]!` | `0x17eec00..0x17ef000`：`070e70e8739f71812a00f8df10cfb774255b3d294e9f9822e479401fdddb8df1` | **VERIFIED** · generic dispatcher prologue |
| `0x17eecd0` | `210440b9` | `ldr w1, [x1, #4]` | `0x17eec00..0x17ef000`：`070e70e8739f71812a00f8df10cfb774255b3d294e9f9822e479401fdddb8df1` | **VERIFIED** · ldr w1,[x1,#4] record size check |
| `0x17eecd4` | `02040051` | `sub w2, w0, #1` | `0x17eec00..0x17ef000`：`070e70e8739f71812a00f8df10cfb774255b3d294e9f9822e479401fdddb8df1` | **VERIFIED** · sub w2,w0,#1 category-1 |
| `0x17eece0` | `007862b8` | `ldr w0, [x0, x2, lsl #2]` | `0x17eec00..0x17ef000`：`070e70e8739f71812a00f8df10cfb774255b3d294e9f9822e479401fdddb8df1` | **VERIFIED** · ldr w0,[x0,x2,lsl#2] table 0x252f1a8 (zeros) |
| `0x17eecf4` | `01b046f9` | `ldr x1, [x0, #0xd60]` | `0x17eec00..0x17ef000`：`070e70e8739f71812a00f8df10cfb774255b3d294e9f9822e479401fdddb8df1` | **VERIFIED** · ldr x1,[x0,#0xd60] -> VA 0x1f830d60 beyond EOF |
| `0x17eecfc` | `20003fd6` | `blr x1` | `0x17eec00..0x17ef000`：`070e70e8739f71812a00f8df10cfb774255b3d294e9f9822e479401fdddb8df1` | **UNTESTED** · blr x1 runtime callback target UNTESTED |
| `0x17eed20` | `e01f40f9` | `ldr x0, [sp, #0x38]` | `0x17eec00..0x17ef000`：`070e70e8739f71812a00f8df10cfb774255b3d294e9f9822e479401fdddb8df1` | **VERIFIED** · ldr x0,[sp,#0x38] copy record+8 pointer only |
| `0x17eed44` | `22050035` | `cbnz w2, #0x17eede8` | `0x17eec00..0x17ef000`：`070e70e8739f71812a00f8df10cfb774255b3d294e9f9822e479401fdddb8df1` | **VERIFIED** · cbnz w2,#0x17eede8 payload pointer chaining |
| `0x17eede8` | `810640f9` | `ldr x1, [x20, #8]` | `0x17eec00..0x17ef000`：`070e70e8739f71812a00f8df10cfb774255b3d294e9f9822e479401fdddb8df1` | **VERIFIED** · ldr x1,[x20,#8] (payload slot2=Q2), bl 0x17f20c8 |

**有界事实（VERIFIED）**：`0x3447abc`  spilled 的是**指针值**（`T`），不是字段写入；`0x3447ae0` 以 `x1=sp+0x58` 传入 `0x34498b0`，后者仅把 3 个槽搬到 `[sp+0x18/0x20/0x28]`，`[sp+0x10]` 为 `0x3447280`（`fd7bbfa9 fd030091 02008052 010080d2 c0fb8252 afffff97`，发射 `0x17de`，窗 `0x3447000..0x3447400` SHA `f537261e20ed6654ee7b623da4c0acded1011b468a2c199c47029aa1b0cff873`）。故 4 槽数组布局为 `[回调, T, Q2, Q3]`：`T` 位于 **`+8`**、`Q2` 位于 **`+0x10`**、`Q3` 位于 **`+0x18`**。`0x34495c4` 把该数组指针存进记录 `+8`，`0x34495d0` 交给 `0x17eecb8`。`0x17eecb8` 查表 `0x252f1a8`（`0x40 B` 全零，窗 `0x252f000..0x252f400` SHA `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`）并 `blr x1`，其中 `x1` 来自 `VA 0x1f830d60`（**超出 98,672,640 B 基线文件末尾**，静态字节不可用）；`0x3448a00`/`0x34498b0`/`0x344e734` 的 4 字节绝对指针引用全镜像定向字节扫描均为 **0 命中**（无 CFG / 无运行期表恢复）。因此**发射侧到消费侧的跨函数指针恒等不可静态证达**。另复核 `0x17eede8` 下游 `bl #0x17f20c8`（`0x17f20c8 and w4,w1,#3; 0x17f20f4 ldrb w4,[x1,x3]; 0x17f20f8 strb w4,[x0,x3]`，窗 `0x17f2000..0x17f2400` SHA `f16c3df156a4beb8876acf6c91e883c50fde5afb19eb1dc86b92dddb0ba7ee58`）为 `memcpy(dst=x0, src=x1, len=w2)`：此处 `x0=queue_record+8` 为目的、`x1=payload_array` 为源，仅把指针值复制入队，**不向 `T` 写值**（**VERIFIED**）。

## 2. 消费侧 `0x344e734` 读/写分离与作者侧写者命中数

| VA | 原始字节 | 指令 | 窗（`<=0x400 B`）SHA256 | 分级 / 角色 |
|---|---|---|---|---|
| `0x3448ab0` | `c0fc8252` | `mov w0, #0x17e6` | `0x3448800..0x3448c00`：`0acd0cdb571611cc01c4cdcb89004dd315ead3117c1b7939aaa7e3c740f80e0b` | **VERIFIED** · mov w0,#0x17e6 consumer event compare |
| `0x3448ab4` | `5f00006b` | `cmp w2, w0` | `0x3448800..0x3448c00`：`0acd0cdb571611cc01c4cdcb89004dd315ead3117c1b7939aaa7e3c740f80e0b` | **VERIFIED** · cmp w2,w0 |
| `0x3448abc` | `60220091` | `add x0, x19, #8` | `0x3448800..0x3448c00`：`0acd0cdb571611cc01c4cdcb89004dd315ead3117c1b7939aaa7e3c740f80e0b` | **VERIFIED** · add x0,x19,#8 |
| `0x3448ac0` | `1d170094` | `bl #0x344e734` | `0x3448800..0x3448c00`：`0acd0cdb571611cc01c4cdcb89004dd315ead3117c1b7939aaa7e3c740f80e0b` | **VERIFIED** · bl #0x344e734 dispatch |
| `0x344e744` | `f30300aa` | `mov x19, x0` | `0x344e400..0x344e800`：`25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` | **VERIFIED** · mov x19,x0 (struct+8) |
| `0x344e748` | `000440f9` | `ldr x0, [x0, #8]` | `0x344e400..0x344e800`：`25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` | **VERIFIED** · ldr x0,[x0,#8] -> Q3 |
| `0x344e74c` | `1f0800b9` | `str wzr, [x0, #8]` | `0x344e400..0x344e800`：`25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` | **VERIFIED** · str wzr,[x0,#8] Q3 write zero |
| `0x344e760` | `740240f9` | `ldr x20, [x19]` | `0x344e400..0x344e800`：`25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` | **INFERENCE** · ldr x20,[x19] -> T=P+0x169a0 pointer |
| `0x344e764` | `800240b9` | `ldr w0, [x20]` | `0x344e400..0x344e800`：`25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` | **INFERENCE** · ldr w0,[x20] -> READ of P+0x169a0 |
| `0x344e768` | `1f080071` | `cmp w0, #2` | `0x344e400..0x344e800`：`25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` | **VERIFIED** · cmp w0,#2 |
| `0x344e770` | `1f0c0071` | `cmp w0, #3` | `0x344e400..0x344e800`：`25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` | **VERIFIED** · cmp w0,#3 |
| `0x344e778` | `1f140071` | `cmp w0, #5` | `0x344e400..0x344e800`：`25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` | **VERIFIED** · cmp w0,#5 |
| `0x344e780` | `1f100071` | `cmp w0, #4` | `0x344e400..0x344e800`：`25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` | **VERIFIED** · cmp w0,#4 |
| `0x344e86c` | `750640f9` | `ldr x21, [x19, #8]` | `0x344e800..0x344ec00`：`2accd9306088eeeaa2eb1a516a1a87c8885538278d6a576060dd1e47fd02c88a` | **INFERENCE** · case2: ldr x21,[x19,#8] -> Q2 pointer |
| `0x344e870` | `760a40f9` | `ldr x22, [x19, #0x10]` | `0x344e800..0x344ec00`：`2accd9306088eeeaa2eb1a516a1a87c8885538278d6a576060dd1e47fd02c88a` | **INFERENCE** · case2: ldr x22,[x19,#0x10] -> Q3 pointer |
| `0x344e9ac` | `40008052` | `mov w0, #2` | `0x344e800..0x344ec00`：`2accd9306088eeeaa2eb1a516a1a87c8885538278d6a576060dd1e47fd02c88a` | **VERIFIED** · case2: mov w0,#2 |
| `0x344e9b0` | `a00200b9` | `str w0, [x21]` | `0x344e800..0x344ec00`：`2accd9306088eeeaa2eb1a516a1a87c8885538278d6a576060dd1e47fd02c88a` | **VERIFIED** · case2: str w0,[x21] -> Q2[0]=2, NOT T |
| `0x344eb44` | `620a40f9` | `ldr x2, [x19, #0x10]` | `0x344e800..0x344ec00`：`2accd9306088eeeaa2eb1a516a1a87c8885538278d6a576060dd1e47fd02c88a` | **VERIFIED** · case5: ldr x2,[x19,#0x10]/x1,[x19,#8]/x0=x20 |
| `0x344eb50` | `45f5ff97` | `bl #0x344c064` | `0x344e800..0x344ec00`：`2accd9306088eeeaa2eb1a516a1a87c8885538278d6a576060dd1e47fd02c88a` | **VERIFIED** · case5: bl #0x344c064(x0=T,x1=Q2,x2=Q3) |
| `0x344eb58` | `610640f9` | `ldr x1, [x19, #8]` | `0x344e800..0x344ec00`：`2accd9306088eeeaa2eb1a516a1a87c8885538278d6a576060dd1e47fd02c88a` | **VERIFIED** · case4: ldr x1,[x19,#8]; mov x0,x20 |
| `0x344eb60` | `20f4ff97` | `bl #0x344bbe0` | `0x344e800..0x344ec00`：`2accd9306088eeeaa2eb1a516a1a87c8885538278d6a576060dd1e47fd02c88a` | **VERIFIED** · case4: bl #0x344bbe0(x0=T,x1=Q2) |
| `0x344c074` | `f30300aa` | `mov x19, x0` | `0x344c000..0x344c400`：`2253a1fd4a2e343d84c3d86bb36116a7079b8e7ae57fcd5aad3c05e10446e3bd` | **VERIFIED** · case5 callee: mov x19,x0 (T) |
| `0x344c078` | `f40301aa` | `mov x20, x1` | `0x344c000..0x344c400`：`2253a1fd4a2e343d84c3d86bb36116a7079b8e7ae57fcd5aad3c05e10446e3bd` | **VERIFIED** · case5 callee: mov x20,x1 (Q2) |
| `0x344c07c` | `f50302aa` | `mov x21, x2` | `0x344c000..0x344c400`：`2253a1fd4a2e343d84c3d86bb36116a7079b8e7ae57fcd5aad3c05e10446e3bd` | **VERIFIED** · case5 callee: mov x21,x2 (Q3) |
| `0x344c150` | `e0079f1a` | `cset w0, ne` | `0x344c000..0x344c400`：`2253a1fd4a2e343d84c3d86bb36116a7079b8e7ae57fcd5aad3c05e10446e3bd` | **VERIFIED** · case5 callee: cset w0,ne -> {0,1} |
| `0x344c154` | `00781f53` | `lsl w0, w0, #1` | `0x344c000..0x344c400`：`2253a1fd4a2e343d84c3d86bb36116a7079b8e7ae57fcd5aad3c05e10446e3bd` | **VERIFIED** · case5 callee: lsl w0,w0,#1 -> {0,2} |
| `0x344c158` | `800200b9` | `str w0, [x20]` | `0x344c000..0x344c400`：`2253a1fd4a2e343d84c3d86bb36116a7079b8e7ae57fcd5aad3c05e10446e3bd` | **VERIFIED** · case5 callee: str w0,[x20] -> Q2[0]={0,2}, NOT T |
| `0x344bbf8` | `f40300aa` | `mov x20, x0` | `0x344b800..0x344bc00`：`ada902867aa5243ad99cd298d81c74e0bfef382d776772b5e7af277b247e5641` | **VERIFIED** · case4 callee: mov x20,x0 (T) |
| `0x344bbfc` | `f30301aa` | `mov x19, x1` | `0x344b800..0x344bc00`：`ada902867aa5243ad99cd298d81c74e0bfef382d776772b5e7af277b247e5641` | **VERIFIED** · case4 callee: mov x19,x1 (Q2) |
| `0x344becc` | `750200b9` | `str w21, [x19]` | `0x344bc00..0x344c000`：`cde1965dc015e457ce10b1606f432fad8b4dc08a6e3f46b0f985347547fedd2d` | **VERIFIED** · case4 callee: str w21,[x19] -> Q2[0], NOT T |

**数值分派与写者判据（VERIFIED / INFERENCE）**：
- `0x344e760 ldr x20,[x19]` → `0x344e764 ldr w0,[x20]` → `0x344e768/770/778/780 cmp w0,#2/#3/#5/#4`：在 `0x344e734` 内，被比较的字来自 `x20` 指向对象；按 §1.1 的 4 槽数组布局，消费侧 `x19` 若为 `[回调, T, Q2, Q3]` 且传入的是 `+8`，则 `x20=T`，`x21=[x19,#8]=Q2`（case-2 `0x344e86c`、case-4/5 `0x344eb48/0x344eb58` 均一致），`x22/x8=Q3`。该**指针恒等属 INFERENCE**（`blr` 目标运行时填充），但函数内的 `ldr w0,[x20]` 与 `cmp #2/#3/#5/#4` 字节/指令本身为 **VERIFIED**。
- **作者侧写者命中数（目标 `T=P+0x169a0` / `0x4940588`，常量 `2`/`4`）＝ 0**（VERIFIED 有界）：`0x344e734..0x344f000`（3 个 `0x400 B` 窗）共枚举 **73** 条 store，其中**以 `x20`（=T 指针）为基址的 store 为 0 条**；`0x3447af0 mov w0,#2` 写 `ctx+0x33e0`，`0x3447ad0` 写 `ctx+0x3410`，均非 `T`。
- **正对照（相邻 `Q2` 写者，非目标）＝ 2 条常量 2 写者**：`0x344e9ac mov w0,#2; 0x344e9b0 str w0,[x21]`（`Q2[0]=2`，窗 `0x344e800..0x344ec00` SHA `2accd9306088eeeaa2eb1a516a1a87c8885538278d6a576060dd1e47fd02c88a`）；`0x344c150 cset w0,ne; 0x344c154 lsl w0,w0,#1; 0x344c158 str w0,[x20]`（case-5 被调内 `x20=Q2`，值域 `{0,2}`，窗 `0x344c000..0x344c400` SHA `2253a1fd4a2e343d84c3d86bb36116a7079b8e7ae57fcd5aad3c05e10446e3bd`）。另有 `0x344becc str w21,[x19]`（case-4 被调内 `x19=Q2`，值非固定 2/4，窗 `0x344bc00..0x344c000` SHA `cde1965dc015e457ce10b1606f432fad8b4dc08a6e3f46b0f985347547fedd2d`）。三条均写 `Q2`，与 `T` 指针分离；证明本轮检测器非失效。

## 3. `2/3/5/4` 分派与 `0x4940588` 读取集合 `{2,4}` 的数据流判定

| 命题 | 等级 | 依据 |
|---|---|---|
| `0x344e734` 的 `cmp #2/#3/#5/#4` 消费的是 `[x20]` 的 u32 字，非立即数巧合 | **VERIFIED（函数内）** | `0x344e764 ldr w0,[x20]` 直连 4 条 `cmp`；同窗 `0x344e400..0x344e800` SHA `25d88aa3f3be6c46558fb8fdc38654e60681cfeb720775f833dbcc5b3ab3c77a` |
| `x20` 即 `0x3447abc` 形成的 `T=P+0x169a0`，从而 `2/3/5/4` 与 `0x4940588` 的 `{2,4}` 读取集合存在可证数据流 | **INFERENCE / 未完全闭合** | §1.1 的 4 槽布局 `[回调,T,Q2,Q3]` 与消费侧 `x19/x20/x21/x22` 槽位严格吻合；但 `0x17eecb8` 的 `blr` 目标位于超出文件末尾的 `0x1f830d60`，且 `0x3448a00` 无静态指针引用，跨函数恒等不可静态证达 |
| `2`/`3`/`5`/`4` 分派内部存在向 `T`（`0x4940588`）写 `2` 或 `4` 的作者侧静态写者 | **0 命中（VERIFIED 有界）** | §2：73 条 store 中 `x20` 基址 0 条；两处常量 `2` 写者均指向 `Q2` |
| 命名 AF/追焦状态机、输出补丁地址或刷写建议 | **不可闭合 / 禁止** | 官方符号 0、可核验 `%` 格式字符串 0、绑定 `2`/`4` 的枚举名表 0；业务归属 UNTESTED |

**结论**：`0x344e734` 的 `2/3/5/4` 数值分派与 `{2,4}` 读取集合**在结构/槽位层面存在一致的有界读侧数据流（INFERENCE），但不是数值巧合，也尚未跨 `blr` 静态闭合**；作者侧常量 `2`/`4` 写者沿本链**未命中**（0 条）。因此**数据流未闭合、命名不可闭合、门禁不变**。

## 4. 唯一下一步（仅静态、有界）

在保持 `<=0x400 B` 窗、不建全局 CFG、不命名 AF/追焦状态机的前提下，针对 `0x17eecb8` 的运行时 `blr` 回调与 `0x3448a00` 处理器之间的**静态可核验桥接**（事件队列表/回调注册写者，或官方符号/映射、可核验格式字符串）做有界溯源，以判定 `x20=T` 的跨函数恒等与 `2`/`4` 作者侧写者；在此之前保持 UNTESTED 与冻结，不输出补丁地址、不触真机或原件。

## 5. 本轮产物与纪律

目录 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r59_author_closure/`：`r59_win.py`、`r59_chain_disasm.out.txt`、`r59_dispatch_disasm.out.txt`、`r59_dispatch_b.out.txt`、`r59_consumer_pre.out.txt`、`r59_helpers.out.txt`、`r59_author_closure.py`/`.json`/`.out.txt`、`r59_mkdoc.py`。新增本文；未改 `docs/116`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`、旧文档、基线镜像或 GitHub 仓库；无模拟器、补丁、打包或真机操作。
