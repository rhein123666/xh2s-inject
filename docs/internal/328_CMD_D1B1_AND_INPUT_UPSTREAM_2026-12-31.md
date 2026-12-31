# 328 — `0xd1b1` 静态物化与输入上游有界回溯（2026-12-31）

> 性质：STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；每窗 ≤0x400 B，不建全镜像无界 CFG；不跑模拟器、不补丁/打包/写 SD/触真机或原件、不改旧文档/116/状态文件、不提交或推送 GitHub、不生成图片。有界 0 命中 ≠ 运行期无写者；不命名业务语义；严禁强行闭合 `0x1803ba0`。
> 基线只读：`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，VA==文件偏移；Python 3.13 + Capstone 5.0.7，本轮复核 SHA 一致。
> 承接：`docs/326_CMD_SLOT_INPUT_WRITERS_2026-12-30.md` §6 唯一下一步；共同链 `adrp #0x29c3000 + #0x100 + #0x18,lsl #12 = 0x29db100 → +#0x1acc = 0x29dcbcc`。
> 脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r36_cmd_upstream/`（`s1_upstream.py/.out.txt`、`s2_chain.py/.out.txt`；新建前已核对 docs/328 同名不存在）。分级：VERIFIED=有界静态可证、CONFLICT=与既有记录冲突、UNTESTED=有界未覆盖/不可证。

## 1. 有界扫描口径（≤0x400 B 窗）

- 全镜像 4 B 对齐原始位模式预筛 24,668,160 个 32-bit word：命中 185 条「对 5 个槽偏移 `0x9d4/0x9d8/0x9e0/0x9e8/0x9f8` 的无符号缩放存储」→ 116 个 ≤0x400 B 窗；MOVZ/MOVN/MOVK imm16 ∈ {`0xd1b1`,`0x2e4e`} → 1 个窗；ADRP 页计数复核 `0x28f5000`=256、`0x29dc000`=11、`0x29c3000`=36103（`s1_prefilter.out.txt`）。
- 线性追踪 ≤0x400 B 窗内寄存器常量传播（`adrp`/`adr`/`mov`/`movz`/`movk`/`movn`/`add`/`sub`），共解析 74 个焦点窗 + 117 个候选窗 = 191 个窗（VERIFIED_STATIC，仅窗内线性，非全镜像 CFG；`s2_focus_hit.out.txt`、`s3_store_slot.out.txt`）。

## 2. `[0x28f59d4/0x28f59d8/0x28f59e0/0x28f59f8]` 外部接口回溯（VERIFIED_STATIC / 有界）

- 窗 `[0x2f0b800,0x2f0bc00)`（1024 B）SHA `ca2999e57c0b92aa4307b225d953877d6ec6bdd406edc8896c80bd50b03fb16b`：4 处 STRH 上游仅为同窗 LDR 邻槽，未见 `0xd1b1` 常量或字面量：
  - `0x2f0baa0 ldr w1,[x1,#0x9d8]` `21d849b9` → `0x2f0baa8 strh w1,[x0,#0x1acc]` `01983579`（前 `cmp w0,#0x80ae`，`0x2f0ba88 mov w1,#0x80ae` `c1159052`）；
  - `0x2f0baf0 ldr w1,[x1,#0x9d4]` `21d449b9` → `0x2f0baf8 strh w1,[x0,#0x1acc]` `01983579`；
  - `0x2f0bacc ldr w2,[x2,#0x9f8]` `42f849b9` → `0x2f0bad0 strh w2,[x1,#0x1acc]` `22983579`（前 `cmp w0,#0x80b0`，`0x2f0bab0 mov w1,#0x80b0` `01169052`）；
  - `0x2f0bb10 ldr w2,[x2,#0x9e0]` `42e049b9` → `0x2f0bb14 strh w2,[x1,#0x1acc]` `22983579`。
- 256 个 `ADRP #0x28f5000` 窗内，解析到 `0x28f5000` 的槽访问共 40 条 `LDR`/`LDRB`、0 条 `STR*`；全镜像 117 个候选窗的 181 条槽存储中解析到 `0x28f5000` 者 **0 条**，其余基址为 `0x28ad000/0x299c000/0x285f000/0x258b000/0x2936000/0x3e4f000/0x4c92000/0x4fcc000` 等其它页（VERIFIED_STATIC / 有界）。
- 接口窗邻域 `[0x2f00000,0x2f30000)` 内 4 处 BL 指向 `0x2f0bb28`：`0x2f0c264 31feff97`、`0x2f0c35c f3fdff97`（窗 `[0x2f0c000,0x2f0c800)` SHA `e658eb96f0e3a1000d7a9dc62cada85e4f80b6ff913d3568eb6b85ee14b016cc`）；`0x2f0c4f4 8dfdff97`、`0x2f0c758 f4fcff97`（窗 `[0x2f0c400,0x2f0c800)` SHA `bba311ad4da29a694cd35a18428408cc51f8dc98d54c5c10a89f21771cffd884`）；两窗内对 5 槽的 STR 均 0 命中（VERIFIED_STATIC / 有界）。

## 3. `0x29dcc70` 半字表写者与 `0x2f2b2f8` 链（VERIFIED_STATIC / 有界）

- `ADRP #0x29dc000` 11 处复核：`0x163422c`、`0x2ed33c8`、`0x2ef1a8c`、`0x2ef1a98`、`0x2f17a10`、`0x2f2425c`、`0x2f2428c`、`0x2f242f0`、`0x2f24314`、`0x2f26064`、`0x2f2b2f8`（`s5_adrp29dc.out.txt`）；11 窗内除栈帧存储外，对 `0x29dc000` 页/半字表基址的存储 **0 条**。
- 窗 `[0x2f2b000,0x2f2b400)` SHA `072345f9e3d922f60949993f7bb2ed8991dff9f2637157e039b3a8066de4fd97`：`0x2f2b2f8 adrp x20,#0x29dc000` `94d5ffb0` → `0x2f2b384 ldrh w2,[x20]` `82024079` → `0x2f2b388 strh w2,[x19,#0x1acc]` `629a3579`；另 `0x2f2b328 mov w22,#0xd181` `36309a52`、`0x2f2b364 strh w27,[x19,#0x1acc]` `7b9a3579`（旧值回写）、`0x2f2b394 mov w0,#0xd235` `a0469a52`。`0xd181`/`0xd235` 均非 `0xd1b1`；该链读出半字表项而非写入表，且窗内无 `0xd1b1` 物化。
- 表窗 `[0x29dcc00,0x29dd000)` SHA `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`：全 1024 B 非零字节 0 个、`0xd1b1` 半字 0 个（`s5_table_data.out.txt`）；191 个线性追踪窗内对 `0x29dcc00..0x29dd000` 的存储 0 条（VERIFIED_STATIC / 有界；运行期写入仍 UNTESTED）。

## 4. `0xd1b1` 静态物化检验（UNTESTED：有界 0 命中）

- 全镜像 MOVZ/MOVN/MOVK imm16 ∈ {`0xd1b1`,`0x2e4e`} 仅 1 处原始字：`0x5a97080` `12a5c9d0`（`movn x16,#0x2e4e`，64-bit 结果 `0xffffffffffffd1b1` ≠ `0xd1b1`，且所在窗 `[0x5a97000,0x5a97400)` SHA `ecbb56ee62f107ca9a5010341007de32ee20e30d02f0508d1501c447858efb54` 线性解码不落合法指令流）；191 窗线性传播最终值为 `0xd1b1` 的寄存器 **0 条**（VERIFIED_STATIC / 有界）。
- 全镜像 `b1 d1` 字节对 105 处，其中 4 B 对齐低 16 位恰为 `0xd1b1` 者 14 处（多数为 BL 等指令字）；3 处精确 32-bit 字面量 `0x0000d1b1`：`0x35c47c8`（窗 `[0x35c4400,0x35c4800)` SHA `af2e9aecfae9fdb3253ffd4059b4a4b88a5aa121eb25495af9c00342a412b213`）、`0x35c9e64`（窗 `[0x35c9c00,0x35ca000)` SHA `859b65edc2d543df21ca8ded0f43a2c7ae3e6a6b5f99900d78c52c18dab613af`）、`0x3770d94`（窗 `[0x3770c00,0x3771000)` SHA `674906b9bfb7c7e351d5c1ee07e0c1fcae1dc53192abfa4781efc8b3e98acfee`）；各 ±0x4000 B 有界邻域（各 32 窗）内 LDR literal 指向三者者 **0 条**（UNTESTED，超出该邻域未扫描）。
- 结论：**有界静态不能物化 `0xd1b1`**；`0xd1b1` 仍仅系 docs/324 N3 的 `0xd001+432` 跳表索引与 `0x36afb3c` 索引 432 halfword `0x02ac` 的条件绑定（窗 `[0x36afb3c,0x36afb73c)` SHA `a16d9671d07d79859598a3656fd1d4629170c95ae6482efeafe26bc0a5343f95`），非静态赋值。

## 5. `[0x28f59e8]` 指针槽与 17 B ASCII 串写者（UNTESTED：有界 0 命中）

- 全镜像候选窗中「偏移恰 `0x9e8`」存储共 36 条，解析到 `0x28f5000` 者 **0 条**；已证其它页示例：`0x160ede4 str w19,[x0,#0x9e8]` `13e809b9`（窗 `[0x160ec00,0x160f000)` SHA `433e8e47e8bdf7586df9d4680fe5bf98767e8dbbba54ba65d99c86b1cffb5e0a`，基 `0x299c000`）、`0x185f630 str x0,[x1,#0x9e8]` `20f404f9`（窗 `[0x185f400,0x185f800)` SHA `2979a8846950b24058b4c9376a7bf747b7a48fb3947262bd57dec38b5121263e`，基 `0x258b000`）、`0x58d7eb4 str w0,[x1,#0x9e8]` `20e809b9`（窗 `[0x58d7c00,0x58d8000)` SHA `73419496a2ef80185e3098005765541553968faec2a1b7e44b4d8d7dbb4cd0b3`，基 `0x4fcc000`）。
- 5 条基址未在窗内解析（`bval None`），维持 UNTESTED：`0x1663c00 str x0,[x19,#0x9e8]` `60f604f9`（窗 `[0x1663c00,0x1664000)` SHA `03875040246bdbf806ddd2d169759e712c3eb03c3006455184eea78de2140f87`）；`0x313bc88 str wzr,[x0,#0x9e8]` `1fe809b9`、`0x313bcb4` 同字节（窗 `[0x313bc00,0x313c000)` SHA `8c755b31d1d89f47704e8538eee10869c765f063a5bf895489407c68a5f30897`，附近 ADRP 为 `#0x41d2000`）；`0x313dae4 str w23,[x0,#0x9e8]` `17e809b9`、`0x313db4c` 同字节（窗 `[0x313d800,0x313dc00)` SHA `463f09b8390044383863c6e5ae52f108fcb3c2af05d386df945ebb4fa74fe2b2`，附近 ADRP 为 `#0x41dc000/#0x41dd000`）。三窗及其 ±0x400 B 邻域均未见 `ADRP #0x28f5000`。
- 索引存储补充：74 个焦点窗（含 256 处 `ADRP #0x28f5000` 窗集、11 处 `ADRP #0x29dc000` 窗、接口窗与消费窗）内，基址解析到 `0x28f5000`/`0x29dc000`/`0x29dcc70` 的 `STR*` **0 条**（含寄存器索引/预 Post-index 形式；`s6_store_to_target_base` 空）。
- 全镜像按 ≤0x400 B 连续窗检索 17 B ASCII 正则 `[0-9A-Fa-f]{10},[0-9A-Fa-f]{4},\0`：**0 命中**。消费端窗 `[0x2f24c00,0x2f25000)` SHA `e1d9ca5d9870836f6afba9c8b7a3049ceefd4141a1caa93c241821d8e5b713c8`：`0x2f24c4c ldr x1,[x0,#0x9e8]` `01f444f9`、`0x2f24c58 add x0,sp,#0xc8` `e0230391`、`0x2f24e04 ldr x19,[x0,#0x9e8]` `13f444f9`；拷贝/逗号解析窗 `[0x2f08c00,0x2f09000)` SHA `9266e5f2dc85170e271bd80e15fba04ae03e1b515fae42854be9b6a2ec14084c`：`0x2f08da0 ldrb w0,[x1,#2]` `20084039`、`0x2f08f90 cmp w3,#0x2c` `7fb00071`（逗号 `0x2c` 比较）、`0x2f08fcc cmp w1,#9` `3f240071`；即串由 `[0x28f59e8]` 外部指针消费，有界窗内未见串生产写者；判定 **UNTESTED**（有界 0 命中 ≠ 运行期无写者）。

## 6. 门禁与计数复核

- **能否物化 `0xd1b1`**：有界静态 **不能**（191 窗线性传播 + 全镜像 MOVZ/MOVN/MOVK 位模式预筛 0 物化；3 处精确字面量无 ±0x4000 B 邻域 LDR literal）；维持 CONDITIONAL_UNPROVEN。
- **指针槽 / 17 B 串写者**：`[0x28f59e8]` STR 有界 0 命中（36 条 `0x9e8` 存储解析到 0x28f5000 者 0 条，5 条基址未解析）；17 B ASCII 静态字面量全镜像 0 命中；均 **UNTESTED**，不可证达可控输入写该串。
- **222 排他 / 1 有界未证达（`0x1803ba0`）：无变化**；未新增排他项，未证达 `0x1fdd3/4` 运行时写入；CONFLICT **+0**（与 docs/326 一致，仅扩大有界覆盖）。
- **G4 门禁：无变化** —— `0x1fdd3/0x1fdd4` 运行时写入与持久化/菜单归属 NOT VERIFIED；业务命名 INFERENCE；G3 FAIL、G4 BLOCKED；真机 NOT TESTED。
- 本轮仅新增有界静态证据与 docs/328，未修改旧文档/116/状态文件，未提交或推送 GitHub，未触真机或原件，未生成图片。

## 7. 唯一下一步（精确地址与窗口）

- 在同等 STATIC ONLY / ≤0x400 B 有界口径下，对 §5 的 5 条基址未解析 `0x9e8` 存储（`0x1663c00`、`0x313bc88`/`0x313bcb4`、`0x313dae4`/`0x313db4c`）与 §4 的 3 处 `0x0000d1b1` 字面量（`0x35c47c8`、`0x35c9e64`、`0x3770d94`）做跨窗函数入口级有界参数回溯（每跳 ≤0x400 B，记录调用点窗 SHA），检验是否存在多步非 ADRP 合成把外部输入写到 `[0x28f59e8]` 或把 `0xd1b1` 送入 `[0x29dcbcc]`；在此之前维持 222/1、G3 FAIL、G4 BLOCKED、真机 NOT TESTED，不命名业务语义、不闭合 `0x1803ba0`。
