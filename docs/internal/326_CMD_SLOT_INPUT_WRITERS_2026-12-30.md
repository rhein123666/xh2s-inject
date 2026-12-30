# 326 — 命令码槽与输入结构指针写者定点有界追查（2026-12-30）

> 性质：STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；每窗 ≤0x400 B，不建全镜像无界 CFG；不跑模拟器、不补丁/打包/写 SD/触真机或原件、不改旧文档/116/状态文件、不提交或推送 GitHub、不生成图片。有界 0 命中 ≠ 运行期无写者；不命名业务语义。
> 基线只读：`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，VA==文件偏移；Python 3.13 + Capstone 5.0.7；本轮复核 SHA 一致。
> 承接：`docs/324_1803BA0_ENTRY_CLOSURE_2026-12-30.md` §5 与 `docs/314_FFBOOT_DYNAMIC_WRITERS_R3_2026-12-30.md` §1。
> 脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r35_cmd_writers/`（`s1_slots.py/.out.txt`、`s2_focus.py/.out.txt/.json`、`s3_writers.out.txt`、`s4_extra.out.txt`、`mk326.py`）；新建前已核对 docs/326 同名不存在。

## 1. ADRP 页普查与两槽写者判定（VERIFIED_STATIC / 有界）

- 全镜像按 0x400 B 连续只读窗、4 B 对齐原始位模式 `(w & 0x9f000000)==0x90000000` 解码 ADRP 页（`s2_focus.out.txt`）：`ADRP #0x29db000` **0 条**；`ADRP #0x29dc000` **11 条**（`0x163422c`、`0x2ed33c8`、`0x2ef1a8c`、`0x2ef1a98`、`0x2f17a10`、`0x2f2425c`、`0x2f2428c`、`0x2f242f0`、`0x2f24314`、`0x2f26064`、`0x2f2b2f8`；Capstone 逐条复核 `0x2f2b2f8 adrp x20,#0x29dc000`）；`ADRP #0x28f5000` **256 条**；`ADRP #0x29c3000` **36103 条**；`ADRP #0x28f4000`/`#0x28f6000` 均 **0**。注：docs/314 §1 R3-1.3 记「`ADRP #0x29db000` 11 条」，本轮 Capstone 复核对应页为 `0x29dc000`（页标签偏移 0x1000），11 条计数一致。
- **① 命令码槽 `[0x29dcbcc]`（16 位 `ldrh`）存在静态可证 STRH 写者（新的正向证据，非 0 命中）**：均走非 ADRP 多步链 `adrp #0x29c3000` → `add #0x100`（`0x29c3100`）→ `add #0x18,lsl #12`（`0x29db100`）→ `+#0x1acc` = `0x29dcbcc`。窗 `[0x2f0b800,0x2f0bc00)`（1024 B）SHA `ca2999e57c0b92aa4307b225d953877d6ec6bdd406edc8896c80bd50b03fb16b`（`s3_writers.out.txt`）：
  - `0x2f0baa8 strh w1,[x0,#0x1acc]`（`01983579`），`w1=[0x28f59d8]`（`0x2f0ba9c adrp x1,#0x28f5000` + `0x2f0baa0 ldr w1,[x1,#0x9d8]`），前 `cmp w0,#0x80ae`；
  - `0x2f0baf8 strh w1,[x0,#0x1acc]`（`01983579`），`w1=[0x28f59d4]`（`0x2f0baf0 ldr w1,[x1,#0x9d4]`）；
  - `0x2f0bad0 strh w2,[x1,#0x1acc]`（`22983579`），`w2=[0x28f59f8]`（`0x2f0bacc ldr w2,[x2,#0x9f8]`），前 `cmp w0,#0x80b0`；
  - `0x2f0bb14 strh w2,[x1,#0x1acc]`（`22983579`），`w2=[0x28f59e0]`（`0x2f0bb10 ldr w2,[x2,#0x9e0]`），随后 `str w1,#1,[x0+0x14<<12,#0x2c48]`。
  - 窗 `[0x2f2b000,0x2f2b400)`（1024 B）SHA `072345f9e3d922f60949993f7bb2ed8991dff9f2637157e039b3a8066de4fd97`：`0x2f2b31c..0x2f2b324` 物化同一 `x19=0x29db100`，`0x2f2b380 ldrh w27,[x19,#0x1acc]` → `0x2f2b388 strh w2,[x19,#0x1acc]`（`629a3579`，`w2=ldrh [x20]` 来自 `0x29dcc6e/0x29dcc70` 起半字表，`w22=0xd181`、`cmp w0,#0xd235` 过滤；`0x2f2b364 strh w27,[x19,#0x1acc]` 回写旧值）；`0x2f2b2f8 adrp x20,#0x29dc000` + `#0xc6e` 指向该表基址。表窗 `[0x29dcc70,0x29dd070)` 1024 B SHA `5f70bf18a086007016e948b04aed3b82103a36bea41755b6cddfaf10ace3c6ef`（落盘全 0，0 处 `0xd1b1`）。
- **① 判定**：`0x29dcbcc` 写者由「有界 0 命中」更正为「**已定位 6 处 STRH 写者**」（4 处来自 `[0x28f59d4/8/e0/f8]` 邻槽，2 处来自半字表/旧值回写）；但其中**未见 `0xd1b1` 静态赋值**：`0xd1b1` 仍仅在 docs/324 N3 的 `0xd001+432` 跳表索引与 `0x36afb3c` 索引 432 halfword `0x02ac` 处绑定（窗 `[0x36afb3c,0x36afb73c)` SHA `a16d9671d07d79859598a3656fd1d4629170c95ae6482efeafe26bc0a5343f95`，`0xd1b1` 字面量 0 命中）。docs/314 R3-1.1/1.3 与 docs/324 §3 的「命令码槽写者有界 0 命中」仅在其既有 ADRP+ADD 短传播与 28 个 BL 调用者窗范围内成立，未覆盖上述多步 ADD 链；属范围性更正（CONFLICT +1，不改旧文档）。
- **② `[0x28f59e8]` 指针槽：123 个 ≤0x400 B 窗（含 256 处 `ADRP #0x28f5000` 对应窗集与 `0x2f2c260` 分发及 28 调用者相关窗）内仅见 `LDR` 40+ 处，`STR/STRB/STRH/STP` **0 命中**；邻槽 `[0x28f59d4/8/e0/f8]` 在 256 个 `ADRP #0x28f5000` 窗内 STR **0 命中**（`s4_extra.out.txt`）。**17 B ASCII 字串路径**：`0x2f24c4c ldr x1,[0x28f59e8]` → `0x2f24c58` `x0=sp+0xc8`、`w2=0xffffffb1` → `bl #0x2f08f3c`（带双 NUL 检查拷贝）是消费端；字串写入源在上游输入结构，本轮有界窗内 17 B ASCII `[0-9A-Fa-f]{10},[0-9A-Fa-f]{4},\0` 静态字面量 0 命中（承接 docs/314 R3-1.3）。判定 **UNTESTED**（有界 0 命中 ≠ 运行期无写者，不可证达可控输入写 17 B 串）。
- **② 28 处 `0x2f2c260` BL 调用者 `x20=[0x28f59e8]` 写者**：`0x2f2c278 ldr x20,[x0,#0x9e8]`（窗 `[0x2f2c260,0x2f2c660)` SHA `831daf25c36180252906d93e85e3c82a2fb69669f4dc2a06635a1b577425856b`）及 28 调用者窗内对两槽的 STR 均 **0 命中**，与 docs/314 R3-1.2/1.4 一致；`x20` 仅于 `0x2f2c3e0` 作 `0x17f2454` 只读比较入参。

## 2. `0xd1b1` 与 `0x1fdd3` 条件链可达性（CONDITIONAL_UNPROVEN）

- 静态条件链保持完整且未闭合：`[0x29dcbcc]==0xd1b1` → `0x2f2c260` 跳表 `0x2f2cdfc bl #0x2f24be0`（窗 `[0x2f2cc00,0x2f2d000)` SHA `53e2e8dcee91c244d0005f905c75f1935fcaaca9253d19504130ec331f6bb94c`）→ `0x2f24be0` 相等门（`[0x28f59e8]` 串前两组字段 == `[0x29e3584]`/`[0x29e3588]`，窗 `[0x2f24be0,0x2f24fe0)` SHA `714af7ccfabd8d6b2e0e5c1f8e6cb5d8f70ff74667ada3e5f9c1a5a7bebba7c4`）→ `0x2f24d18 bl #0x1803b64` → `0x1803ba0 bl #0x17baba4`（`strb w20,[x19,w0,uxtw]`，`x19=[0x23dbc30]`，`w0=B+k`）。
- 本轮新增写者仅证明**命令码槽可由 `[0x28f59d4/8/e0/f8]` 与半字表写入**，但两处来源的值均无静态 `0xd1b1` 物化；而 `[0x28f59e8]` 指针槽仍无静态写者。故 `0x1803ba0` 仍**不可静态排他亦不可静态证达**，不命名业务语义，不将「有界 0 命中」表述为全局不存在。

## 3. 门禁与计数复核

- **222 排他 / 1 有界未证达（`0x1803ba0`）：无变化**；未新增任何排他项，未证达 `0x1fdd3/4` 运行时写入。
- **G4 门禁：无变化** —— `0x1fdd3/0x1fdd4` 运行时写入与持久化/菜单归属 NOT VERIFIED；业务命名 INFERENCE；G3 FAIL、G4 BLOCKED；CONFLICT 本轮 +1（旧「命令码槽写者有界 0 命中」的范围性更正，不改旧文档）；真机 NOT TESTED。
- 本轮仅新增有界静态证据与 docs/326，未修改旧文档/116/状态文件，未提交或推送 GitHub，未触真机或原件，未生成图片。

## 4. 唯一下一步（精确地址与窗口）

- 在同等 STATIC ONLY / ≤0x400 B 有界口径下，对已定位的 6 处 `0x29dcbcc` STRH 写者上游来源做一层定点回溯：① `[0x28f59d4]`/`[0x28f59d8]`/`[0x28f59e0]`/`[0x28f59f8]` 的外部/运行期写入接口（窗 `[0x2f0b800,0x2f0bc00)` SHA `ca2999e5...` 与 256 处 `ADRP #0x28f5000` 窗）；② `0x2f2b300` 半字表 `0x29dcc70` 的写者及 `0x2f2b2f8` 链（`0x29dc000` 页 11 处 ADRP 窗），检验能否静态物化 `0xd1b1`；③ `[0x28f59e8]` 指针槽同源外部写入与 17 B ASCII 串写入路径。在此之前维持 222/1、G3 FAIL、G4 BLOCKED、真机 NOT TESTED。
