##  2026-12-31 第53轮 docs/359–360 同步与 G3 六见证 PC 受控观测及上游增量跟踪（DOC SYNC ONLY / EMULATOR ONLY / TRACKING ONLY）
- 核对仓库 `docs/internal/` 359/360 同名不存在后逐字节复制项目版（52/52 行，12,955/10,537 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 359/360 两行摘要（项目 CRLF、仓库 LF，仅追加不改旧行，685→687）；`docs/internal/README.md` 实测不含 README 计数 147→149 并加 2 条索引行与最新批次说明；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.60-r53-six-witness-r54` / `v0.3.60b-r53-fujifilm-watch`）、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」；`git diff --check` 后单批提交并推送。
- **docs/359（G3 六见证 PC 受控动态观测，VERIFIED-RUN / 模拟器）**：首跑 10:53:46–11:06:49 `EXIT=124`（guest 7.262 s、dumps=0），按 `m07836` 唯一 1 次有界补跑 11:07:17–11:18:08 `EXIT=0`（guest 7.800028205 s、74.89 host s/guest s，`--wall-seconds 600` 先触发落盘、`stop_reason=wall-clock-limit`）；六见证 PC 526 条（`0x9000164`=105、`0x60017a8`=105、`0x60009a4`=105、`0x6000334`=105、`0x6001a08`=1、`0x9000178`=105），严格顺序 105 次调用、唯一完整 Pass 在第 0 次（Δguest=0.035622083 s、ΔCPU0_instr=35,466,221），105 次 `0x9000178` x0 全为 0，`count(0x1b000240=105)==count(0x60017a8)`；`dump-6100000.bin`=`1758d7ab…dc694`（G3.1 由 FAIL 转 PASS、hist_sum=16711632）；但 `stop_reason=wall-clock-limit`、G3.5 `dump-1b000240` 字面 SHA `322adc48…fdbe59`、scratch 全量 SHA 仍 FAIL（`check_g3_pass.py`: 15 PASS/4 FAIL/1 NOT_FOUND；`analyze_v5_g3.py`: 9/10 PASS），**G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达（`0x1803ba0` 运行期 x0 UNTESTED 未闭合）、门禁未放宽**；H1「从未完成一次 Pass」CONFLICT、H2 覆盖机制在本轮终态未复现；不写真机可用/可刷建议与补丁地址。
- **docs/360（Fujifilm / X-H2S 外部跟踪，TRACKING ONLY / DOC ONLY）**：窗口 10:01→10:55（`02:01Z→02:55Z`）实质新增 2 条——PR #1961 新提交 `6cd6f5ae6110`（X-H2S 7.31 恢复配方补 `stock_selector`，Emulator only、未上机）、PR #1958 评审评论 `8241984956`（X-M5 共享 SdHost 条件性测试缺口，Source review only）；官方仍 Ver.7.31 / `FWUP0027.DAT`，main HEAD 仍 `03bfc0a517f3`，0 新提交/发布；OpenGateXT5 与 justjake/fujimod 的 Core API 403 限流按基线不变；不可平移地址/补丁/DAT。
- **门禁与边界**：DOC SYNC ONLY / EMULATOR ONLY / TRACKING ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL / G4 BLOCKED、`P=P2`=INFERENCE、AF 命名与补丁冻结不变；物理峰值 NOT TESTED 与 CPU 高负载扰动下的时序降级保留；未跑本任务模拟器/重负载扫描、未触真机/真实 SD/固件 DAT 原件/刷写路径、未改校验脚本、未生成图片、未提交禁提交文件。
- **唯一下一步**：将 docs/359 §4–§5 的 VERIFIED-RUN 新证据交总控，由总控决定是否另行安排只读口径修订与证据总表更新；docs/360 仅以只读元数据跟踪 PR #1961/#1952/#1679 与官方固件页；在此之前不进入 G4、不写真机可用/可刷建议或补丁地址。

##  2026-12-31 第52轮 docs/357–358 同步与内存门禁 A1 澄清及 G3 六见证 CPU 未达标未启动（DOC SYNC ONLY / GATE MEASUREMENT ONLY / EMULATOR ONLY）
- 核对仓库 `docs/internal/` 357/358 同名不存在后逐字节复制项目版（51/66 行，6331/7295 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 357/358 两行摘要（项目 CRLF、仓库 LF，仅追加不改旧行，683→685）；`docs/internal/README.md` 实测不含 README 计数 145→147 并加 2 条索引行与最新批次说明；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.59-r52-memory-gate-a1-cpu-block`）、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」；`git diff --check` 后单批提交并推送。
- **docs/357（A1 口径澄清）**：按用户 m07728「我显示授权，但内存没办法，看看还有别的解决思路吗」+ m07743「好，完成后授权你继续推进就行」逐字溯源确认显式授权；`docs/323:25`「空闲物理内存 ≥10 GiB」因可见物理总量 7.85 GiB 结构性 FAIL（历史记录保留、不改写），`CONTINUOUS_TASKS.md:567,579` / `PROJECT_STATE.md:484,500` 为「空闲提交 ≥10 GiB」；模拟器 CLI 无降 RAM 开关（docs/356）；采用 A1「空闲提交 ≥10 GiB」判读本轮六见证跑，**物理总量 7.85 GiB 下真实运行峰值 NOT TESTED 的残余风险如实注明，绝不写成「放宽原门槛」或「真机可用/可刷」**；CPU 连续 3 次 ≤40%、进程 0、显式授权三项原门禁全部保留。
- **docs/358（门禁实测与未启动）**：授权 PASS；模拟器进程 0（18/18 采样 PASS）；空闲提交 10.824–12.438 GiB PASS（A1 口径；可用物理仅 1.178–2.330 GiB，物理口径 `docs/323:25` 仍结构性 FAIL）；**CPU 连续 3 次 ≤40% FAIL**（10:33:59–10:41:27 共 18 次采样 43–100%，最小 43%，0 次 ≤40%，8 分钟窗口耗尽）；因此**未启动模拟器**，独立新目录不存在，unknwon 1–4 / 六见证 PC 命中 / `0x1803ba0` 运行期 x0 全部 UNTESTED，G3 仍 FAIL、G4 仍 BLOCKED、222 排他 / 1 有界未证达不变；输入 SHA 已核验（exe `6ef3c189…`、patch `69052f04…`、core `31b3ea56…`/`1681869f…`、bridge `f0dcd7fe…`）；唯一下一步待 `CPU 连续 3 次 ≤40% ∧ 进程 0 ∧ 空闲提交 ≥10 GiB` 同时满足且授权仍有效时单次执行（独立新目录 + `timeout 720`）。
- **门禁与边界**：DOC SYNC ONLY / GATE MEASUREMENT ONLY / EMULATOR ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL / G4 BLOCKED、`P=P2`=INFERENCE、AF 命名与补丁冻结、CONFLICT 0 均不变；物理 7.85 GiB 下真实运行峰值 NOT TESTED、不得宣称放宽门槛或真机可用/可刷；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。

##  2026-12-31 第51轮 docs/354–356 同步与 1803ba0/AF 门控场景收口及内存门禁方案记录（DOC SYNC ONLY / STATIC/READ-ONLY AUDIT ONLY）
- 核对仓库 `docs/internal/` 354/355/356 同名不存在后逐字节复制项目版（109/45/88 行，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 354/355/356 三行摘要（项目 CRLF、仓库 LF，仅追加不改旧行，680→683）；`docs/internal/README.md` 实测不含 README 计数 142→145 并加 3 条索引行与最新批次说明；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.58-r51-static-closure-and-memory-options`）、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」；`git diff --check` 后单批提交并推送。
- **核心口径**：docs/354：`0x1803ba0` 的 `x0` 为入口 `{u32 base,u32 count,u8 *src}` 指针；APP 仅 2 处 BL（`0x2d56c30` 排他 `0x1fdd3/4`、`0x2f24d18` 实参 `x0=sp+0x30` 来自运行期 `[0x29e3584/8]`）；222 排他 / 1 有界未证达不变，已可收口为「UNTESTED 有界未闭合」，需运行期证据。docs/355：Fix1 `0x344835c cmp w1,#2` 与 `0x3327828 ldr w0,[x0,#0x2dc8]; cmp w0,#4` 两消费者在 ≤2 级/≤`0x400 B` 内均为通用事件分发下游 arm，未找到可 VERIFIED 区分 2/4 业务场景的入口事件码；AF 归属 UNTESTED，不命名、不补丁。docs/356：门槛口径存在实质歧义——`docs/323:25`「空闲内存≥10 GiB」（物理总量 7.85 GiB 结构性 FAIL）vs `CONTINUOUS_TASKS.md:567,579` / `PROJECT_STATE.md:484,500`「空闲提交≥10 GiB」（10:29 采样可用提交 12.285 GiB 达标但 CPU 88% 未过）；行号勘误 `docs/352:56` 与任务书 560/572、478/494 → 实为 567/579、484/500；模拟器 CLI 无降 RAM 开关（VERIFIED，B 不可行）；三路径 A1/A2/A3 待拍板；本批同步只记录方案，不代表门槛已改判或动态跑已启动。
- **门禁与边界**：DOC SYNC ONLY / STATIC/READ-ONLY AUDIT ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL（G3.1、G3.5 dump-1b000240 FAIL，其余 8 PASS）/ G4 BLOCKED、`P=P2`=INFERENCE、AF 命名与补丁冻结、CONFLICT 0；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。
##  2026-12-31 第50轮 docs/350–353 同步与双版 116 六行标作废（DOC SYNC ONLY / STATIC / TRACKING / 精准作废）
- 核对仓库 `docs/internal/` 同名不存在后逐字节复制 350–353（53/56/74/94 行，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；按 docs/352 §2 在双版 `116` `:439/:467/:604` 共 6 行就地追加精准作废标注（不删原行、不改写其余内容），并更正 `docs/312:82` 行号笔误 `:440/:468/:605`→`:439/:467/:604`；双版 `116` 追加 350–353 四行摘要（676→680）；`docs/internal/README.md` 不含 README 计数 138→142并加 4 条索引行与最新批次说明；`git diff --check` 通过后单批一次提交并推送至 origin/main，远端 `ls-remote origin refs/heads/main` 核实同哈希。
- **核心口径**：docs/350 上游只读跟踪 PR #1961/#1962：地址/补丁/哈希/卡文件不可平移，不写入 DAT。 docs/351 `0x33f4c80 bl 0x17edb98` 注册参数组有界读取，`0x33f4b8c` 后续用途 UNTESTED；`[0x28710c00]` 写者 {0,1}、无写 2 精确写者，不可 VERIFIED 为状态枚举。 docs/352 G3 门禁与六见证 PC 只读前置核对：资产/脚本语法/既有 dump SHA READY，10 GiB 结构性不可能，六见证跑待显式授权；据 docs/312:6,79-82 与 docs/305 §1.2 标作废旧「初值/≠ v4 期望」解读（combo 桥调用计数 B/C/D/E=27/53/20/109）。 docs/353 多主线功能本地可复核锚点清单：反挤压按 docs/309 已终止，222 排他 / 1 有界未证达 `0x1803ba0`，CONFLICT 0，业务命名 INFERENCE。
- **门禁与边界**：DOC SYNC ONLY / STATIC / TRACKING ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL（G3.1、G3.5 dump-1b000240 FAIL，其余 8 PASS） / G4 BLOCKED、`P=P2`=INFERENCE、AF 命名与补丁冻结、CONFLICT 0；反挤压按 docs/309 已终止；宿主 10 GiB 物理门槛结构性不可能，不放宽、不启动模拟器；六见证跑待显式授权；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。 唯一下一步：只读跟踪上游 PR #1961/#1962 与官方页，并按 docs/353 §5 执行精确锚点只读复核；六见证跑与任何动态/真机动作均须显式授权。
##  2026-12-31 第49轮 docs/349 同步（DOC SYNC ONLY / STATIC ONLY / VERIFIED 有界负结果 / UNTESTED）
- 核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 349（77 行 / 13125 B，UTF-8 无 BOM / LF，`cmp` 通过，SHA256 `2f83a83cb7b6f23f11e37e80fbed6d7ff1ead272c2d420791163c5fbff0a0be3`）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 计数 137→138 并加一行索引；双版 `116` 各追加 349 一行（项目 CRLF、仓库 LF 675→676，只追加不改旧行）；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.56-r49-p3-entry-anchors`）与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」。
- **核心口径**：`0x33f4b74` 入口锚点有界负结果（15 个字面量全在 `0x3a22b20` code 表；唯一 `ADRP #0x33f4000` 形成 `0x33f4b8c` 非 `0x33f4b74`，经 `0x33f4c74 str [sp,#0x48]` 与 `s2calcc\0` 等由 `0x33f4c80 bl 0x17edb98` 注册）；`0x4c90d08` 写 1/0 上层封装唯一 `0x33f4cc8`/`0x33f4cdc`，2 级调用 `0x32c4588 bl 0x33f4cc0`（前置门 `cmp w0,#2` 即 `[0x28710c00]==2`）与 `0x32c42ec bl 0x33f4cd4`（无局部门）；`0x4a5cce8` 425 条 ADRP 窗精确写者 0（静态值 0，运行期 UNTESTED）；222/1、G4 BLOCKED、`P=P2` INFERENCE、AF 命名冻结、真机 NOT TESTED 均不变，CONFLICT 0；三项在 ≤`0x400 B` / ≤2 级口径已可收口静态扩展，不再扩大新地址族。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、CONFLICT 0、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2`=INFERENCE；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。
##  2026-12-31 第48轮 docs/348 同步（DOC SYNC ONLY / STATIC ONLY / VERIFIED 有界 / UNTESTED）
- 核对仓库 `docs/internal/348_P3_CODE_UPSTREAM_2026-12-31.md` 同名不存在后逐字节复制项目版 348（79 行 / 11898 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 计数 136→137 并加一行索引；双版 `116` 各追加 348 一行（项目 CRLF、仓库 LF 674→675，只追加不改旧行）；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.55-r48-p3-code-upstream`）与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」。
- **核心口径**：`0x4a5cce8` 精确静态写者 0（VERIFIED 有界，静态值 0），唯一写 `0x4a5ccec` 为 `0x33f6f30 str w2,[x3,#4]`；`0x3adaf00` 索引 `[0x4c90d08]` 合法 `w1∈{0,1}`、`w1=2` 写者 0（有界），`0x3adaf00/08/10/18 = 0/0x3a22b20/0x3a22cb8/0x19`；新证 `0x3a22b20` 15 条 16 B `(code,ptr)` 表含 `0xf8`@`0x3a22b40`/`0x99`@`0x3a22b50`，ptr 全 `0x33f4b74`；静态闭合链 `0x3adaf08`→`0x3a22b20` code→`0x33f4e14`→`0x33f4b74`→`0x33f6f1c`→`0x33f6f44 bl 0x33f4e14`(`x0=0x3adaf10,w1=0,w2=code`)→P3 `0x3a22cb8`→`blr 0x33f62a4`/`0x33f6970`；`0x33f4f0c mov w0,#0x99` 属独立事件链。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT 0、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2`=INFERENCE；运行期 `w1`/`code`/`blr` 目标 UNTESTED；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。
##  2026-12-31 第47轮 docs/347 同步（DOC SYNC ONLY / STATIC ONLY / VERIFIED 有界负结果 / UNTESTED）
- 核对仓库 `docs/internal/347_P3_PARENT_TABLE_STATE_WRITERS_2026-12-31.md` 同名不存在后逐字节复制项目版 347（54 行 / 9825 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 计数 135→136 并加一行索引；双版 `116` 各追加 347 一行（项目 CRLF、仓库 LF 673→674，只追加不改旧行）；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.54-r47-p3-parent-table`）与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」。
- **核心口径**：P3 `0x3a22cb8..0x3a22d80` 13 条 16 B `(u32 code,u64 ptr)`，唯一表基字面量 `0x3adaf10`（窗 SHA `1687436b…97c2490d12dd5b23d039`），合法索引 = `0x33f4e14` code 键线性扫描（`code=0xf8`→`idx1`→`0x33f62a4`、`code=0x99`→`idx2`→`0x33f6970`），非 x25/x23；x24 状态表 `0x3786e50`(id `0x1b`)/`0x3784598`(id `0x20`) 精确写者 0 命中（UNTESTED，有界 0≠不存在）。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT 仅更正旧结论未新增排他项、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2`=INFERENCE；唯一下一步反查 `0x4a5cce8` 与 `0x3adaf10`/`0x3adaf00` 索引 `w1` 上游及 `code=0xf8/0x99` 调用链；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。
##  2026-12-31 第46轮 docs/343–346 同步与 docs/344/340 双版精准勘误（DOC SYNC ONLY / STATIC ONLY / CONFLICT 仅更正旧结论）
- 起点本地 HEAD `88f7645c7d63c9fe2d5a960ac1bb3efb20fd9a9e`（未推送，远端最后实证 `242027b1b21ae4fac7dd2348ba682a6ce02a7357`）；核对同名不存在后逐字节复制 343–346 四份至 `docs/internal/`（87/78/82/77 行，14450/13301/13615/11527 B，UTF-8 无 BOM / LF，`cmp` 通过）；`docs/internal/README.md` 实测份数 131→135 并加四行索引；双版 `116` 各追加 343–346 四行（项目 CRLF、仓库 LF，仅增 4 行）。
- **双版勘误（14 处唯一命中）**：docs/344 §3/§6 双版各 5 处标「**已作废/勘误（docs/346 §3 CONFLICT）**」（`s3_index.py` 字典反转 bug、`HIT_COUNT=0` 误判；精确闭合 **5/7**；P3-A/B 仍 UNTESTED）；docs/340 §3 双版各 1 处标真 id=`0x1b`/`0x20` 勘误；docs/340 §4 双版各 1 处补注 `0x32a808c`/`0x32a80a0` 批量清零；保留原行尾、不改其他文字。
- **核心口径**：docs/343 `BL→0x41d40` 仅 `0x48e78` 一处，18 窗 `0x81000` 0 命中；docs/345 `E2=0x48e10` 直接调用边 0 处、17 窗 0 命中；docs/344 真 ID `0x1b`/`0x20` 算术更正与共享清零；docs/346 修 `s3_index.py` `BY_PARENT` 字典反转 bug，7 父槽静态闭合 5/7（P1-A/B/C `state=16/20/26`、P2-A/B `state=17/21`），P3-A/B UNTESTED。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT 仅更正旧结论未新增排他项、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2`=INFERENCE、BL→`0x46228`=62；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。
##  2026-12-31 第43轮 docs/336–342 同步与 docs/333/335/245/338 双版精准勘误（DOC SYNC ONLY / STATIC ONLY / CONFLICT 仅更正旧结论）
- 补推 `242027b` 成功（DNS pin `140.82.112.4`）；核对同名不存在后逐字节复制 336–342 七份至 `docs/internal/`（UTF-8 无 BOM / LF，`cmp` 通过）；`docs/internal/README.md` 实测份数 124→131 并加七行索引；双版 `116` 各追加 336–342 七行（项目 CRLF、仓库 LF，仅增 7 行）。
- **核心口径**：docs/336 路径修正（`0x44e9c bl 0x45c70` 不到 `0x44eac`，`0x45c70` 字面量 `0x5f478` 非 `0x81000`）；docs/337 `0x3447114` 返回 ∈{0,1}、`0x3448340 cmp w0,#2` 静态死边顺序落入 `0x3448350`、`0x3448358` 精确读 `u32[P+0x169a0]`；docs/338 未闭合计数 60→61（含 `none` `0x41bdc`）与 `0x52160 ret` 分隔；docs/339 三发送点上级无单一互斥分派、`P=P2` 不收敛；docs/340 `0x4b1909e`=id `0x36` 与 `0x4b190a8`=id `0x40` 为不同事件 ID 槽而非互斥枚举、`P=P2` 维持 INFERENCE；docs/341/342 六处一层入口与两处 `x0` 二层起点有界 0 命中，`0x81000` 不可静态闭合。
- **双版勘误（7 处唯一命中）**：333（2 处）、335 §2.1 VA（1 处）、245（2 处）、338 最小补注（2 处）；334 §5–§6 已在 242027b 含勘误故跳过。
- **门禁与边界**：核心口径：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT 仅更正旧结论未新增排他项、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2` 维持 INFERENCE；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。
##  2026-12-31 第39轮 docs/333/335 同步与 docs/329/334 双版精准勘误（DOC SYNC ONLY / STATIC ONLY / CONFLICT +2）
- 核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 333（44 行 / 9822 B）、335（78 行 / SHA `900082df42ae7d07b796b340d56f8975f146eed4fc0268abc209e29dedb39cb0`）（UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测份数 122→124 并加两行索引；双版 `116` 各追加 333/335 两行（项目 CRLF、仓库 LF，不改旧行）。
- **双版勘误**：按旧原文片段唯一命中对双版 329 §1.2 标「**已作废/勘误（docs/333 §3 CONFLICT）：实为 [0x5e3a0] 写者**」并补记 `x20=0x740490+(w0-1)*0x230` 与 `0x81000` 差 `-7074960`、`mod 560(0x230)=80≠0` 无整数解；对双版 334 §5–§6 三处过宽负结果标「**已作废/限定（docs/335 §3 CONFLICT）：P+0x169a0 在事件 0x17dd 分支有精确 u32 静态读，但不在 0x17d1 的 0/4/5/7 直接分支体内且运行期未证达**」；保留原行尾、不改其他文字。
- **核心口径**：docs/333 78 条 64 B 寄存器变址 `STR` 定点解析，`0x81000` 不可静态闭合；docs/335 caller2 两处同路径先后次序 VERIFIED，0/4/5/7 直接分支体 `P+0x169a0` 有界 0，同 handler 窗事件 `0x17dd` 分支有精确 `P+0x169a0` u32 静态读（`0x3448350 60365af9`→`0x3448354 01504091`→`0x3448358 21a069b9`，`cmp w1,#2`，P=P2 时 EA=`0x4940588`，条件算术 VERIFIED / 运行期 UNTESTED，须经公共循环头 `0x3447fdc→0x3447ffc→0x3448000`）。`0x4940588` 未命名 AF/追焦状态机。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT +2（仅更正旧结论未新增排他项）、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片；不等待或同步 docs/336/337。
##  2026-12-31 第38轮 docs/332/334 同步（DOC SYNC ONLY / STATIC ONLY / CONFLICT +0）
- 核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 332（38 行 / 7959 B）、334（62 行 / 10379 B）（UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 120→122 并加两行索引；双版 `116` 各追加 332/334 两行（项目版 CRLF、仓库版 LF，不改旧行）。
- **核心口径**：docs/332 5 条 `0x9e8` 存储跨窗均可界定且非 `[0x28f59e8]` 页、3 处 `0000d1b1` 在无 LDR literal 指向的 `0xd1xx` 半字表、多步链未闭合、建议将 `[0x28f59e8]`/`[0x29dcbcc]` 运行期写者挂起 UNTESTED 且无新精确地址不再扩大静态扫描；docs/334 三提交者 x2 静态形成 `0x4bb7e08`/`0x4929be8`(P2)/`0x47f5830`、caller2 到 P 槽完整有界数据流边但互斥且运行期消费哪条 UNTESTED、P=P2 条件可达/INFERENCE、三处均无 `0x4940588` 直接静态证达、AF 未命名。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / 真机 NOT TESTED；222 排他 / 1 未证达（`0x1803ba0`）、CONFLICT +0、G3 FAIL / G4 BLOCKED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片；不等待或同步 docs/333/335。
##  2026-12-31 第37轮 docs/328/329/330 同步与 docs/327 双版精准勘误（DOC SYNC ONLY / STATIC ONLY / CONFLICT +2）

- 核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 328（52 行 / 10,225 B / SHA `bf7ce1f34a849f8b14448a6db4664618bfea2a3347dd325ee1375597dbb7f489`）、329（27 行 / 6,609 B / SHA `403effa2d87be78bfcf4df80e6e91c667deb729ae56f4ec766c48011cb0fc9c6`）、330（67 行 / 9,697 B / SHA `49b639fa4a32049725ae57df143093f76de85fcf9578da39424b5f242ddbadc5`）（UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 117→120 份并补三行索引；双版 `116` 各追加 328/329/330 三行（项目版 CRLF、仓库版 LF，不改旧行）。
- **docs/327 勘误**：按 `AGENTS.md` 对双版 327 §1.2、§1.3、§2 共 3 处唯一旧原文片段精准标作废（双版合计 6 处命中，保留原行尾），附上 `[0x5f498+idx*8]` 多写者列表与 `0x4ce84 x0=x20=0x740490+(w0-1)*0x230` 更正，§2 同步「唯一写者/已闭合」口径；CONFLICT +2 仅更正旧有界结论、未新增排他项。
- **核心口径**：docs/328 `0xd1b1` 有界 0 命中、`[0x28f59e8]` 与 17 B 串写者 UNTESTED；docs/329 `0x81000` 不可静态闭合；docs/330 `x19=0x4b13620`、`P=u64[0x4b13630]`、间接写链 `0x17eeee8→0x17f20c8`、扩展枚举 8108 候选 `MATCH_ABS=0`、AF 归属未闭合。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片；不等待 docs/332–334。

##  2026-12-31 第36轮 docs/331 Fujifilm / X-H2S 外部跟踪同步（DOC SYNC ONLY / WEB RESEARCH / DOC ONLY / CITED）

- 核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 331（103 行 / 17,503 B / UTF-8 无 BOM / LF / SHA `f7d6036b6b334c9c32d10a9834433030fd949c8f35e79c19c81635eb8297198a`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 116→117 份并补 331 索引行；双版 `116` 各追加 331 一行摘要（项目版 CRLF、仓库版 LF，不改旧结论）。
- **窗口结论**：docs/331 Fujifilm / X-H2S 外部跟踪（2026-12-31，窗口 2026-12-30 07:35Z→2026-12-31 00:32Z，WEB RESEARCH / DOC ONLY / CITED / 只读检索 / X-H2S v7.30 / 真机 NOT TESTED）：实质新增 11 条（全部来自 openfugaku/openfugaku-tools，3 条直接涉及 X-H2S）：PR #1952（draft）新增 X-H2S 7.31 firmware record 与 stock emulator start（自述 610 tests 通过、仅 stock 启动、无真机运行/无 7.31 SD boot）；PR #1679 评论 rebase X-H2S 7.30 SD boot v2 facts（依赖未合并 #1231、含作者自述一台 7.30 真机两次启动）；Issue #1672 评论明确无 7.31 SD boot 镜像并警告「7.30 卡禁用于 7.31 机身，代码地址不同」；另有 main HEAD `03bfc0a517f3` + 4 prerelease 与 PR #1959/#1958/#1960/#1957/#1956/#1954/#1953/#1951/#1885/#1871/#1851 等其他机型/模拟器条目（N4–N11）。官方 X-H2S 页仍 Ver.7.31 / `FWUP0027.DAT` 无实质新增；`arrebolmedia/xh2s-cine-mod`、`ocf-archive/fujifilm-x-h2s-firmware-tools`、OpenGateXT5、fujimod.com 与 camerafirmwarehacks.com 基线不变；官方公告页 / Fuji Rumors / `fujimod.com/bodies/x-h2s/` 直连超时按基线不变处理。全部外部地址/补丁/哈希/卡文件禁平移到 X-H2S v7.30、真机 NOT TESTED、G1/G2/G3 FAIL、G4 BLOCKED 不变；唯一下一步：仅以只读元数据跟踪 PR #1952 / PR #1679 是否合并或出现新评论/新提交，并留意官方页是否越过 Ver.7.31。
- **门禁与边界**：DOC SYNC ONLY / 只读检索 / X-H2S v7.30 / 真机 NOT TESTED；外部地址/补丁/哈希/卡文件禁平移、G1/G2/G3 FAIL、G4 BLOCKED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片；不等待 docs/328–330。

##  2026-12-30 第35轮 docs/325/326/327 同步与 docs/314 片段标作废（DOC SYNC ONLY / STATIC ONLY / CONFLICT +1）

- 核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 325（54 行 / 8266 B / SHA `12f16864ea2eaf5ad99e76facc5f772fef8ced7ed787b91418994148c5244bf7`）、326（34 行 / 7442 B / SHA `0a43951aedc3a75276f4e1480b125879e110e11c49e8198c76fd84ddb0806b30`）、327（30 行 / 6568 B / SHA `8c4a5a2827aea4e293ff97e38dfb5d9ef7d3ffa471f13e0b44a3e51d07bce3b0`）（UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 113→116 份并补 325/326/327 索引行；项目版（CRLF）与仓库版（LF）`116` 各追加 325/326/327 三行摘要（326 注明 CONFLICT +1）；双版 `314_FFBOOT_DYNAMIC_WRITERS_R3_2026-12-30.md` 对 `[0x29dcbcc]`「0 命中/未见写者」片段加标作废注记（保留原行尾、不改其余结论）。
- **docs/326（VERIFIED_STATIC / CONFLICT +1）**：`[0x29dcbcc]` 经非 ADRP 多步链（`0x29c3000`→`+#0x100`→`+#0x18,lsl#12`→`+#0x1acc`）定位 6 处 STRH 写者 `0x2f0baa8/0x2f0baf8/0x2f0bad0/0x2f0bb14/0x2f2b388/0x2f2b364`，推翻旧「命令码槽写者有界 0 命中」范围性表述（CONFLICT +1，不改旧文档）；`0xd1b1` 字面量 0 命中、`0x29dcc70` 半字表全 0；`[0x28f59e8]` 123 窗 STR/STP 0、17 B ASCII 字面量 0、UNTESTED。
- **docs/327（VERIFIED / NOT VERIFIED / UNTESTED）**：`0x456b8` 实为字面量池 `0x5f458`，每 CPU 当前对象槽 `[0x5f458+cpu*8]` 唯一写者 `0x451d8/0x451dc str x0,[x1,x20,lsl #3]`，上游 `[0x5f498+idx*8]` 写者 `0x461fc/0x4660c`；`0x45320` 经 `0x45e00` 写线程栈帧与 `eret`/`elr_el1`；`0x81000` 恒等 NOT VERIFIED / UNTESTED。
- **docs/325（VERIFIED / INFERENCE / UNTESTED）**：38 处 `#0x3468` = 3 store + 35 load，P 槽静态写者 `0x3447cf0 stp x2,x3,[x24,#0x68]` 源自 `0x3447cec ldp x2,x3,[x19,#0x10]` ⇒ `P=u64[ctx+0x10]=u64[0x4b13630]`，4 区 61,318 窗/12,371,182 指令/608,819 store/13,241 索引 store 对 `0x4940000..0x4941000` 0 命中（有界 0 ≠ 不存在；两处全零区间未解码），`P=P2` 仍 INFERENCE、AF 不命名。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；**222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED** 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。

##  2026-12-30 第34轮 docs/324 `0x1803ba0` 入口有界定点追查命令码绑定 + docs/320 任务 `0x5e` `x0` 包装层同步（DOC SYNC ONLY / STATIC ONLY）

- 新增前核对仓库同名不存在，逐字节复制项目版 324（60 行 / 10713 B / SHA `526854bbf5940c27b2912cbee8e23c288d60def4f2ade521dd061060becff2d8`）与 320（33 行 / 8326 B / SHA `6112fd0fe53ff6e2a259b7a9491d7e6be861692445929ef47a6675d5056e9b84`）至 `docs/internal/`（`cmp` 通过）；`docs/internal/README.md` 实测不含 README 的 `.md` 计数 111→113 份并补 320/324 索引行；项目版（CRLF）与仓库版（LF）`116` 各追加 320、324 各一行摘要，不改旧结论。
- **docs/324（VERIFIED_STATIC / 条件见证）**：`0x1803ba0` 入口有界定点追查与命令码绑定（STATIC ONLY / X-H2S v7.30 / VERIFIED_STATIC / 真机 NOT TESTED）：第二道相等门 `0x2f24be0`（窗 SHA `714af7ccfabd8d6b2e0e5c1f8e6cb5d8f70ff74667ada3e5f9c1a5a7bebba7c4`）解析 `[0x28f59e8]` 字符串并强制相等门 `[0x29e3584]`(B)/`[0x29e3588]`(C)，确认 `0x1803ba0` 参数 `w0=[0x29e3584]+k (0<=k<C)`；`0x1803b64` 仅 2 处 BL（`0x2d56c30` 排他解、`0x2f24d18`），`0x2f24d18` 唯一直接调用者 `0x2f24be0`、后者唯一直接调用者 `0x2f2cdfc`（窗 SHA `53e2e8dcee91c244d0005f905c75f1935fcaaca9253d19504130ec331f6bb94c`）；跳表索引 432 ⇒ 命令码 `0xd1b1` 经 `[0x29dcbcc]` 分派至 `0x2f24be0`；条件见证：若运行时 `[0x28f59e8]` 为 `000001fdd3,0001,...` 且 `[0x29dcbcc]=0xd1b1` 触发，则 `0x1803ba0` 写 `[0x23dbc30]=0x1fdd3`（非运行时证明）；222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED / 真机 NOT TESTED 不变。 唯一下一步：在 APP 内对 `[0x29dcbcc]` 与 `[0x28f59e8]` 写者做 ≤`0x400 B` 有界定点追查（docs/326 已在产）。
- **docs/320（VERIFIED / UNTESTED / CONFLICT 0）**：任务 `0x5e` 记录 `[+0x198]→[+0x178]` 线程启动包装层实参与 `x0` 最终绑定有界追踪（STATIC ONLY / X-H2S v7.30 / VERIFIED / UNTESTED / 真机 NOT TESTED）：包装层 VERIFIED 闭合——`0x560c0 ldr x1,[x19,#0x178]`、`0x560c4 ldr x0,[x19,#0x198]`、`0x560c8 blr x1`（窗 SHA `62cfa0d144a217...377`）；入口 `0x4ce78..0x4ce88` 传 `x20=0x74490+(id-1)*0x230`；`0x442a0` 存 `0x5609c` 与 `0x81000`，`0x45320` 经每 CPU `0x456b8` 当前对象 `blr x1`；**运行期对象恒等 `0x81000` 的 1 跳 UNTESTED**，故 `0x1800f80` 运行期 `x0` 最终绑定 NOT VERIFIED；CONFLICT 0，222 排他 / 1 有界未证达（`0x1803ba0`）与 G4 BLOCKED、真机 NOT TESTED 不变。 唯一下一步：追 `0x456b8` 每 CPU 当前对象槽一层静态写者与 `0x45320` 的函数指针来源。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL、222 排他 / 1 有界未证达（`0x1803ba0`）、G4 BLOCKED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片；不等待或同步在产的 docs/320/325/326（320 已定稿同步，325/326 不在本回合范围）。

##  2026-12-30 第34轮 docs/321 常量 2/4 扩展源与索引 store 有界枚举同步（DOC SYNC ONLY / STATIC ONLY / CONFLICT 0）

- 新增前核对仓库同名不存在，逐字节复制项目版 321（67 行 / 8,771 B / UTF-8 无 BOM / LF / SHA `aec902d37d187e4b2d53f7dd0cd18658927f5f5943bc2eedab239a769aec817a`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 的 `.md` 110→111 份并补 321 索引行；双版 `116` 各追加 321 一行摘要（项目版 CRLF、仓库版 LF），不改写旧结论；不等待或同步在产的 docs/320/324/325。
- APP+OS+LAZY 共 40,706 个 ≤`0x400 B` 块 / 8,510,373 条指令，常量 2/4 源扩展至同块算术/位运算/移位/查表/寄存器合并并纳入 12,774 条索引 store（8,093 候选），`MATCH_ABS=0`/`MATCH_P_169A0=0`/索引变体=0/`CONFLICT=0`（有界 0 命中≠不存在）；正对照 `0x3327754→0x3327824` 解析 `0x4940588` 与 docs/318 一致（VERIFIED）；最接近写 `0x3304668 str w1,[x0,#0x510]`⇒`0x4928510`（差 `0x18078`，窗 SHA `b48b4423…137a`）；OS `0x161a6dc`/`0x161a6f8` 两处 `#0x3468` ±`0x400 B` 常量候选 0，LAZY 0 处。
- **门禁与边界**：直接写者未闭合、AF/追焦归属 UNTESTED、不命名 AF/追焦状态机；G3 FAIL、222 排他 / 1 有界未证达（`0x1803ba0`）、G4 BLOCKED、AF 补丁冻结与禁止刷写建议不变，真机 NOT TESTED；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。**唯一下一步**：按 docs/321 §6 从 OS 两处与 APP 36 处 `#0x3468` 位移出发对向 `P` 写入的指针做有界 2 级别名闭合，并枚举 `0x4940000..0x4941000` 页全部宽度 1/2/4/8 静态写（含 `[Xn,Xm,{shift}]`）；在直接写者及业务锚点被证明前 AF 名称与补丁操作继续冻结。

##  2026-12-30 第34轮 docs/322 Fujifilm 外部进展增量跟踪同步（DOC SYNC ONLY / RESEARCH / DOC ONLY / CITED）

- 新增前核对仓库同名不存在，逐字节复制项目版 322（74 行 / 13,350 B / UTF-8 无 BOM / LF / SHA `45c4748b0b87c9fcc0022ca30102567f1b6e611ab3d6c57f9d9a522b370a4124`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 的 `.md` 109→110 份并补 322 索引行；双版 `116` 各追加 322 一行摘要（项目版 CRLF、仓库版 LF），不改写旧结论；不等待 docs/320/321/324。
- 窗口 2026-12-30 14:52–15:35 +08:00（06:52–07:35Z），RESEARCH / DOC ONLY / 纯离线只读检索：**实质新增 1 条**——`openfugaku/openfugaku-tools#1526` 新评论 `issuecomment-8213020971`（`2026-12-30T07:01:31Z`，维护者 `teiermobi`）：X-E5 1.12 第二台未写入机身首次安装并 survives automatic power off、`FUREZ.BIN` 载荷名称字段列入安装程序待办、下一版本 `1.1.10` 处于最后一轮测试、**卸载/移除仍只在模拟器跑过**、要求保留 SD boot v1 卡作为回退路径；证据等级 `未测`（社区一手自述、本项目未复现），**不可平移、真机未测**。官方一手直连 15:30 HTTP 200 确认 Fujifilm X-H2S 固件页 `Version: 7.31 Last Updated: 11.10.2026`、`FWUP0027.DAT`（补齐 docs/317:38 与 docs/265:63 的 403 缺口），官方无实质新增；Fuji Rumors RSS 无 X-H2S 条目；`arrebolmedia/xh2s-cine-mod` HEAD `991dd91ce08d`、`ocf-archive/fujifilm-x-h2s-firmware-tools` HEAD `810db318cac4`、OpenGateXT5 `9bbf0c789ef1`、openfugaku-tools main `744c01989259` 与 release `build-744c0198925932332749d2ec50581b05a22de1e5`、fujimod.com / camerafirmwarehacks.com 均基线不变（补齐 docs/317 两限流仓库核对）。门禁 G1/G2/G3 FAIL、G4 BLOCKED 不变，外部地址/补丁/boot_rom/DAT/卡文件禁平移；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。
- **门禁**：G1/G2/G3 FAIL、G4 BLOCKED 不变；**唯一下一步**：继续只读元数据跟踪 `openfugaku/openfugaku-tools#1526` 中 `1.1.10` 是否正式发布及移除/回滚路径是否由模拟器推进到真机验证；不下载、不构建、不平移任何 X-E5 地址或 `FUREZ.BIN` 到 X-H2S v7.30。

##  2026-12-30 第34轮 docs/323 宿主资源门禁结构性不可能判定同步（DOC SYNC ONLY / VERIFICATION / HOST MEASUREMENT ONLY）

- 新增前核对仓库同名不存在，逐字节复制项目版 323（43 行 / 3,671 B / UTF-8 无 BOM / LF / SHA `c8a34fc032b8c1cf7b036df1d6d6a8298b511d8c4384d219614c636f8ba9f5a1`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 的 `.md` 108→109 份并补 323 索引行；双版 `116` 各追加 323 一行摘要（项目版 CRLF、仓库版 LF），不改写旧结论；不等待或同步在产的 docs/320–322。
- 2026-12-30 15:26:19 / 15:26:49 / 15:27:19 三次只读宿主采样（间隔 30 s）：CPU `LoadPercentage` 91%/70%/71%（PerfCounter 总利用率 69.5%/38.42% 口径不同，均不改变结论）、`Win32_OperatingSystem.TotalVisibleMemorySize` 总可见物理内存 **7.85 GiB**、空闲物理内存 1.451/0.748/1.818 GiB、模拟器进程 0（排除命令自身文本误报）；本地查看器 `server.py --port 49773` 持续监听（PID `15044`，`127.0.0.1:49773`；属本地查看服务，非模拟器进程，不计入门禁）。用户门禁 `CPU 连续 3 次 ≤40% ∧ 无模拟器进程 ∧ 空闲内存 ≥10 GiB`：CPU FAIL、无模拟器进程 PASS、空闲内存 ≥10 GiB **FAIL（结构性不可能）**——物理总量 7.85 GiB < 10 GiB，理论上限比阈值至少低 2.15 GiB，即使 CPU 完全空闲、零进程占用也无法满足，非暂时负载波动。未自行放宽或改写阈值；G3 FAIL、G4 BLOCKED、真机 NOT TESTED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。后续不再以「等待内存回升」轮询本机动态门禁，改以静态有界取证为主；若确需动态验证，须先向用户报告此结构性限制，由用户决定更换更高内存宿主或显式修订判据后再评估。
- **门禁**：G3 FAIL、G4 BLOCKED、真机 NOT TESTED 不变，阈值未放宽；**唯一下一步**：不再以「等待内存回升」轮询本机动态门禁，改以静态有界取证推进；若确需动态验证，先向用户报告物理总量 7.85 GiB 下「空闲内存 ≥10 GiB」结构性不可满足，由用户决定更换更高内存宿主或显式修订判据后再评估。

##  2026-12-30 第33轮 docs/318 + docs/319 同步与 docs/315 勘误标注（DOC SYNC ONLY / DOC CORRECTION / STATIC ONLY）

- 新增前核对仓库同名不存在，逐字节复制项目版 318（58 行 / 8,018 B / SHA `adeef339…d69d`，`cmp` 通过）与 319（41 行 / 10,402 B / SHA `e72123bb…e852`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 的 `.md` 106→108 份并补 318/319 索引行；双版 `116` 各追加 318/319 两行摘要（项目版 CRLF、仓库版 LF），不改写旧结论。
- **勘误标注**：项目版与仓库版 `docs/315` §3.1、§5 两处 `0x1800ee0c` 按原文片段加注「**勘误：应为 `0x1800eec`，见 docs/319**」，保留其余原文与 LF（标注后 SHA `8e29859a…a477b`）。
- docs/318（CONFLICT 0）：APP 全段 14,496 个 ≤`0x400 B` 窗 / 3,710,976 条指令、19,005 条常量 2/4 定义、4,045 条 store 候选，≤2 级基址回溯 `MATCH_ABS=0`/`MATCH_P_169A0=0`/`CONFLICT=0`（有界 0 命中≠不存在）；检测器正对照校准 VERIFIED（`0x3327828` 链命中 `0x4940588`，`0x3447ab8` 后虚拟链命中 `0x169a0`）；消费者四分支 5 组常量→store 均非目标字；AF/追焦归属仍 UNTESTED、拒绝命名。
- docs/319（语义 CONFLICT 0）：`0x18013c0` 唯一 BL 调用者实为 `0x1800eec`、`0x1800ee4` 纯直通；`0x180228c mov x0,#0`→`0x1802290 bl 0x1800ee4`⇒`0x25516d0` 写入 0（上游 x0 保存槽，非已证业务对象）；`0x1800f80` 的 x0 是读指针、解引用写 R2 `[0x296a7e0]`，非 `desc=0x81000`/`[desc+0x178]` 派发；68 窗一层写者核验仅 1 命中即已知 `0x1801428→0x25516d0`。
- **事实备注**：本回合已按用户要求用老海岸风景帧产出 7 张 HOST PREVIEW / WEB MOCKUP 截图于 `E:/AIWorkspace/cache/tmp/wave_gui_v5/screenshots_20261230/`（仅 host / WEB MOCKUP 产物，非模拟器帧、非真机画面）；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成新图片。
- **门禁**：STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL、222 排他 / 1 有界未证达（`0x1803ba0`）、G4 BLOCKED、AF/追焦归属未证（拒绝命名、AF 补丁冻结）；唯一下一步：按 docs/319 §4 在同等 STATIC ONLY / ≤`0x400 B` 有界口径下追踪 `0x74490+(0x5e-1)*0x230` 任务记录 `[+0x198]`（`#0x25516d0` 指针）与 `[+0x178]`（`0x1800f80` 入口）到线程启动/`BLR` 的实参传递，以闭合 `0x1800f80` 的 `x0` 最终绑定；备选 docs/318 §6 将常量 2/4 源扩展到同基本块算术/查表/寄存器合并并纳入索引 store 有界枚举、覆盖 OS/LAZY 相邻初始化流；在找到直接写者及业务锚点前 AF 名称与补丁操作继续冻结。

##  2026-12-30 第32轮 docs/317 富士胶片/X-H2S 外部跟踪晚窗口（DOC SYNC ONLY / CITED / 只读检索）

- 新增前核对仓库同名不存在，逐字节复制项目版 `317_FUJIFILM_WATCH_2026-12-30_LATE.md`（69 行 / 9,741 B / UTF-8 无 BOM / LF / SHA `12f4a482…b0060`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 的 `.md` 105→106 份并补 317 索引行；双版 `116` 各追加 317 一行摘要（项目版 CRLF、仓库版 LF），不改写旧结论。
- 窗口 2026-12-30 14:00–14:52 +08:00（06:00–06:52Z）：在 docs/260/276/292/307 基线上**实质新增 2 条第三方仓库 PR**——N1 openfugaku-tools PR #1879（`prores::check_dimensions` 宽/高 16–8192 且宽偶数 + 6 回归测试，修正 `board/prores.rs:158–179` 尺寸校验前渲染致 16382×8191 ≈768 MiB 临时缓冲，补 X-M5 1.30 device-graph/checkpoint 测试）；N2 PR #1945（X-E4 2.01 catalog 补 `boot_rom` 32 KiB @ `0xfff00000`，SHA `2a8b6998…7b24a4`），均未跑真机。另记 1 条 X-H2S 相关社区请求（N3 issue #1672 新评论，无代码/补丁/测试结果，反证 7.31 firmware record 与 SD boot 仍缺，不计实质新增）。
- 官方原文无实质新增（仍 Ver.7.31 / 2026-11-10）；fujimod.com、OpenGateXT5、Camera Firmware Hacks、Fuji Rumors 无窗口内新增；`arrebolmedia/xh2s-cine-mod` 与 `ocf-archive/fujifilm-x-h2s-firmware-tools` 因 atom 超时 + GitHub core 60/h 限流未取得，按基线不变。
- **门禁**：全部外部地址/补丁/boot_rom/DAT/卡文件禁平移到 X-H2S 7.30，上游结果≠真机可用或安全可刷；真机 NOT TESTED，G1/G2/G3 FAIL、G4 BLOCKED 不变。
- **唯一下一步**：配额恢复后仅补查两限流仓库 HEAD 是否越过 docs/307/docs/260 基线，并留意 openfugaku-tools 是否出现 X-H2S 7.31 firmware record / SD-boot 镜像（只读元数据）。

##  2026-12-30 第32轮定稿（docs/315 R4 + docs/316 事件 `0x17e6` 指针消费同步，DOC SYNC ONLY / STATIC ONLY / EMULATOR ONLY）

- 先核对仓库同名不存在，逐字节复制项目版 315（44 行 / 12,231 B / SHA `0990cf157b05d64fb4ef47c749c9a2d046b7e5633c622ed1f7386363b76530f5`）与 316（86 行 / 12,143 B / SHA `e00045c32e19b4f9e1d2d2f941c54199372e3b43ddfbc6147d27449ea9905cae`）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 的 `.md` 103→105 份并补 315/316 索引；双版 `116` 各追加 315/316 两行（项目版 CRLF、仓库版 LF），旧结论未改写；不等待或同步在产 docs/317。
- docs/315（CONFLICT 0，G4 BLOCKED 不变）：`0x1800f80` 入参 `x0` **VERIFIED** 指向任务 `0x5e` 描述符上下文 `0x25516d0`（经 `0x1801414/18`→`0x17edb98`→`0x4ceb8`→`0x4cd20`），非 `desc=0x81000` 或 `[desc+0x178]` 派发；`0x29dcbcc`/`[0x28f59e8]` 非 ADRP 写者 557 窗命中 0、17 B ASCII 字面量 0，均 UNTESTED（有界 0 命中≠不存在）；`0x55f68`/`0x4d054` 上游到 R2/两槽可达性 UNTESTED；R3 `ADRP #0x29db000` 页号精确化为 `#0x29dc000`（结论不变）。
- docs/316：事件 `0x17e6` 下游搬运链 **VERIFIED**（`0x3447abc`→`0x3447ae0`→`0x34498b0`→`0x3448ab0`→`0x344e734`），接收侧 6 块/6 被调直接写 0；`0x4940588` 同读于 Fix1==2、caller2==4、消费者四值 2/3/5/4（P=P2 ⇒ INFERENCE）；AF/追焦业务归属仍 INFERENCE/UNTESTED、拒绝强行命名，AF 补丁冻结/真机 NOT TESTED 不变。
- **门禁**：STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL（G3.1 FAIL、G3.5 `dump-1b000240` FAIL、其余 8 项 PASS）、222 排他 / 1 有界未证达（`0x1803ba0`）、G4 BLOCKED、AF 归属 INFERENCE/UNTESTED（未证）；不跑模拟器、不触真机/真实 SD/固件 DAT 原件/刷写路径、不生成图片。
- **唯一下一步**：docs/315 §5 追 `0x1800ee0c` 上游入参与 `0x25516d0` 内容 / `0x4cd20`、`0x43240` 写者核验 / `0x2f290f0` 17 B 串生成逻辑；或 docs/316 §6 作者侧写 2/4 常量回溯（≤2 级基址、≤`0x400 B`）与 `0x344e734` 四状态分支体 Q/R/P 别名写 2/4 有界符号追踪。

##  2026-12-30 第32轮补充（docs/310/314 标作废旧结论 + 最终文档同步，DOC CORRECTION / DOC SYNC ONLY / STATIC ONLY）

- **A 标作废 docs/306 §2 D2**：项目版与仓库版均按旧原文片段命中并替换第 28 行「均 0 命中」整行；联动第 13 行 `CONFLICT **1**（…）`、第 40/47 行 0 命中表述及第 41 行计数，保留其余原文与 LF。
- **B 勘误 docs/310**：4 处 `0x2d7b1cc` 标注「勘误：应为 `0x29dcbcc`，见 docs/314 §1」，补 28 个调用者 `mov w0,#1` 与 17 B ASCII 字面量 0 的有界事实。
- **C 同步**：逐字节复制项目版 310/314 至仓库 `docs/internal/`（复制前核对同名不存在）；README 101→103 份并补索引；双版 116 各追加 310/314（项目版 CRLF、仓库版 LF）。
- **D 门禁**：**222 排他 / 1 有界未证达（`0x1803ba0`）**、`0x1fdd3/0x1fdd4` 运行时写入 NOT VERIFIED、业务命名 INFERENCE、G3 FAIL（G3.1 FAIL、G3.5 `dump-1b000240` FAIL、其余 8 项 PASS）、G4 BLOCKED、真机 NOT TESTED；新增 CONFLICT 2（docs/306 §2 D2 广义「均 0 命中」被证伪、docs/310 命令码槽 `0x2d7b1cc`→`0x29dcbcc`）仅更正旧有界否定结论、未新增排他项。
- **唯一下一步**：docs/314 §6 ① 同步批次应用 §4 标作废与 docs/310 §1 勘误（本批已完成）；② 对 `0x29dcbcc` 非 ADRP 路径与 `[0x28f59e8]` 运行期写者做定点有界检索；③ 对 `0x55f68`/`0x4d054` 间接表回溯上游一层；④ 对 `0x1800f80` 入参 `x0` 来源做有界追踪。

##  2026-12-30 第32轮补充（docs/313，ARTIFACT AUDIT ONLY / EMULATOR ONLY / DOC SYNC ONLY）

- 逐字节同步 docs/313（97 行 / 16,267 B / SHA `23a6ec73…5ba1`，UTF-8 无 BOM / LF），双版 `116` 各追加 313 摘要行，`docs/internal/README.md` 100→101 份；不改写旧结论，不改 docs/306，不同步在产 docs/314。
- VERIFIED：B/C/D/E 四轮画布 dump SHA 全同 dimmed 恢复快照 `125b102f…14bcc`（≠ C pass1 golden `1758d7ab…dc694`）；scratch `hist_sum`/cut 仅为末次 `sample_wave_grid` 单次未完成 Pass 相位，与 guest 秒、墙钟吞吐、CPU0 指令量非单调脱钩，吞吐差异不决定终态；写头后 26/52/19/108 次入口每次 `panel_snapshot(...,true)` 恢复快照覆盖前帧，末次均停在 `sample_wave_grid`，无独立提交路径。
- **H1「从未完成一次 Pass」= CONFLICT（VERIFIED 反证）**：头仅由 `wave_render_rgba` 的 `matched=false && rc==0` 分支写入，`0x400069 = Luma` 唯一 `rc==0` 在 `lib.rs:894`（完整 Pass + 合成写回之后）⇒ 至少首入口完成过一次完整 Pass + 写回；**H2「完成但被下次入口恢复快照覆盖」= VERIFIED（机制与终态）/ UNTESTED（完成次数与紧邻末次前是否刚完成）**。
- **门禁**：G3 FAIL（G3.1 FAIL、G3.5 `dump-1b000240` FAIL、其余 8 项 PASS）、222 排他 / 1 未证达（`0x1803ba0`）、G4 BLOCKED、真机 NOT TESTED 均不变；唯一下一步为 docs/305 §4 六见证 PC 最小只读取证（若获授权），不宣称 G3 PASS、不外推真机。

##  2026-12-30 第32轮更正（docs/312，DOC CORRECTION / DOC SYNC ONLY）

- 按 `AGENTS.md:19`「先标作废再更新证据总表和任务清单」，以 docs/312 §2 旧原文片段定位完成 C1–C5 标作废并补新值（项目/仓库 `docs/304`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`），5/5 旧片段实存落点；双版 `116` 各追加 312 摘要行（项目版 CRLF、仓库版 LF），`docs/internal/README.md` 99→100 份；逐字节复制 docs/312（104 行 / 13,392 B / SHA `20596d67…769697`）至 `docs/internal/`。
- docs/312 VERIFIED / CONFLICT 0：桥 `+0x2c..+0x34` 无条件 `[0x1b000240]+=1`、`+0x68..+0x78` `[0x1b000244]+=1`；B/C/D/E = 27/53/20/109 且 `0x240==0x244`，C/D/E 12 词仅前 2 词与 v4 的 27 不同、后 10 词全同；四轮 `magic=0xdeadbeef, rc=0`、画布均 dimmed 快照 `125b102f…14bcc`，排除「初值」解释；旧「== 初值 ≠ v4 combo G3 期望」解读作废（被 docs/312 推翻）。
- **门禁**：G3 FAIL、222 排他 / 1 未证达（`0x1803ba0`）、G4 BLOCKED、真机 NOT TESTED、历史 Pass 完成与否 NOT VERIFIED 均不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片；docs/306 未修改，docs/313/314 未等待或同步。

##  2026-12-30 第32轮补充（docs/305/309/311，EMULATOR ONLY / STATIC ONLY / DOC SYNC ONLY）

- 逐字节同步 3 份已定稿新证据文档至 `docs/internal/`，双版 `116` 各追加 305/309/311 三条证据摘要行（项目版 CRLF、仓库版 LF），`docs/internal/README.md` 96→99 份；不改写旧结论，不登记 `0x1b000240` 语义更正（留待 docs/312）。
- docs/305（EMULATOR ONLY / HOST / 真机 NOT TESTED）：既有 B/C/D/E 产物 VERIFIED 解出 `0x1b000240` = 27/53/20/109 与终止态无最终帧写回（画布 SHA `125b102f…14bcc`），状态行双触发非指令级 trace；入口覆盖前帧 ⇒ 历史 Pass 完成与否 NOT VERIFIED；最小只读 `XT5_WATCH_ALL=1 --watch-pcs` 六见证 PC 方案待总控批准，本轮未启动新 G3 重跑，G3 FAIL。
- docs/309（STATIC ONLY / 真机 NOT TESTED）：几何表 `0x37806b0` 消费者与 `0x3ad89d0` 上游分派有界静态 VERIFIED，有界未进入 HDMI/LCDC 监看缩放，与 AF 阈值 `0x10ba1` 仅共享通用 helper `0x17bac60`；**维持「无反挤压锚点」并终止该分支**，CONFLICT 0。
- docs/311（DOC/INTEL ONLY / EMULATOR ONLY / 外部项目不可平移）：本机源码确有 PR #1942 `Settled::new` 每指令深比较机制，但 release exe 默认 `verify=0` 且 G3 脚本未设 `FUJIMOD_VERIFY_SETTLED` ⇒ 本轮 G3 host CPU 饱和与该机制**不同构**；PR 文本分配量/CPU 卡死与 cherry-pick UNTESTED，不调整 verify env。
- **门禁**：EMULATOR ONLY / STATIC ONLY / DOC SYNC ONLY；G3 FAIL、222 排他 / 1 未证达、G4 BLOCKED、真机 NOT TESTED、外部项目不可平移；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片；不同步在产 docs/310/312/313。

##  2026-12-30 第32轮（docs/306–308，STATIC / DOC SYNC ONLY）

- 逐字节同步 3 份新证据文档至 `docs/internal/`，双版 `116` 各追加 306/307/308 三条证据摘要行（项目版 CRLF、仓库版 LF），`docs/internal/README.md` 93→96 份；不改写旧结论。
- docs/306：`0x1800f80` 注册进 `[0x81000+0x178]`、`R2=[回调入参 x0]` 与分配/对象/槽动态索引 VERIFIED，161 条 `+0x178` LDR 后继 `BLR/BR` 0 命中、直接 `BL/B` 0 ⇒ 调用边与 `x0` UNTESTED；B/C 与 R2 均不能收敛到排他 `0x1fdd3/4`，CONFLICT 0，维持 222 排他 / 1 有界未证达、G4 BLOCKED。
- docs/307：openfugaku-tools 窗口内 N1–N6 实质新增（PR #1941/#1943/#1918/#1942、build-744c01989、issue #1944），AF/LUT 窗口内负结果；CITED 禁平移、外部项目不可平移到 X-H2S v7.30、真机 NOT TESTED。
- docs/308：7.30 本地 `0x37806b0` 40 B 步长 6240×4160 窗口几何表与 15 处精确引用 VERIFIED；明确否定「已发现反挤压锚点」，反挤压倍率/标志与显示路径 UNTESTED，外部地址禁止平移。
- **门禁**：STATIC / DOC SYNC ONLY；G3 FAIL、222 排他 / 1 未证达、G4 BLOCKED、真机 NOT TESTED、外部项目不可平移；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。

##  2026-12-30 第31轮（docs/304，G3 网格推进只读分诊）

- 只读对比 B/C/D/E：cut 为终止瞬间单次未完成 `sample_wave_grid` 的相位，非多帧累计；guest 时间指令派生、宿主吞吐独立变化，二者非单调脱钩。
- 完成全网格需一次不被打断的完整 Pass（298,422 px / `hist_sum=16,711,632`）+ 合成写回；线性外推 `39.6 guest s` 已否定；未解强约束仍需运行期调用/写回时序证据。
- G3 仍 FAIL、EMULATOR ONLY、真机 NOT TESTED；未盲跑、未宣称 PASS、未外推真机或 SD 写路径；docs/internal 93 份。

> 2026-12-30 第 32 轮更正（docs/312，DOC CORRECTION / DOC SYNC ONLY / `VERIFIED` / `CONFLICT 0`，v7.30 / 真机 NOT TESTED）：新增 `docs/internal/312_COMBO_COUNTER_CORRECTION_2026-12-30.md`（104 行 / 13,392 B，README 99→100 份）——旧「== 初值 ≠ v4 combo G3 期望」解读标作废（被 docs/312 推翻），C1–C5 按旧原文片段落点；新解读 `0x1b000240` 为 combo 桥无条件 +1 调用计数、`0x1b000244` geometry-zero 同值，B/C/D/E = 27/53/20/109，仅前 2 个 u32 与 v4 的 27 不同、后 10 词全同，四轮 `magic=0xdeadbeef, rc=0`、画布均 dimmed 快照 `125b102f…14bcc`。维持 G3 FAIL、222 排他 / 1 未证达、G4 BLOCKED、真机 NOT TESTED。

> 2026-12-30 第 32 轮补充（docs/305/309/311，EMULATOR ONLY / STATIC ONLY / DOC SYNC ONLY / `VERIFIED` / `UNTESTED` / `INFERENCE` / `CONFLICT 0`，v7.30 / 真机 NOT TESTED）：新增 3 份内部文档 `docs/internal/305_G3_RUNTIME_TIMING_EVIDENCE_2026-12-30.md`（129 行 / 16,445 B）、`docs/internal/309_ANAMORPHIC_CONSUMERS_2026-12-30.md`（62 行 / 13,224 B）、`docs/internal/311_VERIFY_COST_LOCAL_CROSSCHECK_2026-12-30.md`（72 行 / 13,302 B，README 96→99 份）——305 VERIFIED 既有产物 `0x1b000240` = 27/53/20/109 与终止态无最终帧写回、状态行双触发非指令级 trace，历史 Pass 完成与否 NOT VERIFIED，六见证 PC 最小只读方案待批准；309 VERIFIED 几何表消费者有界未进入 HDMI/LCDC 监看缩放、仅与 AF 阈值共享通用 helper，维持「无反挤压锚点」并终止该分支；311 VERIFIED 源码机制存在但 release exe 未启用，G3 host CPU 饱和与 PR #1942 每指令深比较**不同构**（INFERENCE 强），PR 数值 UNTESTED。维持 G3 FAIL、222 排他 / 1 未证达、G4 BLOCKED、真机 NOT TESTED、外部项目不可平移；不写真机可用/可刷、不宣称 G3 PASS；305 中 `0x1b000240` 语义更正留待 docs/312。

2 · 进度：已证实 / 未闭合 / 已证伪

> 2026-12-30 第 32 轮（docs/306–308，STATIC / DOC SYNC ONLY / `VERIFIED` / `UNTESTED` / `INFERENCE` / `NOT VERIFIED` / `CITED`，v7.30 / 真机 NOT TESTED）：新增 3 份内部文档 `docs/internal/306_FFBOOT_DYNAMIC_WRITERS_2026-12-30.md`（47 行 / 13,196 B）、`docs/internal/307_FUJIFILM_TRACKING_2026-12-30.md`（126 行 / 23,515 B）、`docs/internal/308_ANAMORPHIC_LOCAL_ANCHOR_2026-12-30.md`（73 行 / 10,467 B，README 93→96 份）——306 证实 `[desc+0x178]` 注册边与 `R2=[回调入参 x0]`，但 161 条 `+0x178` LDR 后继 `BLR/BR` 0 命中、直接 `BL/B` 0，B/C 与 R2 均不能收敛到排他 `0x1fdd3/4`，CONFLICT 0，维持 222 排他 / 1 未证达与 G4 BLOCKED；307 收录 openfugaku-tools 窗口内 N1–N6 与 AF/LUT 负结果，外部项目不可平移；308 证实 `0x37806b0` 40 B 步长 6240×4160 几何表与 15 处精确引用，明确否定「已发现反挤压锚点」。双版 `116` 各追加 3 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.34-r32-static-intel-round`）与项目侧两份跟踪器同步；**G3 FAIL、G4 BLOCKED、真机 NOT TESTED、外部项目不可平移，不输出补丁地址或真机动作。**

> 2026-12-30 第 30 轮第二批（docs/303，FFBOOT 全镜像四入口逐跳回溯与 R2/B/C 静态排他判定，`STATIC ONLY` / `VERIFIED` / `UNTESTED` / `INFERENCE` / `NOT VERIFIED`，真机 NOT TESTED）：新增 1 份内部文档 `docs/internal/303_FFBOOT_CALLER_TRACE_2026-12-30.md`（52 行 / 12,668 B，UTF-8 无 BOM / LF，README 91→92 份）：以完整 stock RAM 镜像 `ffboot.bin`（98,672,640 B / SHA `8e70038d…d1a32`）每跳 ≤`0x400 B` 有界回溯，H1 `0x1801414/18` 物化 `0x1800f80` 属注册点非调用点、H2→H2b→H2c→H2d 证实描述符 `+0x178` 落 `0x1800f80` 但调用边未闭合、H3/H4 非投放路径；`[0x28f59e8]` 33 LDR / 0 STR、动态写者 UNTESTED，161 条 `+0x178` LDR 后继 `BLR/BR` 0 命中 ⇒ `0x1800f80` 入参 `x0` 与 `R2` 无静态可证值；`B∈[0,0x7dffff]`、`C∈[1,0x20]` 同时含 `0x1fdd3/4` 与排他解 ⇒ 不可判定（UNTESTED），CONFLICT 0，维持 222 排他 / 1 有界未证达、G4 BLOCKED；双版 `116` 各追加 1 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.41-r30-ffboot-caller-trace`）与项目侧两份跟踪器同步；**不输出补丁地址或真机动作、不触真机/真实 SD/原件或刷写路径，真机 NOT TESTED。**

> 2026-12-30 第 30 轮（docs/301，G3 隔离 run E 监护与证据核验，`VERIFIED-RUN` + `VERIFIED`，`EMULATOR ONLY` / `STATIC ONLY` / v7.30 / 真机 NOT TESTED）：新增 1 份内部文档 `docs/internal/301_G3_RUN_E_ISOLATION_2026-12-30.md`（82 行 / 10,052 B，UTF-8 无 BOM / LF，README 90→91 份）：`run_20261230_105218_9484`、PID `12448`、`exit=0`、`elapsed_s=651.4`、`stop_reason=guest-time-limit`（8.0 guest s 跑满，未撞 wall-clock-limit）、79.5889628875 host s/guest s（run D 268.5941500576701 → 3.37× 加速，优于 run C 101.0354）、墙钟余约 83.3 s；G3 整体仍 FAIL（G3.1 canvas `125b102f…14bcc` == dimmed 快照 ≠ golden `1758d7ab…dc694`、差 11365/298422 px；G3.5 `dump-1b000240.bin` `34f650cb…f582` == 初值 ≠ v4 combo G3 期望），G3.2/3/4 PASS、G3.5 5/6 PASS；scratch `hist_sum=3,373,944/16,711,632`=20.19%（cut row 56/x=776），与 guest 秒数非单调脱钩（run D 2.601 s 曾到 79.13%）；隔离与扩大墙钟预算均不足以解决 G3.1。双版 `116` 各追加 1 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.40-r30-g3-run-e-isolation`）与项目侧两份跟踪器同步；**不写真机可用/可刷、不给补丁地址或真机动作；G3 FAIL、G4 BLOCKED、P=P2 与 AF 归属 INFERENCE，真机 NOT TESTED。**

> 2026-12-30 第 29 轮（docs/302，离线同步，`STATIC ONLY` / `VERIFIED` / `UNTESTED` / `INFERENCE` / `NOT VERIFIED`，真机 NOT TESTED）：新增 1 份内部文档 `docs/internal/302_EXTERNAL_STREAM_BOUND_2026-12-30.md`（73 行 / 11,461 B，README 89→90 份）：v7.30 catalog 仅 4 个 method4 流，但发现完整 stock RAM 镜像 `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`（98,672,640 B，SHA `8e70038d…d1a32`，`load_address=0`、文件偏移==VA，与 OS/APP/LAZY/PARAM 四流逐字节相等 VERIFIED）；≤`0x400 B` 有界窗证明 `0x2749c48/50/58`、`0x28f59e8`、`0x98dd8` 落盘全零、五目标 qword/word32 字面量 0/0、`0x28f59e8` 33 LDR / 0 STR，`0x4cd20..0x4ceb8` 为运行态动态分配链，`0x1800f80` 回调入参 `x0` 与 `R2=[0x296a7e0]` 无静态可证值；B/C 与 R2 未收敛，维持 222 排他 / 1 有界未证达、CONFLICT 0、G3 FAIL、G4 BLOCKED、P=P2 与 AF 归属 INFERENCE；双版 `116` 各追加 1 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.39-r29-external-stream-bound`）与项目侧两份跟踪器同步；**不输出补丁地址或真机动作、不触真机/真实 SD/原件或刷写路径，真机 NOT TESTED。**

> 2026-12-30 第 28 轮（docs/299–300，离线同步，`STATIC ONLY` / `VERIFIED` / `UNTESTED` / `INFERENCE` / `NOT VERIFIED`，真机 NOT TESTED）：新增 2 份内部文档 `docs/internal/299_DESCRIPTOR_FNPTR_WRITERS_2026-12-30.md`（156 行 / 23,532 B）与 `docs/internal/300_RUNTIME_SOURCE_CROSS_BOUND_2026-12-30.md`（65 行 / 11,376 B，README 87→89 份）：299 APP `0x3adaf18` 15 节点 `+0x8` 函数指针四流精确页写者 0（有界 VERIFIED；0 命中 ≠ 不存在，BSS 运行期 UNTESTED），不可覆盖为 `0x1803b64`，docs/286 NO 仍成立；300 `[0x28f59e8]` 334 个有界 ADRP 窗 33 LDR / 0 STR / 0 qword / 0 格式串 ⇒ `B`/`C` 不可静态约束，`0x17edca0 bl #0x4ceb8` 与 `id=0x5e` 槽 `0x2749c48` 在四流之外（UNTESTED），`R2` 无静态可证值；两份均维持 222 排他 / 1 有界未证达、G3 FAIL、G4 BLOCKED、P=P2 与 AF 归属 INFERENCE、CONFLICT 0；双版 `116` 各追加 2 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.38-r28-descriptor-fnptr`）与项目侧两份跟踪器同步；**不输出补丁地址、不进 G2/G3/G4、不触真机/刷写路径，真机 NOT TESTED。**

`STATIC ONLY` / `VERIFIED` / `UNTESTED` / `INFERENCE`，真机 NOT TESTED）：新增 1 份内部文档 `docs/internal/299_DESCRIPTOR_FNPTR_WRITERS_2026-12-30.md`（156 行 / 23,532 B，README 87→88 份）：APP `0x3adaf18` 15 节点 `+0x8` 函数指针四流精确页 `0x3ada000`/`0x3adb000` 写者 0（有界 VERIFIED；0 命中 ≠ 不存在），精确 ADRP 仅 APP 63、8 B qword 14 条全为链自身 `+0x10` 链接、精确 ADR 1 条落数据样区 UNTESTED；链内直接 disp MEM 0、反向 store 驱动 0、7 处假阳性排除；不可覆盖为 `0x1803b64`（有界 VERIFIED），BSS 运行期值 UNTESTED；docs/286 NO 仍成立、CONFLICT 0，P=P2 与 AF 归属 INFERENCE，维持 222/1、G3 FAIL、G4 BLOCKED；双版 `116` 各追加 1 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.38-r28-descriptor-fnptr`）与项目侧两份跟踪器同步；**不输出补丁地址、不进 G2/G3/G4、不触真机/刷写路径，真机 NOT TESTED。**

> 2026-12-30 第 27 轮（docs/298，离线同步，`STATIC ONLY` / `VERIFIED` / `CONFLICT` / `UNTESTED` / `INFERENCE` / `NOT VERIFIED`，真机 NOT TESTED）：新增 1 份内部文档 `docs/internal/298_REGISTRY_REVERSE_BOUND_2026-12-30.md`（86 行 / 12,577 B，README 86→87 份）：`0x2f24928` 为函数入口且由 APP `0x2f2cdf0 bl` 直接调用（`0x2f24940` 为第 4 条指令、本身 0 命中）；`B`/`C` 仅来自运行时字符串 `[0x28f59e8]` 解析且仅守卫 `1<=C<=0x20`、`B+C<=0x7e0000`，无静态值/排他区间；`[0x296a7e0]` 唯一静态 STR `0x1800ff4` 来自 OS init 注册 `id=0x5e`→`0x17edca0` 交四流外 `0x4ceb8`（回call 与 `x0` UNTESTED），与 `0x1803b64` 间接构造无关（CONFLICT 对该假设，四流 qword 与 ADRP 均 0）；维持 222 排他 / 1 有界未证达、G3 FAIL、G4 BLOCKED、P=P2 与 AF 归属 INFERENCE；双版 `116` 各追加 1 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.37-r27-registry-reverse`）与项目侧两份跟踪器同步；**不输出补丁地址、不进 G2/G3/G4、不触真机/刷写路径，真机 NOT TESTED。**

> 2026-12-30 第 26 轮（docs/296–297，离线同步，`STATIC ONLY` / `VERIFIED` / `UNTESTED` / `INFERENCE`，真机 NOT TESTED）：新增 2 份内部文档 `docs/internal/296_2F24D18_ARG_WRITERS_2026-12-30.md`（63 行 / 9,335 B）与 `docs/internal/297_OS_INDIRECT_CALLS_BOUND_2026-12-30.md`（126 行 / 13,168 B，README 84→86 份）：296 四槽 `B/C/R1/R2` 写者守卫 `1<=C<=0x20`、`B+C<=0x7e0000` 无法静态排他/证达 `0x1fdd3/4`、`[0x25516e8]` 唯一 STR 传 `0x31b7f50` ≠ `0x1803b64`（CONFLICT）、`0x1803ba0` 的 `x0` 收敛为 `B+k`，维持 222/1 与 G4 BLOCKED；`0x17b516c blr x0` 一跳目标 VERIFIED = APP `0x3adaf18` 描述符链节点 `+0x8` 静态函数指针（首个 `0x33f7bb0`、共 7 个 `w0==0` 可达目标，仅传整数 ID 至 OS `0x185b230`），非登记表 `+0x8` 占用整数、非有界证据支持的运行时回调；`0x17b5540` getter 输出槽 `x20` 来源四流 0 直接引用 UNTESTED；无 OS 回写 `[0x3adaf18]` 或 `+0xc`→`w1` 传播，docs/286 NO 仍成立、CONFLICT 0，P=P2 与 AF 归属 INFERENCE、维持 222/1 与 G4 BLOCKED；双版 `116` 各追加 2 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.36-r26-os-indirect-calls`）与项目侧两份跟踪器同步；**不输出补丁地址、不进 G2/G3/G4、不触真机/刷写路径，真机 NOT TESTED。**

> 2026-12-30 第 25 轮（docs/295 两份，离线同步，`STATIC ONLY` / `VERIFIED` / `UNTESTED` / `INFERENCE` / `NOT VERIFIED`，真机 NOT TESTED）：新增 2 份内部文档 `docs/internal/295_OS_BSS_REGISTRY_CLOSURE_2026-12-30.md`（114 行 / 15,839 B）与 `docs/internal/295_INDIRECT_REGISTRY_1803B64_2026-12-30.md`（91 行 / 11,210 B，README 82→84 份）：295 OS BSS 登记表 `0x28ad9e0` 精确 21 条 ADRP 引用（OS 15 ADRP+ADD + 6 直接 `[x,#0x9e0]`，APP 0）、核心区 `[0x17b50fc,0x17b5820)` 23 条表内 MEM，无经 `+0x10` 指针回写 `[0x3adaf18]`、无 `+0xc` 传播到 `0x4c90d08`/`0x4a5cce8` 的 `w1`，docs/286 NO 仍成立、CONFLICT 0，`0x17b516c blr x0` 与 `0x17b5540 x20` 来源 UNTESTED；295 间接注册链四流 8B qword / 精确 ADRP 页 `0x1803b000` / 精确 ADR 均 0、`0x2550000`/`0x2551000`/`0x296a000` 111 窗无指向 `0x1803b64` 的间接构造，新发现 APP 两处直接 BL `0x1803b64`（`0x2d56c30` 排他 `0x1fdd3/4`、`0x2f24d18` 实参 OS BSS `[0x29e3584]`/`[0x29e3588]` 有界未证达），维持 222 排他 / 1 有界未证达、G4 BLOCKED；双版 `116` 各追加 2 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.35-r25-os-bss-closure`）与项目侧两份跟踪器同步；**不输出补丁地址、不进 G2/G3/G4、不触真机/刷写路径，真机 NOT TESTED。**

> 2026-12-30 第 24 轮（docs/292–294，离线同步，`STATIC ONLY` / `VERIFIED` / `UNTESTED` / `INFERENCE` / `NOT VERIFIED`，真机 NOT TESTED）：新增 3 份内部文档 `docs/internal/292`–`294`（README 79→82 份）：292 LAZY/PARAM 22,131,168 B 三页 ADRP 0、6 qword 字面量 0，OS `0x185d974` 入口不写 `[0x3adaf18]`、仅经 `0x17b52ac` 登记指针到 OS BSS 表 `0x28ad9e0`，docs/286 NO 未推翻；293 223 入口中 222 处静态排他 `0x1fdd3/4`（13 处 `0x1e18278+(x<<6)` 表与加数上界收敛 VERIFIED），仅 `0x1803ba0` UNTESTED；294 `0x1803b64` 零静态直接引用、`x0={u32 base,u32 count,u8 *src}`，无法收敛排他 `0x1fdd3/4`，维持 222 排他 / 1 有界未证达，G4 BLOCKED；双版 `116` 各追加 4 条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.34-r24-t3-lazy-lut-bound`）与项目侧两份跟踪器同步；**不输出补丁地址、不进 G2/G3/G4、不触真机/刷写路径，真机 NOT TESTED。**

> 2026-12-30 第 22 轮第三批（docs/284–289 + `tools/viewer/` 文本源码，STATIC/DOC SYNC ONLY / CITED / VERIFIED / CONFLICT / INFERENCE / UNTESTED / HOST ALGORITHM PREVIEW，真机 NOT TESTED）：新增 6 份内部文档 `docs/internal/284`–`289`（README 71→77 份）——284 FujiMod 上游 GitHub 对照（本机 exe/CLI/controls.json 与 `openfugaku/openfugaku-tools` 同源强证据、上游公开 GUI 前端源码但远端逐字节 SHA/Releases 资产/GUI 二进制下载未取得）；285 官方 `--actions` 固件逻辑键名与查看器蛇形 id CONFLICT、7.30 映射 VERIFIED、仅文本探针与增量设计（09:42 宿主门槛 FAIL 未启动）；286 T3 目录表交集 = NO 有界 VERIFIED 并派生订正 docs/278 §4；287 `0x17baba4` 756 调用窗无 `0x1fdd3/4` 复合量、缓存→非易失同步链有界未检出、写入/持久化 NOT VERIFIED；288 上游 GUI 源码公开≠本机官方 GUI（本机 `/fuji` 为 WEB MOCKUP，合并 docs/84 路线 A）；289 官方 `picture`/`FUJIMOD_WAVEFORM=1` 源码 VERIFIED + 24 帧 HOST ALGORITHM PREVIEW（非模拟器帧）。`tools/viewer/` 仅同步 `fuji_shell.html`（1108 行）、`server.py`（464 行，含 `/fuji`、`/classic`、`/dynamic`、`/api/actions-controls` 与 `RUN_LOCK=RLock` 死锁修复）与简短 README，不含 assets/dynamic 帧/runs/golden/JSON/TOML/模拟器二进制。双版 `116` 各追加 284–289 六条证据行，`STATUS.md`、`CHANGELOG.md`（`v0.3.32-r22-upstream-viewer-dynamic`）同步；增补 docs/290–291（`docs/internal/README.md` 77→79 份，双版 116 各再追加 2 行）：290 路 2 `0x4c90d08` 三写者值域 `{0,1}` 有界 VERIFIED、路 1 `0x4a5cce8` 有界 0 写者但 BSS 运行期 UNTESTED、docs/286 NO 未推翻；291 OS `0x17baba4` 223 处动态 `add/sub` id 入口 209 处静态区间排他 >`0x1fdd4`、14 处有界未证达、`0x1fdd3/4` 运行时写入仍 NOT VERIFIED、G4 BLOCKED；`CHANGELOG.md` 新增 `v0.3.33-r23-t3-writer-lut-bound`。**仅同步证据与文本源码，不改证据结论、不进 G1/G2/G3/G4 或真机/刷写路径，真机 NOT TESTED。**

> 所有条目带**证据等级**与**作用域**。作用域只有四种：`真机 X-H2S` / `模拟器 fujimod` / `host` / `社区他机`。

> **2026-12-30 第 22 轮第二批（docs/276–283，离线同步，`STATIC ONLY` / `DOC ONLY` / `CITED` / `VERIFIED` / `INFERENCE` / `UNTESTED`，真机 NOT TESTED）**：
① [276 号文档](internal/276_FUJIFILM_GITHUB_TRACKING_2026-12-30.md) 相对 260/265 去重新增 5 个外部仓库簇（openfugaku-tools、gfx100s2-enhanced、fujifilm-x-t2-cfw、camera-firmware-modernization、keystone-xt30-web），官方仍 7.31/2026-11-10，CITED 禁平移。
② [277 号文档](internal/277_SD_BOOT_PROTOCOL_LOCAL_CHECK_2026-12-30.md) v51 combo `ffboot.bin` 150,999,492 B = `0x90011C4`，协议项 12 合规 / 2 不确定 / 0 不合规，`@0x1fa10`/`@0x1fa18` CRC-32 `0x397a673f` 与 10 段零 run 自洽；#13 `@0x9002000` 越 EOF 3,644 B、#14 同机型真机接受为硬阻断；本地字段自洽≠真机可启动/可刷，docs/268:70 订正已在。
③ [278 号文档](internal/278_TABLE_DISPATCHER_STATIC_2026-12-30.md) `0x32a0b70` 以 `idx=w0&0xffff` 统一索引 41 项并行表覆盖 T1/T2，`k=w19*w26+w27` 运行期值 INFERENCE；T3 仅 `0x3adaf10→0x3a22cb8`；有界窗口未见同时索引 T1/T2/T3 的单一派发器，P=P2 与 AF 补丁冻结。
④ [279 号文档](internal/279_PHOTO_LUT_FILMSIM_ANCHORS_STATIC_2026-12-30.md) 订正 `0x1f3eaa8`/count=4/`0x169b750` 在 OS stream_00 非 APP，4×`0xb640` parity-bank 与 APP setter `0x31796d0` 编码 VERIFIED/业务名 INFERENCE；cube 槽由循环计数或 `0x1fdd3/4` 决定（有界），未见 `CUSTOM_LUT`/`USER_LUT` 加载标识。
⑤ [280 号文档](internal/280_52MB_ACCEPTANCE_FALSIFIABLE_CRITERIA_2026-12-30.md) `+52,322,352 B` 接受分 L1–L5 + 条件门禁可证伪判据，#13 独立判据 O-A/O-B/O-C，§2 仅文本授权探针方案（前置授权/备份回滚、只读观测、PASS/FAIL/INCONCLUSIVE），无补丁字节/刷写命令。
⑥ [281 号文档](internal/281_LUT_MONITOR_ANCHOR_CROSSCHECK_2026-12-30.md) 27 锚点 21 VERIFIED（A01–A12、A14–A18、A22–A25）+ 2 CONFLICT（A21 `0x3180244`、A27 `0x318e338`）+ 4 UNTESTED（A13/A19/A20/A26）；显示路径与照片库仅共享查表读取编码，外部 7.30/7.31 锚点 CITED 禁平移，不进 G1 补丁/打包。
⑦ [282 号文档](internal/282_FOCUS_SPEED_STABILIZER_ANCHORS_2026-12-30.md) S-curve/虚拟稳定器 17 窗口有界负结果（与 9 AF 目标 0 直接引用，0≠不存在），仅官方 AF/DIS/EIS 命名陈述、无固件注入入口、AF 补丁冻结，唯一步纯 host 数值原型。
⑧ [283 号文档](internal/283_PHOTO_LUT_SLOT_PERSISTENCE_STATIC_2026-12-30.md) `0x1fdd3/0x1fdd4` 字节缓存 GET 与派生槽字节喂 `0x169b750` VERIFIED，持久化/菜单归属 NOT VERIFIED（INFERENCE），自定义 LUT 加载有界未见；唯一步预筛 `0x17baba4` 调用者。
**不改源码/证据结论、不触真机/真实 SD/刷写路径；docs/284 与查看器 `/fuji` 外壳留下一批。**
> **2026-12-30 第 22 轮第一批（docs/272、273、274、275 + 257/261/263 勘误 + 268 订正行，离线同步）**：① [272 号文档](internal/272_G3_THROUGHPUT_SOURCE_STATIC_2026-12-30.md) `VERIFIED` 计时口径无缺陷，run D 2.66x 排序：宿主 CPU 争用 INFERENCE（机制 VERIFIED）、VEH 4 MiB/fault 与 5×128 MiB TCG 内存压力机制 VERIFIED/触发 UNTESTED、TB 失效放大机制 VERIFIED/触发 UNTESTED；排除日志/PNG/SD/spin/Dynarmic；三条宿主侧最小缓解候选不改 guest 语义与门禁，唯一下一步隔离 run E + CPU/内存/硬页错误率同步采集。② [273 号文档](internal/273_ARREBOL_RE_AF_CROSSCHECK_2026-12-30.md) 13 条外部锚点 12 VERIFIED 编码/局部流 + 1 CONFLICT（`+0x149a0`→`+0x169a0`）；Fix1 `0x3448360 e0 00 00 54` NOP 后落 `0x3448364` 绕过失效路径、旧 caveat 证伪、业务归属 INFERENCE/UNTESTED、`0x14000007` 禁用；外部 SD RAM 小补丁路线零可平移。③ [274 号文档](internal/274_EXTERNAL_FEATURE_REUSE_SCOPE_2026-12-30.md) 9 项功能外部借鉴矩阵 CITED/禁平移/真机 NOT TESTED；反挤压无官方内建与公开 RE 锚点；订正外部 `0x1d1dd88` 为 X-T5 旧锚点、7.30 候选 `0x1f3eaa8`/count=4/`0x169b750`；PLAN ONLY。④ [275 号文档](internal/275_AF_P_PARENT_CONTEXTS_STATIC_2026-12-30.md) 7 个父入口 BL=0/B=0/qword=1 三路独立触发路径、有界窗口未发现单一分派器（UNTESTED），P=P2 仍 INFERENCE、AF 补丁冻结；257/261/263 两版标题下各追加 2 行中文勘误（旧「静态三选一」作废→三个独立 caller，P3→`0x480c1d0`），268 仓库版补同步 `docs/277 §3` 订正行；两份 116 追加本批条目，`docs/internal/README.md` 59→63 份。**G3 仍 FAIL、AF 补丁冻结、`EMULATOR ONLY` / STATIC ONLY / CITED，真机 X-H2S NOT TESTED；本批未跑模拟器/未触真机、SD 卡、固件 DAT 原件或刷写路径。**

> **2026-12-30 第 19 轮第二批（docs/263、268、269 + `tools/check_g3_pass.py`，离线同步）**：① [263 号文档](internal/263_AF_STATE_ALIAS_WRITERS_STATIC_2026-12-30.md) `STATIC ONLY` / v7.30：A 四分支体与一级被调 0 条 T(`P+0x169a0`) 派生 store、B 1,328 个常量作者候选 0 命中、C 事件 `0x17de`→OS 接收端未见回写 P 字段；**有界 0 命中≠无写者**，P=P2=`0x4940588` 仍 INFERENCE（P 静态三选一），转向 `0x345aeec` 三处调用点上级触发条件收敛运行时 P 选择。② [268 号文档](internal/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md) 只读差距审计（不追加 116）：前任「唯一可交付」仅 G1/G2 + 模拟器 `--patch` 运行时等价注入，不是 SD 启动 patched ffboot；当前只能称离线研究用 combo 实验卡 + G3 FAIL + AF 未证 + 真机未测。③ [269 号文档](internal/269_G3_ISOLATED_RUN_E_2026-12-30.md) 宿主 6 次 CPU 76/57/25/56/74/49%、`fujimod-emulator.exe` 均无，未达连续 3 次 ≤40%，**严格未启动 run E**；无新 dump/RESULT/SHA/吞吐/cut。④ 新增只读离线校验器 `tools/check_g3_pass.py`（21 项，`python tools/check_g3_pass.py <run_dir>`，PASS=0/FAIL=1；run B/C/D 回归全 FAIL、无待确认 SHA），不改门禁脚本或核心字节。**G3 仍 FAIL，`EMULATOR ONLY`，真机 X-H2S NOT TESTED；本批未跑模拟器/未触真机、SD 卡、固件 DAT 原件或刷写路径。**

> **2026-12-30 第 19 轮第一批（docs/264、265、266、267，离线同步）**：① [264 号文档](internal/264_G3_THROUGHPUT_DIAG_AND_RUN_E_2026-12-30.md) `VERIFIED` 日志/算术 + `run_report.rs:139`：run C→D 101.0354→268.5942 host s/guest s（2.66x），前段 0.9508x/0.9732x，退化全在 guest 1.442 s 后（后段 4.4561x）、guest 单位工作量未增；CPU 08:49 90%、08:51:59 11%，**未启动 run E**、无悬挂进程，**G3 仍 FAIL**（`EMULATOR ONLY`，真机 NOT TESTED）。② [265 号文档](internal/265_FUJIFILM_TRACKING_2026-12-30.md) 12-29 增量 5 条：Fix1 极性反转「NOP=CONSERVA 测量」、Fix2 被否（`36000`=levelsens 360.00°，禁止应用）、Unicorn 7.30 pixel-identical 且不建模 AF、放弃闭源 FUJIMOD.BIN、OpenGateXT5 v0.4.0；官方无新增，全部外部成果真机未测/不可平移。③ [266 号文档](internal/266_SHORT_MID_LONG_TERM_ROADMAP_2026-12-30.md) 为 PLAN ONLY 三层路线图（S1–S3/M1–M4/L1–L5 + 卡点决策表），**不追加 116**。④ [267 号文档](internal/267_EXTERNAL_FIX1_POLARITY_CROSSCHECK_2026-12-30.md) `STATIC ONLY` 本地交叉核对：门控 SHA `283b2440…d7aa`、`0x3448360 e0 00 00 54`、NOP 后 APP SHA `9a356f38…92f4`；`b.eq` 侧须过三重条件才进 `0x34483a8..0x34483f0` 5 点 `2`/`0x800` 写入，方向与 NOP=CONSERVA 一致、与旧 `FIX_SPEC_730.md` 矛盾；Fix2 五处 `36000` 在 OS stream_00 属 360.00° 水平角、**禁止应用**；本地四值 2/3/5/4 与外部二值简化有粒度差异，`+0x149a0` 笔误应 `+0x169a0`；**AF 归属/写者、效果/极性、真机全部 UNTESTED**。本批未跑模拟器/未触真机、SD 卡、固件 DAT 原件或刷写路径。


> **2026-12-30 事件 `0x17e6` 下游 `P+0x169a0` 指针消费有界静态追踪（[261 号文档](internal/261_AF_GATE_EVENT17E6_DOWNSTREAM_STATIC_2026-12-30.md)，STATIC ONLY / v7.30 / 真机 NOT TESTED）**：精确 `0x17e6` 仅 `0x34498d8` 发射与 `0x3448ab0` 分派 2 处；`[sp,#0x58]` 窗口 `0x3447abc..0x3447ebc` 2 写/0 reload/0 作 store 基址，发送/接收链 `0x34498b0..0x34498e4`、`0x344958c..0x34495ec` 与 OS/APP 段仅搬运指针值；消费者 `0x344e734` 读 `x20=P+0x169a0`（P2=`0x4940588`）→ `ldr w0,[x20]` → `cmp w0,#2/#3/#5/#4`，与 Fix1 `cmp w1,#2`、caller2 `cmp w0,#4` 同字，为四值状态消费端（字节 VERIFIED，P=P2 INFERENCE）。`0x344e734..0x344fc8c` 1366 ins/147 store 与 6 个一参被调间接写 0 命中，排除写常量 2 到 Q 的 `0x344e9ac/0x344e9b0` 假阳性；**0 命中≠无写者**，docs/259 §6 唯一下一步已按界穷尽为负结果，替代方向 A/B/C 见 261 §6；AF 归属未证、无补丁/刷写建议。

> **2026-12-30 G3 宿主负载就绪评估（[262 号文档](internal/262_G3_ENV_READINESS_OR_RUN_E_2026-12-30.md)，HOST VERIFIED + 模拟器基线，真机 NOT TESTED）**：宿主 G5400 三次 CPU 采样 68%/39%/58%（均值约 55%，DSH NEXT/dwm/Intel/msedge/火绒，非本项目；`fujimod-emulator.exe` 0），因第 3 次 58% > 40% 阈值**未启动 run E**；既有基线仍为 `run_g3_v5core_d/RESULT.md` `FAIL`（`wall-clock-limit`、`elapsed_s=729`、`guest_seconds=2.601`、268.5942 host s/guest s、G3.1 `125b102f…` ≠ golden `1758d7ab…`、G3.5 5/6、cut row 222/x=382、`hist_sum=13224232`）。**G3 仍 FAIL（`EMULATOR ONLY`）**；唯一下一步为隔离 CPU 争用、连续核验 ≤40% 且无模拟器进程后仅以 `OUT` 为差异执行完整预算 run E（`timeout 780`、`--seconds 8 --wall-seconds 720`），若吞吐仍 >~101 host s/guest s 先定位退化来源。

> **2026-12-29 Fujifilm 破解网络情报增量（[260 号文档](internal/260_FUJIFILM_TRACKING_2026-12-29.md)，纯离线只读）**：4 条实质性新增——`SaltyFish0309/OpenGateXT5` v0.3.0（X-T5 Ver.4.32 RAM-only 3:2 Open Gate + Touch-AF 修复，SD Boot v1 源自 `justjake/fujimod`，方法学间接相关、不跟进产物）、`ocf-archive/fujifilm-x-h2s-firmware-tools`（X-H2S v7.49 Ghidra 12.2 研究工具，无直接可用成果）、Fujifilm 2026-12-14 官方修改固件警告（经 Fuji Rumors 转载，风险/门禁背景）、`openfugaku/openfugaku-tools#1526`（X-E5 1.12 SD boot + RAM patch 自述，弱相关）。已核对 docs/244 / fujimod.com/bodies/x-h2s/ / FujiMod 0.3.1 / 官方下载页；未覆盖 Reddit/X/Discord/中文论坛逐帖与官网原公告 URL。**外部项目对本项目的 X-H2S 均真机未测 / 不可直接平移。**

> **2026-12-29 AF Fix1 门控全局字 `0x4940588` 写者有界静态追踪（[259 号文档](internal/259_AF_GATE_FIELD_WRITERS_STATIC_2026-12-29.md)，STATIC ONLY / v7.30）**：Pass A/B/C 约 11 万条解码窗口、无全局 CFG；精确目标命中 1 条 LOAD `0x3327828 ldr w0,[x0,#0x2dc8]`（后 `cmp w0,#4`），**直接 str 写者 0 条、索引 store 候选 0 条**；Pass C 11 条仅 disp 数值巧合。新发现 P 派生精确地址形成并 spill（`0x3447ab0..0x3447abc`，`P+0x169a0` → `[sp,#0x58]`），经 `bl 0x34498b0` 进入事件 `0x17e6`，callee 仅复制指针值；7 处 P 派生访问全为读。**0 写者 ≠ 无写者**；AF 归属未证；唯一下一步追事件 `0x17e6`/`0x344958c` 下游指针消费；真机未测。
> 「模拟器通过」**永不**等于「真机通过」。

> **2026-12-29 frame 桥尾部静态核对与本机查看器（最新补充）**：[255 号文档](internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md) 显示 frame 桥 `0x9001000` 在 `rc==0` 后刷缓存并 `blr x16(0x18a2fd4)` 把画布作为源提交给 OS，**不写画布**，进一步排除「core 完成后恢复快照」；`g31-diag` 已逐字节证明 G3.1 是 3 s `guest-time-limit` 在末次 core 57.67% 处截断（二进制无缺陷），5 s/480 s 重跑 `run_g3_v5core_c` 进行中，结果未出前 G3 仍记 FAIL。本机查看器 `http://127.0.0.1:49773` 已上线并修正默认 5 s/480 s。`VERIFIED` / `STATIC ONLY` + `HOST OVERLAY` + `EMULATOR ONLY`；真机未测。

> **2026-12-29 G3 预算扩展 D（8 s / 720 s）仍撞 wall-clock-limit、吞吐退化 2.66x（最新，[258 号文档](internal/258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md)）**：`run_g3_v5core_d` 仅 3 处预算参数替换，仍 FAIL：`stop_reason="wall-clock-limit"`、`guest_seconds=2.601`、`wall_seconds=698.6133843`、**268.5942 host s/guest s**（较 run C 101.0354 退化约 2.66x，guest 进度反更少）、CPU0 PC `0x60006b0`。G3.1 画布仍为 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`（first_diff=776028）；G3.2/3/4 PASS、G3.5 5/6 PASS；scratch `hist_sum=13224232`（host `16711632`，~79.1%）、精确 cut = row 222（0-based）/ x=382（到 cut 与 host_parity 0 差异）。本机查看器默认已改 8 s/720 s、timeout 780 并重启于 `49773`（PID 4408，仅本机工具状态，不宣称 G3 通过）。**核心结论**：增加墙钟预算未解决，吞吐退化 2.66x 是主要变量；唯一下一步为隔离宿主 CPU 负载后在吞吐 ≤~101 host s/guest s 下重跑完整 ≥8 guest s 网格，或先定位退化来源（17:58 截止本轮不执行）。`VERIFIED-RUN` / `EMULATOR ONLY`；G3 仍 FAIL，真机 X-H2S NOT TESTED。

> **2026-12-29 AF Fix1 `P+0x169a0` 门控字段静态收窄（[257 号文档](internal/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md)，STATIC ONLY / v7.30）**：Fix1 门控 `0x344835c cmp w1,#2; 0x3448360 b.eq 0x344837c` 读全局 u32 `0x4940588`（切片 `0x3448350..0x344837c` SHA `283b2440…d7aa`）；同字第二消费者 `0x3327828 ldr w0,[x0,#0x2dc8]` → `cmp w0,#4` → `strb w1=1,[x20,#0xc7a]`（切片 `0x3327754..0x332783c` SHA `78001e70…c427`），为多值状态/枚举而非布尔；业务命名/AF 归属 INFERENCE/未证；有界负结果不称无写者；工具链 Python 3.13.17 + Capstone 5.0.7，APP 切片 SHA `86c8c9f0…764f`；唯一下一步有界追 `0x4940588` 写者（含 `0x49297c0+0x16dc8`）。无 AF 载荷/补丁/模拟器/真机证据，real X-H2S NOT TESTED。

> **2026-12-29 口径订正（最新，[256 号文档](internal/256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md)）**：上条 docs/255 关于「5 s/480 s 是正确最小修复」与查看器默认 5 s/480 s 的判断**已由 run C 证伪并订正（原文保留）**。`run_g3_v5core_c` 仍 FAIL：`stop_reason="wall-clock-limit"`、`guest_seconds=4.637`、`wall_seconds=468.5013613`、101.0354 host s/guest s、T0=`1798535860`、T1=`1798536344`、`EXIT=0`、`elapsed_s=484`、CPU0 PC `0x60005e4`；G3.2/3/4 PASS、G3.5 5/6 PASS、G3.1 画布仍为 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`，scratch 截断 row 131（0-based）/ x=576、`hist_sum=7823144`（host `16711632`）。需按 ~101 host s/guest s 放大墙钟预算（`INFERRED`，不改二进制）；查看器默认改 8 s/720 s（timeout 780）由另一任务执行。**唯一下一步**：等待 `g31-rerunner-d` 的 run D（8 s/720 s、timeout 780）结果；G3 仍 FAIL，`EMULATOR ONLY`，真机 X-H2S NOT TESTED。

> **2026-12-29 口径订正（用户）**：当前不执行真机步骤仅因**暂无真机**，不是永久禁令；后续具备指定机身与回滚条件后按 `docs/115` 独立门禁推进。**模拟器允许运行**，结果按 `EMULATOR ONLY` 标注且不等同真机。
> **2026-12-29 AF/追焦 `0x3328500` 状态路径静态复核（最新，AF 主线）**：[254 号文档](internal/254_AF_FIX1_STATE_PATH_STATIC_VERIFY_2026-12-29.md) 订正 `0x3328500` 为**无静态可见调用者的诊断快照读取/记录入口**（全段 `bl 0x3328500` 0 命中，不进入 dispatcher），作废 docs/248/249 的「父函数调用打印状态」说法；硬件表锚点勘误为 P1[17]/[21]/[27]=`0x32c0b38`/`0x32c0c6c`/`0x32c10c0`、P2[18]/[22]=`0x32c2da0`/`0x32c2e84`（旧 14/18/24、15/19 差 2 不得混用）；caller1/caller2 仅门控事件 `0x17d1`/收尾，w19 写者集中在 `0x32a6b8c`/`0x32a7468` 两个 CFG 验证 switch，五 handler 最小可达 `(w19,w27)` 为 `(6,3)`/`(8,4)`/`(11,13)`/`(5,4)`/`(8,3)`，`mov w0,#2` 0 处直接消费分支。`VERIFIED` / `STATIC ONLY`、scope v7.30；无 AF 改善证据，动态/实机未测。

> **2026-12-29 wave_core v5 双桥同步与 G3 模拟器验证（最新，波形主线，G3 整体 FAIL）**：[253 号文档](internal/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md) 记录 frame 桥 `0x9001000` 偏移 `0x101` `0xE1→0xF5` 与 combo 桥同步（新补丁 SHA `69052f04…e732`，4,807,786 B；`verify_v5_static.py` V5.1..V5.10 全 PASS），并订正 [252 号文档](internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md) §3 快照头地址为 `0x63AEEFA4`（旧 `0x630AF024` 差 640 B）。`run_g3_v5core_b`（228 s、`EXIT=0`、`guest-time-limit`）：G3.2–G3.5 PASS，**G3.1 画布 FAIL**（SHA `125b102f…14bcc` ≠ golden `1758d7ab…dc694`；面板逐字节等于快照 payload，无边框/墨迹/标签，rc=0）。`VERIFIED`（静态 + 模拟器运行）/ **`EMULATOR ONLY`**；不标 G3 PASS，根因待 `g31-diag`，真机未测。
> **2026-12-29 波形幂等/固定底图 host 对照评估（波形主线）**：[251 号文档](internal/251_WAVE_IDEMPOTENT_BACKDROP_HOST_EVAL_2026-12-29.md) 在 [250 号文档](internal/250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md) 基础上对照三变体：仅把 `BACKDROP_KEEP_Q100`/`LABEL_KEEP_Q100` 改为 0 或 1 **不幂等**（pass1→2 漂 2410/8368 px，约 26 次收敛，因 `signal_band=(0,h)` 把面板纳入直方图自采样）；固定底图快照 C（46,600 B 面板快照 + 每帧恢复面板并跳过再次压暗）pass1..30 SHA 全等 `1758d7ab14952d5a…`，严格幂等（相对基线 pass1 差 3328 px、pass26 差 11163 px/32858 B，面板外 pass1 差 0 px）。订正 250 §3 的初步方向：非幂等有累积压暗 + 信号自采样两个来源。`VERIFIED` / host overlay；未编译 AArch64、未进模拟器/卡、真机未测。
> **2026-12-29 wave_core v5 固定底图幂等 AArch64 核心与桥静态绑定（最新，波形主线）**：[252 号文档](internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md) 落地 251 号 C 方案为纯整数 `no_std` AArch64 核心（`wave_core.bin` 7086 B ≤ 7114，SHA `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`，0 FP/SIMD/reloc/undef，`wave_render_rgba` `O=0x17a8` ⇒ 卡布局入口 `0x60017a8`）；scratch 尾部 4 u32 头 + 46,600 B 面板快照，采样前恢复，30 遍逐字节等于 docs/251 C golden `1758d7ab14952d5a…`。v5 桥变体 468 B 相对 v4 仅 1 字节不同（偏移 `0x15D` `0xE1→0xF5`），V5.1..V5.9 静态门全 PASS。`VERIFIED` / host overlay + 静态；**无新模拟器运行、无卡镜像、无真机证据**，真机显示/format/control 字/MMIO 读安全性/启动回滚全部 `未测`。§3 已按 [253 号文档](internal/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md) 订正快照头地址为 `0x63AEEFA4` 并补双桥同步要求。
> **2026-12-29 G3 画布 47 像素差异归因（波形主线）**：[250 号文档](internal/250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md) 用 `wave_core_v4` host 参考实现把同一 seed 连续渲染 15 次 = observe dump、26 次 = combo dump，均逐字节相等（`VERIFIED` / `host overlay`；输入为历史 `VERIFIED-RUN`/`emu` dump，非新模拟器运行）。47 px 差异来自 `dim_backdrop` 的 `src*55/100` 累积非幂等调暗（15 vs 26 次未收敛），不是 combo 桥 ctrl 探针；combo enter 计数 27 与 26 次的差 1 未证。下文 §0 速览中「与一次 observe 运行差 47 px，原因未定」按本条订正。真机仍未测。

> **2026-12-29 41 行分发表状态转移（最新）**：[249 号文档](internal/249_AF_FIX1_DISPATCHER_STATE_TRANSITIONS_2026-12-29.md) 订正 `0x3328570` 为空 `ret` stub，定位三表写者，反推 5 个 P1/P2 handler 的 `(w19,w27)` 状态组合与默认返回码 `2`；并订正 248 号的「父调用点 +8 命中 P1/P2」为**代码布局相邻**（非同一函数）。仅 HOST 静态，无模拟器/真机/AF 改善证据。

> **2026-12-29 后续（用户 m01671）**：当前优先级是**波形图 + 对焦/追焦优化**；新增 [244 号外部 AF 线索静态复核](internal/244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md)。本轮无新模拟器/新卡/真机结果。下文 G3 仍是最近一次模拟器证据；F3 guides 与 ctrl format 复核是备选，不再列为唯一下一项。

> **2026-12-29 静态追踪前一步**：[245 号 AF Fix1 ctx/事件块静态追踪](internal/245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md)。只读 Capstone 确认 `ctx=0x4b13620`、`P/Q/R` 源块的复制路径与更新泵读取方式，未证业务语义或 AF 效果。

> **2026-12-29 ctx 头块访问扫描（前一步，解释已由 docs/246 补正）**：同文档 [§6](internal/245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md) 记录单遍线性常量追踪：APP `ctx[0..0x30)` 有 21 条直接访问，全为读、写 0；9 个调用实参候选都在 `ctx+0x2170` 之后；OS/lazy 同法为 0 条，三段镜像也无指向头块的对齐 raw 字面量。**只是有界 host 静态输出；不再表示写者未知或头块疑似只读/恒零。**

> **2026-12-29 event 0x17d1 写者链（最新）**：[246 号文档](internal/246_AF_FIX1_EVENT_17D1_WRITER_CHAIN_2026-12-29.md) 记录发送 wrapper `0x345aeec` → OS `0x17eecb8` → handler `0x3447c48` 预置 destination=`ctx`，OS `0x17eeee8`/`0x17f20c8` 将 0x30 B payload 复制到 ctx，再由 handler 复制六 qword 到 `ctx+0x3458..3480`。仅 3 个直接 BL 调用点（`0x32e0e70`、`0x3327a9c`、`0x33f6250`）；指令/寄存器方向为 host 静态 VERIFIED，memcpy/API 语义为 INFERRED。**未运行、未证业务触发/字段语义或 AF 效果，不形成补丁或候选。**

> **2026-12-29 调用者 CFG 与父调用（最新，入口订正）**：[247 号文档](internal/247_AF_FIX1_CALLER_CFG_CORRECTION_AND_PARENTS_2026-12-29.md) 用直接分支 CFG 确认三真实 caller 入口 `0x32e0a5c`、`0x33275b8`、`0x33f5e24`；旧记 `0x332672c`、`0x33f5188` 不到达对应 wrapper，归属作废。caller1/2 的正常返回在 CFG 中必经事件调用；caller3 有三字段非零门与旁路返回。另定位 7 个直接父调用（3/2/2），其前置指令写 `u16[0x4b1909e]=6`、`u16[0x4b190a8]=3` 或对象字段；仅 host 静态，业务枚举/字段语义及 AF 效果未证。所有旧“三调用者入口”表述以 247 为准。

> **2026-12-29 41 行状态分发表（最新）**：[248 号文档](internal/248_AF_FIX1_DISPATCHER_TABLE_LINK_2026-12-29.md) 只读反汇编证实 `0x32a0b70` 是 41 行并行表调度器，P1=`x25[27]=0x3787090`、P2=`x25[32]=0x37846a8` 为其第 27/32 行主 handler 表；docs/247 的 5 个 caller1/caller2 父 BL 调用点 +8 精确命中 P1[17]/[21]/[27] 与 P2[18]/[22]（标准函数序言），对应行记录偶数字节含这些索引各 1 次；caller3 两父点未命中。仅 HOST 静态 VERIFIED 指令/表项/字节，运行时命中、业务语义与 AF 效果未证，父点与 handler 入口相邻而非 dispatcher 直接调用。

## 0. 2026-12-29 当前状态速览（最新）

> **本轮是文档/只读审计同步，没有新固件验证或真机进度。** 本节取代下方 2026-12-25 快照中的过期口径。

- **无任何真机验证**：G4 仍为 `未测` / BLOCKED；没有可推荐上机的卡。
- **最新实验候选**：`card_out_v51_combo`，ffboot SHA-256 `ec5d7436009cfc6f6a3add49aaec1e2b673d76e1e8e176be52858efa8509b3d5`；468 B combo 桥在 `0x9000000`，7,114 B core 在 `0x6000000`，452 B frame 桥在 `0x9001000`。G2 静态 6 PASS/0 FAIL/2 NOT_RUN，卡级 4/0/0。
- **最新模拟器证据（docs/253，v5 core，G3 整体 FAIL）**：`run_g3_v5core_b`（EXIT 0 / 228 s / `guest-time-limit`），双桥同步后 G3.2–G3.5 PASS，**G3.1 画布 FAIL**（面板等于快照 payload、rc=0，根因待 `g31-diag`）；`EMULATOR ONLY`，不标 PASS，真机未测。见 [253 号文档](internal/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md)。
- **此前模拟器证据（v4 combo）**：combo 单次 G3，EXIT 0 / 276 s / `stop_reason=guest-time-limit`；magic `0xDEADBEEF`、rc 0、enter=27、geom_zero=27；ctrl0(`0x1B000260`)=0、ctrl1(`0x1B000264`)=1、both_zero(`0x1B000268`)=0；几何 `(w,h,stride)` 全 0；画布相对合成 seed 差 11650 px（bbox 723,182–955,231），与一次 observe 运行差 47 px 已由 [250 号文档](internal/250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md) 归因（15 vs 26 次连续渲染的累积压暗差；enter=27 与 26 次差 1 未证）。
- **必须一起读的限定**：G3 是 `boot --camera … --patch …` 的**运行时等价字节注入**，不是 SD 卡上 patched ffboot 的启动；`--patch` 带合成画布 seed，卡内没有该 seed。ctrl1=1 直接证明该路读回；ctrl0=0 本身不区分“写 0”和“未写”，both_zero 不是独立证据。**不能**把 11650 px 写成真机可见。
- **AF 静态线索（2026-12-29 后续）**：外部仓库 `arrebolmedia/xh2s-cine-mod` 给出的 X-H2S 7.30 OS 三处 MOVZ 地址和 APP Fix1 地址，经本地字节核对全部吻合（原字 `0x52919415`×2、`0x52919400`、`0x540000e0`）。本地反汇编确认 Fix1 是 `b.eq 0x344837c`，NOP 后落入 `[ctx+0x3408]` 计数路径。**仅 VERIFIED 旧字/位置 + INFERRED 控制流；AF 效果未测**。社区报的 15.9→24 次/秒来自 X-S20，不能写成 X-H2S。
- **上一步（已部分推进）**：纯静态追踪 AF Fix1 分支的 `[ctx+0x3408]` 读写者与 `w1==2` 语义；见 [244](internal/244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md) 与新增 [245](internal/245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md)。本轮确认 `ctx=0x4b13620`、`P/Q/R` 经 event 0x17d1 从 `[ctx+0..0x28]` 复制得到、event 0x17de 与更新泵 `0x34476b8` 使用这些指针；未证字段语义或 AF 效果。
- **下一步**：沿 [247](internal/247_AF_FIX1_CALLER_CFG_CORRECTION_AND_PARENTS_2026-12-29.md) 的 7 个直接父调用定位所在函数与前驱，查 `u16[0x4b1909e]/u16[0x4b190a8]` 的读者、caller3 对象三字段初始化和三个 x0 callee，并澄清 `w1==2` 语义；不应用补丁、不打包、不上机。F3 构图辅助降为备选（只有 host 静态 core，无专用桥、未进卡）；历史扫描见 [245](internal/245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md)、[246](internal/246_AF_FIX1_EVENT_17D1_WRITER_CHAIN_2026-12-29.md)，其他见 [243](internal/243_FULL_AUDIT_AND_NEXT_CANDIDATE_2026-12-29.md) 与 [242 combo G3](internal/242_COMBO_G3_EMULATOR_2026-12-29.md)。
- 下方 §1–§3 是 2026-12-25 版历史快照，用来保留当时证据，不应当作当前结论；当前以 [STATUS](../STATUS.md) 与本速览为准。

## 1. 四级门禁总表（2026-12-25 历史快照）

| 级 | 判据 | 结论 | 等级 / 作用域 | 备注 |
|---|---|---|---|---|
| **G1 静态** | BL 编码可反解 + `replaces` 规则 + 区间不重叠 + 0 FP/SIMD + 0 重定位 + 桥↔核机器绑定 | **PASS** | `VERIFIED` / host | selftest 8/8；20 对 `movz/movk` 常量逐字解码 |
| **G2 打包** | 整卡 < 256 MiB（文件长度，不是地址）+ 与 stock 差异全落声明区间 + 逐字节 payload | **PASS** | `VERIFIED` / host | 探针卡 22/0、v4 双钩卡 34/0、v5.1 卡 33/0 |
| **G3 模拟器** | hook 命中 → 桥 → `blr` → 核执行 → 写回 magic/rc/ctrl → 画布出现像素 | **执行 PASS / 渲染 PASS（需一次性守卫）** | `VERIFIED-RUN` / 模拟器 fujimod | 见 §2 |
| **G4 真机** | 真机 boot 后 OSD 帧里出现波形像素 | **未开始（BLOCKED：无真机）** | `未测` / 真机 X-H2S | 探针卡已备 |

**门禁纪律**：G1/G2 的 PASS 只证明「卡镜像逐字节自洽」，不能外推为「卡能上机工作」。

## 2. 已证实（2026-12-25 历史快照，模拟器 / host）

| # | 结论 | 等级 | 作用域 | 判据 |
|---|---|---|---|---|
| 1 | payload 被执行并写回结果槽 | `VERIFIED-RUN` | 模拟器 | 结果槽出现 `0xDEADBEEF`，stock 该处为 0 |
| 2 | hook → 桥 → `blr` → 核 全链跑通 | `VERIFIED-RUN` | 模拟器 | 核驻留区未损 + 结果槽写回 |
| 3 | 画布与 host 参考模型**逐字节一致** | `VERIFIED-RUN` | 模拟器 | `sha256 = a1be0ba7…0fca3`，RGB 差 `0/298,422` |
| 4 | 重入是此前 3.70% 残差的唯一来源 | `INFERRED` | 模拟器 | 拟合结论（N=15 与 dump 逐字节全等、`0.55^15 ≈ 1.27e-4` 量化到 0），非 call-trace 直接观测 |
| 5 | alpha 可强制为面板-only | `VERIFIED-RUN` | 模拟器 | 面板内 11,650/11,650 全 255；面板外 286,772 全 0；RGB 零差异 |
| 6 | 门控可开关（两套原型） | `VERIFIED-RUN` | 模拟器 | A：0 px / 793 px；C：0 px / 808 px |
| 7 | 帧桥可跑，但被运行时三元组所阻 | `VERIFIED-RUN` | 模拟器 | 三元组全零 → reject=39；补齐 (1062,1062,281) → reject=0、counter=21 |
| 8 | 结果槽语义随 payload 变 | `VERIFIED` | host | `+4` 可能是 rc 也可能是 ctrl0，读 dump 前必须知道包 |
| 9 | `replaces` 二选一是源码硬规则 | `CODE` | host | 跨度内必须带 stock sha256，跨度外必须 `null` |
| 10 | 21 个关键地址/编码项全数校验 | `VERIFIED` | host | BL 编码 15/15、原字 9/9、区间 0 重叠 |
| 11 | 波形核预算：L=6,862 ≤ P=7,114 | `VERIFIED-RUN` | host | growth headroom 252 B，距 scratch 仅 6 B |

## 3. 未闭合（2026-12-25 历史快照；继续标 `未测`）

| # | 缺口 | 当前状态 | 阻塞什么 |
|---|---|---|---|
| 1 | 真机 pixel format `(ctrl>>16)&3` | `未测` | 决定像素写入策略；format 2/3 禁写只是预案 |
| 2 | OSD 平面 stride / 像素排布 | `未测` | 波形可能"画对了但显示错位" |
| 3 | OpenVG → OSD 映射（`B1`） | `未测` | 画布是否真被消费，模拟器只证明到"画布有像素" |
| 4 | `0x6000000` 段在真机的归属 | `未测` | 若被固件当 heap/workspace，波形会随机消失或崩 |
| 5 | 真机可写性（页表 AP 位） | `未测` | 静态 7 个地址权限完全相同 → 静态不可判定；模拟器实测可写 |
| 6 | 7.31 固件地址 | `未测` | 7.31 不可平移，需重新定位 |
| 7 | 逐帧时机与输入帧来源 | `未测` | live view 帧怎么拿到，未闭合 |
| 8 | AF 决策链消费者 | `未测` | 通道对象存在，但等待者不在本镜像内 |
| 9 | 菜单项插入点 | 读侧已定位；写入侧 `未测` | 直方图设置的消费分支已定位到 `settings_get@0x2fabd30`（`VERIFIED` 静态 / host 反汇编；调用者计数口径未统一见 `docs/211` #10）。「A 新增第 30 项」要插字符串表（`未测`）、「C 复用勾选位」的写出侧与菜单事件钩未在真机验证（`未测` / 真机 X-H2S）；C/A 门控仅模拟器双原型成立 |
| 10 | 卡尺寸比 stock 大 +52,322,352 B | `未测` | boot 阶段是否接受，社区只在 stock 尺寸上验过 |

## 4. 已证伪（不要重试）

| 方向 | 为什么死 | 证据 |
|---|---|---|
| 运行时改固件代码段 | Unicorn TB 缓存阻断，改了不生效 | `已证伪` / 模拟器 |
| `loader_image` + `run_to_rec=False` 绕 boot ROM | `open.rs` 硬拒 XP5；identity 门先于该分支 | `已证伪` / host 源码 |
| 平移 GFX100 II / X100VI 地址 | 机型不同，地址语义不同 | `已证伪` / host |
| 重画固件菜单 | 固件已有菜单，catalog 0 命中 | `已证伪` / host |
| 刷机路线 | ECDSA 签名 + 硬砖先例 | `CITED` / 社区他机 |
| `at_ms=0` 打 BL 补丁 | 触发 reps 校验失败（期望 stock 原字、实际全零） | `已证伪` / 模拟器 |
| 独立 readout 卡读 vg/frame 桥的输出槽 | 同基址冲突，一个 BL 槽位只能挂一个 | `已证伪` / host 设计 |
| backdrop=0 假设解释残差 | 复算仍差 3.53%，帧底存在只是被压暗 | `已证伪` / host 复算 |

## 5. 四个「静默失效」教训

它们都不报错、不崩溃，只是**不生效** —— 比崩溃更危险：

1. 非载荷补丁（旧 AF 基线 `mov w0,#3000`）被混进波形卡 → 插机会顺带改对焦。
2. 门控槽写成 `0x1b00012c`（实为 frame counter）→ 门控静默失效。
3. `stock_len = 0x5E1A024` 越 EOF 36 B → 制造「overlay 需要 replaces」的伪问题。
4. 标志地址 `0x6400000` vs 桥读 `0x6800000` 混用 → 整卡恒跳过。

**新增观测纪律**：任何「看点」必须能区分成功与失败 —— 用 sha 判据、A0/A1、B0/B1、`b6` 0→1，而不是「恒亮即有事件」。

## 6. 渲染率 ≠ 视觉刷新率

| 量 | 定义 | 模拟器实测 |
|---|---|---|
| 渲染率 | `H_vg` 触发率（我们真正跑核的频次） | ≈ 39–40 次/s |
| 视觉刷新率 | 显示发布次数（眼睛看到"换图"） | ≈ 1.7 次/s（3 s 内 5 次发布） |

含义：我们画得很快，但屏幕只"出图"5 次。真机若"波形看起来卡"，先分清是**发布次数少**（显示链问题，与我们无关）还是**渲染次数少**（钩子/门控问题）。
