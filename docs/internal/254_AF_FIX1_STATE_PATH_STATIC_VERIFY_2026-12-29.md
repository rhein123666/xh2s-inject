# 254 · AF/追焦 `0x3328500` 状态路径静态复核（v7.30，STATIC ONLY）

**证据分级：STATIC ONLY；real X-H2S NOT TESTED。** 仅使用只读固件原始字节、Capstone 静态反汇编与项目文档；未运行模拟器、未接实机或存储卡、未改固件/DAT 原件、无刷写路径。全部结论限定于 **Fujifilm X-H2S firmware v7.30（APP base `0x2CCA000`, OS base `0x1421000`）**；7.31 与外部机型地址未参与、不可平移。

## 0. 工具链与切片哈希（VERIFIED / 原始字节）

实际核验路径：`E:/AIWorkspace/cache/Python313/python.exe` + `PYTHONPATH=E:/AIWorkspace/cache/pylibs`（Capstone 5.0.7）；旧笔记中的 `C:/Python313/python.exe` 与 Ghidra CLI 不可用，故仅以原始字节 + CFG/有界线性反汇编取证，不以反编译伪码替代。输入：`E:/AIWorkspace/cache/tmp/f12_audit_730/stream-00840274_app.bin`、`stream-00840274_os.bin`。

| 切片 | 长度 | SHA256 |
|---|---|---|
| dispatcher `0x32a0b70` | `0xf0` | `26060ec0a0d43c3db3868ca6191a507b8a66f1c8490a937171c0f14abd98b7b8` |
| `0x3328500` | `0x70` | `0c4a5926f8a4f7fb73f60f645e2104a96cb25d6d84b3f41a76f70ce37584a268` |
| caller1 `0x32e0a5c` | `0x500` | `da0f0bc1d7990ad9d0ded74305663c8ca21615a350ef511eeab4ca5c1f059b60` |
| caller2 `0x33275b8` | `0x140` | `635fb5760af08e22dec341885a84e7bb839b95f4a9460539c2fd3428ec276a8f` |
| row27 w19 switch `0x32a6b8c` | `0x2b0` | `f0e39a151eda4e1fe466d2a0f7f7d6628d1df6d7cedddd795877c43a10bac9bb` |
| row32 w19 switch `0x32a7468` | `0x278` | `c774b46a896f2bce255c6ecb4bce56baaa61b2fc4d7548eca5e0c48d988f57bc` |
| row27 record `0x3786e50` | `0x240` | `15d3641fe57d2d40f5bf787d7f3ac066d20873df73c8323360be2fd6ef635d76` |
| row32 record `0x3784598` | `0x110` | `4eb8615b558e6e84e713a2859a822c9bc4436fb94b43ebde43df1729cdb2e3b8` |
| P1 table `0x3787090` | `0x188` | `42cb855455621c818e43df6cc0bd97b1f8613d80c4a4e82a149b76c81dbebd8d` |
| P2 table `0x37846a8` | `0xf0` | `c2c9d9a87388c0ecece107a7c3f4e4d06d8491a6c104705d6808199192ae08f7` |

## 1. 索引约定勘误（VERIFIED / 静态字节 + 反汇编）

`0x32a0b70` 以 `x2=[x25+b0*8]`，`w0=b0` 直接做硬件表索引，无 `+0x18` 偏移。以硬件表 `0x3787090`(P1)/`0x37846a8`(P2) 计：
- P1 三个 handler 锚点 **P1[17]=`0x32c0b38`、P1[21]=`0x32c0c6c`、P1[27]=`0x32c10c0`**；因 `0x3787090`/`0x3787098` 两个前导 qword 为零，从首个有效指针 `0x37870a0` 起计为 16/20/26。
- P2 锚点 **P2[18]=`0x32c2da0`、P2[22]=`0x32c2e84`**；从首个有效指针起计为 17/21。
- **订正**：旧笔记的 14/18/24 与 15/19 与上述两套口径均差 2（来源口径未在静态字节中证实，INFERENCE）；后续不得与 17/21/27、18/22 混用。

## 2. `0x3328500` 的角色：无静态可见调用者（VERIFIED / CFG + bounded linear）

- **callees（CFG 可达）**：仅 `bl 0x185bd9c`（OS 侧日志/输出装配）与条件 `bl 0x185c890`（memset，`w0(u16)==0xffff` 分支）；无任何分支进入 `0x32a0b70`，不读写 w19/w27 表。
- **callers**：APP+OS+LAZY+PARAM 全段对齐扫描 `bl 0x3328500` **0 命中**，也无 ADRP+ADD/文字池/数据指针引用。与 docs/248、docs/249 的「父函数调用 `0x3328500` 打印状态」说法相反：该函数是诊断快照读取/记录入口（读取并重排 4 个词，标签指向 `0x378a7a8` 的 "SACLAC"），**不构成 AF 状态转移边**。**INFERENCE**：可能经运行时间接指针/调试路径调用，静态不可证实。

## 3. caller1 / caller2 的门控作用（VERIFIED / 静态字节 + 反汇编）

两者均不写 w19/w27 表、不调 `0x32a0b70`；是父块写 w27 之后调用的「事件发射/判定」子程序。
- **caller1 `0x32e0a5c`**：`0x32e0b54 strb w0,[x19,#0x16c]` 取 `bl 0x345dd48` 结果，为 0 时写 `u8[0x4c136cc]`；两处 `cmp w0,#2`（`0x32e0bec`/`0x32e0cf4`）门控末端 `bl 0x345aeec`（事件 `0x17d1` 发射包装）。直接 BL 调用者 3 处（`0x32c0b30`、`0x32c0c64`、`0x32c10b8`），均 preceded by `w27[27]=6`（`strh w1,[x0,#0x9e]`）。
- **caller2 `0x33275b8`**：直接 BL 调用者 2 处（`0x32c2d98`、`0x32c2e7c`），均 preceded by `w27[32]=3`（`strh w1,[x0,#0xa8]`），为 row32 w27 成功写入后的收尾判定。
- **订正成立**：docs/249 对父块「链式进入 P1/P2」的纠正成立。真实路径为：上游条件 → 父块写 `w27[row]` → caller1/2 判定并发射事件（或继续）→ w19 switch 写 `w19[row]` 并调用 `0x32a0b70`。

## 4. w19 表的 CFG 验证：两个 switch（VERIFIED / 静态字节 + 反汇编）

- row27 全部 19 处 `strh w19,[0x4af3f6e]` 集中在单一函数 **`0x32a6b8c`**（`..0x32a6e3c`），写后 `bl 0x32a0b70`（`w0=0x1b`，`w1=事件ID, w2=原参数`）并忽略返回 w0。事件→w19：default→18(P1[44] 占位 `mov w0,#3;ret`)；`0x153→0, 0x14c→1, 0x14d→2, 0x14b→3, 0xf6→4, 0xf8→5, 0x81→6, 0x82→7, 0xf9→8, 0x72→9, 0xe5→10, 0x83→11, 0xc9→12, 0x58→13, 0xb7→14, 0xb8→15, 0x84→16, 0xfc→17`。调用者 7 处（`0x32bbd04/8c/c0/f4/e2c/e8c/f40`）。
- row32 全部 15 处 `strh w19,[0x4af3f78]` 集中在 **`0x32a7468`**（`..0x32a76e0`），写后 `bl 0x32a0b70`（`w0=0x20`）。事件→w19：`0x129→0, 0x12a→1, 0x12b→2, 0x12e→3, 0x48→4, 0x71→5, 0xf6→6, 0xf8→7, 0xf9→8, 0x4a→9, 0x58→10, 0x73→11, 0xfc→12, 0x47→13`；default→14(P2[29] 占位)。调用者 25 处（`0x32c2ff0..0x32c3764`，bounded linear）。

## 5. 命中 5 个目标 handler 的精确 `(w19,w27)`（VERIFIED / 静态字节）

`off=(w19*step+w27)*2`（row27 step `0xf`、有效尺寸 `0x240`；row32 step `0x9`、有效尺寸 `0x110`）；`b0=[rt+off]`、`b1=ldrsb [rt+off+1]`、`handler=[ht+b0*8]`、post-handler continuation 为 `-b1`。与 CFG w19 switch + 有界线性 w27 立即数写入器交集的最小可达对：

| 目标 handler | b0 | off | 最小可达 `(w19,w27)` | 对应事件 |
|---|---|---|---|---|
| P1[17] `0x32c0b38` | 17 | 186 | `(6,3)` | `0x81` |
| P1[21] `0x32c0c6c` | 21 | 248 | `(8,4)` | `0xf9` |
| P1[27] `0x32c10c0` | 27 | 356 | `(11,13)` | `0x83` |
| P2[18] `0x32c2da0` | 18 | 98 | `(5,4)` | `0x71` |
| P2[22] `0x32c2e84` | 22 | 150 | `(8,3)` | `0xf9` |

- continuation 不可能产生这些 w27：表有效范围内 `-b1` 取值集合 row27 仅 `{0,9,10}`、row32 仅 `{0,1,5,7}`；故 18/19/13(row27) 与 13/12(row32) 只能来自显式 `strh`（VERIFIED / static bytes）。
- 关键 w27 写入器（bounded linear）：row27 `3@0x32c07e0`、`4@0x32c06d0`、`13@0x32c0664`；row32 `3@0x32c2d94`/`0x32c2e78`（后接 caller2）、`4@0x32c2ef4`。
- 五个 handler 写回（static bytes+disasm）：`0x32c0b38`→`w27[27]=5; mov w0,#2`；`0x32c0c6c`→`w27[27]∈{8,9,10}; mov w0,#2`；`0x32c10c0`→成功 `w27[27]=14` 否则 0（返回 `w0=1`）；`0x32c2da0`→`w27[32]∈{5,1,7}; mov w0,#2`；`0x32c2e84`→`w27[32]∈{5,1,7,4}; mov w0,#2`。写回后由 dispatcher continuation 阶段 `strh -b1,[0x4b19068+idx*2]` 处理。

## 6. `mov w0,#2` 未被直接消费（VERIFIED / 静态字节 + INFERENCE）

dispatcher `0x32a0c28 mov w19,w0` → `0x32a0c58 mov w0,w19; ret` 向上传播状态码，但**不在 dispatcher 内分支**。对 741 处对齐 `bl 0x32a0b70` 调用点 ±0x40 窗口扫描，0 处直接 `cmp w0,#2` 或 `cbz/cbnz w0`（窗口内 2 处 `cmp w0,#2` 属无关事件包装输入检查）。结论：`mov w0,#2` 是通用成功/默认状态码，真正状态影响来自 `w27[row]` 写回与 continuation；**INFERENCE**：上层更远处可能间接消费，静态不可排除；动态/实机行为 **untested**。

## 7. 范围与下一步

- 结论限定于 v7.30 只读静态路径，无 AF 载荷、补丁、模拟器或真机证据，**无 AF 改善证据**。
- 动态触发条件、时序、字段业务语义和实机行为全部 **untested**；7.31 与外部机型地址未参与、不可平移。
- 原始报告与辅助反汇编/组合表：`E:/AIWorkspace/cache/tmp/af_state_trace/af_state_path_report.md`（含 11 个 `.asm`、`target_combos.txt`、`trace_af_state.py`）。
