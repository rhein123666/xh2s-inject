## v0.3.74-r67-backref-anchor — 2026-12-31 第66轮 docs/375 同步与 `0x17ee800`/`0x17eec00`/`0x2884800` 三窗 + `0x3449400` 对照窗回指/分发表锚点有界静态核验（DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/375_BACKREF_DISPATCH_ANCHOR_2026-12-31.md` 同名不存在后逐字节复制项目版（120 行 / 12,998 B，UTF-8 无 BOM / LF，SHA256 `0d0c4eff…bba738a`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 计数 163→164（实测不含 README `.md` 共 164 份）并新增 375 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 375 一行（项目 CRLF、仓库 LF，旧行不改）。
- **docs/375（VERIFIED 有界静态字节 / UNTESTED；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：四窗 R1 `0x17ee800`、R2 `0x17eec00`、T1 `0x2884800`（全零静态表窗）、仅作对照 CTRL `0x3449400` 各 `0x400 B`；对五目标 `0x3447280`/`0x3448a00`/`0x34489fc`/`0x34498b0`/`0x344958c` 的 `ADRP+ADD`/`ADR`/`LDR literal`、原始 LE32/LE64 字面量（四窗 × 五目标 × 2 = 40 项）、表项 **0 命中**；CTRL 另有 4 条直接 `bl`（`0x344953c`/`0x3449584`→`0x34489fc`；`0x34497c4`/`0x34497f4`→`0x344958c`），属 PC 相对直接分支指令，**非指针/表项**；R1/R2/T1 直接 `bl/b` 对五目标亦 0（R1 43、R2 47、T1 0 条）；四窗 `ADRP+ADD` 解析结果均非五目标（R1 9 对→`0x277cb60`×8/`0x252f1a8`×1；R2 3 对→`0x277cb60`×2/`0x252f1a8`×1；T1 0 对；CTRL 6 对→`0x4c8ff78`/`0x4a5ca70`/`0x3a51ef8`/`0x34494fc`/`0x3a51f08`/`0x3449544`），`ADR`/`LDR literal` 0；共享非 `sp` 有效字段偏移无（四窗交集空，R1∩R2∩CTRL 仅通用 `{0x0, 0x8, 0x10}`，不构成共享结构体字段证明）；官方符号/含 `%` 格式串 **0**（四窗原始 `0x25` 字节均 0，4 条 4 字节可读串均为指令内机器码噪声排除）；不可证注册/表项关联，维持 **UNTESTED 与冻结**，不命名 AF/追焦状态机、不输出补丁地址或刷写建议；门禁不变（G3 FAIL、G4 BLOCKED、222 排他/1 有界未证达、真机 NOT TESTED）。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、真机 NOT TESTED、AF 归属未证与补丁冻结、不命名业务状态机、禁止补丁地址与刷写建议；有界 0 命中 ≠ 全局不存在、同窗共现 ≠ 注册/分发关联；未跑模拟器、未触真机/原件/真实 SD、未生成图片、未提交禁提交文件。
- **唯一下一步**：仅静态、≤`0x400 B` 窗、不建全局 CFG、不命名业务状态机，沿对照窗 4 条 VERIFIED 直接调用边（`0x344953c`/`0x3449584 → 0x34489fc`；`0x34497c4`/`0x34497f4 → 0x344958c`）核验被调入口首个 `≤0x400 B` 窗内是否存在经 `0x17eecb8` 分发或 `0x17ee940` 注册表回写、指回 `0x3448a00`/`0x3447280` 的表项或共享字段；若仍 0 命中维持 UNTESTED 与冻结，不命名 AF/追焦状态机、不输出补丁地址或刷写建议。

## v0.3.73-r64-descriptor-clear-anchor — 2026-12-31 第65轮 docs/374 同步与 `0x3449400` 类别注册描述符↔`0x17eec54` 清除路径有界静态锚点核验（DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/374_DESCRIPTOR_CLEAR_ANCHOR_2026-12-31.md` 同名不存在后逐字节复制项目版（92 行 / 14,015 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 计数 162→163（实测不含 README `.md` 共 163 份）并新增 374 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 374 一行（项目 CRLF、仓库 LF，旧行不改）。
- **docs/374（VERIFIED 静态字节 / INFERENCE / UNTESTED；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：描述符全模式 `x1=sp+0x58`、`[+0]=0x30`、`[+4]=0xb8`、`bl #0x17ee940` 全镜像仅 1 唯一窗 `0x3449400..0x3449800`（SHA `1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4`，类别 `0x93`/`0x94` 各一份，VERIFIED）；描述符 ↔ `0x17eec54` 清除路径共享唯一静态槽 `0x2884b60+(category-1)*0x18+0x10`（写 `0x17ee9bc`、读 `0x17eec2c`、清零 `0x17eec54`），写入值为常量合并 `0x000000b800000030`，**非代码指针**；与 `0x3448a00`/`0x3447280` 的静态指针/表项/共享非 `sp` 字段偏移 **0 命中**（18 项原始字面量各 0、`bl/b #0x17eec54` 0、`bl/b #0x17eeb74` 23 但与核心目标窗交集 0；静态表窗全零、运行期表项 UNTESTED）；唯一有界指针链 `0x3447ae4/ae8→0x3447280→0x34498b0→0x344958c→0x17eecb8` VERIFIED，但与描述符/清除路径的关联 **INFERENCE/UNTESTED**；官方符号/可核验格式串 **0**（90 窗，2 条机器码噪声排除）；不可证注册关联，维持 UNTESTED 与冻结，禁命名 AF/追焦状态机、禁补丁地址与刷写建议。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、真机 NOT TESTED、AF 归属未证与补丁冻结、不命名业务状态机、禁止补丁地址与刷写建议；同窗共现不等于注册关联、有界 0 命中 ≠ 全局不存在；未跑模拟器、未触真机/原件/真实 SD、未生成图片、未提交禁提交文件。
- **唯一下一步**：仅静态、≤`0x400 B` 窗、不建全局 CFG，对 `0x3447ae4/ae8 → 0x3447280 → 0x34498b0 → 0x344958c → 0x17eecb8` 与 `0x34494fc`/`0x3449544 → 0x34489fc`（含 `0x3448a00`）路径核验是否存在从 `0x17eecb8` 分发/`0x17ee940` 注册/`0x17eec54` 清除表回指上述入口的可核验静态表项、共享字段偏移、官方符号或格式串；若仍 0 命中维持 UNTESTED 与冻结，不命名 AF/追焦状态机、不输出补丁地址或刷写建议。

## v0.3.72-r64-record-event-register-anchor — 2026-12-31 第64轮 docs/372–373 同步与 `0x1800278` 记录字段及入队/注册锚点有界静态取证（DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/372_RECORD_EVENT_ANCHOR_2026-12-31.md` 与 `373_ENQUEUE_REGISTER_ANCHOR_2026-12-31.md` 同名不存在后逐字节复制项目版（71 行 / 12,119 B；85 行 / 12,970 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 计数 160→162（实测不含 README `.md` 共 162 份）并新增 372/373 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 372/373 两行（项目 CRLF、仓库 LF，旧行不改）。
- **docs/372（VERIFIED 字节 / INFERENCE / UNTESTED；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：`0x1800278` 记录字段布局 VERIFIED（`x19=&record`，`+0x0` u16、`+0x2` u8、`+0x3` u8、`+0x4` u32 长度/计数、`+0x8` u64 指针；24-bit 组装码 `(u16[0]<<16)|(u8[2]<<8)|u8[3]` INFERENCE；`0x17ee934` 写 `[0x1f830d60]=0x1800278` 与消费侧 `0x17eecf4/0x17eecfc blr x1`）；全镜像 96,360 个 `0x400 B` 窗中事件码 `0x17de`/`0x17e6` 强编码 16 窗 / 21 条、锚点 4 窗 / 4 条，**同窗共现 0**（VERIFIED 有界）；已观测的 2 个直接 `BL` 调用者写入 `+0x0` 为 `0x1348`/`0x0000`；`0x3447280` 是 `0x17de` 发射函数、`0x3448a00` 是含 `0x17e6` 分派函数，与 `0x1800278` 记录布局/`[0x1f830d60]` 回调槽不可证静态关联；可核验格式串/官方符号各 0，AF 归属不可闭合、维持 UNTESTED 与冻结。
- **docs/373（VERIFIED 同窗共现 / INFERENCE / UNTESTED；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：全镜像 96,360 窗向量化预筛 + Capstone 5.0.7 定点复核；唯一窗 `0x3449400..0x3449800`（SHA `1f50966d4dbdef58f575729c56be9e1c8b0ca8d6c0768f02f1e02858005fb0d4`）同时含 `0x93`/`0x94` 类别常量、`bl #0x17ee940` 与 `bl #0x17eecb8`（`0x344958c` 以类别 `0x93/0x94` 入队分发），但注册调用属同窗另一函数（`0x34495f0` 起）的注册/错误路径包装，未证 `0x17ee940` 将 `0x3448a00` 或任何 APP 处理器注册到 `0x93/0x94`；共享有效结构体字段偏移 **0**（表基 `0x2884b60`、索引表 `0x252f1a8`、`0x1f830d60` 槽在 E1/E2 窗 0 命中，静态表全零、`0x1f830d60` 运行期 UNTESTED）；官方符号/可核验格式串 0（81 窗，1 条机器码噪声排除），不可证注册关联，维持 UNTESTED 与冻结。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、真机 NOT TESTED、AF 归属未证与补丁冻结、不命名 AF/追焦状态机、禁止补丁地址与刷写建议；共现不等于关联/注册、有界 0 命中 ≠ 全局不存在；未跑模拟器、未触真机/原件/真实 SD、未生成图片、未提交禁提交文件。
- **唯一下一步**：仅静态、有界地以 `0x3449400` 窗 VERIFIED 的类别常量 `0x93`/`0x94` 与 `bl #0x17ee940`/`bl #0x17eecb8` 共现为锚点，核验类别注册描述符（`x1=sp+0x58`、`[+0]=0x30`、`[+4]=0xb8`）或 `0x17eec54` 清除路径与 `0x3448a00`/`0x3447280` 之间是否存在可核验静态指针/表项/官方符号或格式字符串；若仍 0 命中维持 UNTESTED 与冻结，不命名 AF/追焦状态机、不输出补丁地址或刷写建议。

## v0.3.70-r61-callback-reg-chain — 2026-12-31 第63轮 docs/371 同步与 `0x17ee934` 回调注册链及 `0x3448a00` 注册点有界静态取证（DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/371_CALLBACK_REG_CHAIN_2026-12-31.md` 同名不存在后逐字节复制项目版（62 行 / 8057 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 计数 159→160（实测不含 README `.md` 共 160 份）并新增 371 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 371 一行（项目 CRLF、仓库 LF，旧行不改）。
- **docs/371（VERIFIED 字节 / UNTESTED 运行期；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：全镜像 96,360 个 `0x400 B` 窗、无全局 CFG；`0x17ee934` 4 字节绝对指针 / `adrp`/`adr` 形成均 0 命中，直接 `bl #0x17ee934` 唯一 1 处 `0x1801f28`（窗 SHA `3ad8cc92…b8b79`），`x0=0x1800278`（`0x1801f20 adrp x0,#0x1800000` + `0x1801f24 add x0,x0,#0x278`），**非 `0x3448a00`**；全镜像 `str x [xn,#0xd60]` 唯一 `0x17ee938` ⇒ `[0x1f830d60]=0x1800278` 与消费侧 `0x17eecf4 ldr x1,[x0,#0xd60]` / `0x17eecfc blr x1` 跨 `blr` 槽位级恒等 VERIFIED 闭合（`0x1f830d60` 运行期覆写 UNTESTED）；`0x3448a00` 绝对指针/表项/分支注册命中 0（117 处 `bl #0x17ee940` 调用者窗内 0 处形成该指针或 `0xd60` 写），队列表 `0x2884b60..0x2884b98` 与索引表 `0x252f1a8..0x252f1c8` 静态全零、运行期 UNTESTED；AF 归属与 `0x3447280`↔`0x3448a00` 桥接未闭合，无官方符号/映射或可核验格式字符串，维持 UNTESTED 与冻结，禁命名 AF/追焦状态机、禁补丁地址与刷写建议。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、真机 NOT TESTED、AF 补丁冻结、不命名业务状态机、禁止补丁地址与刷写建议；有界 0 命中 ≠ 全局不存在；未跑模拟器、未触真机/原件/真实 SD、未改校验脚本、未提交禁提交文件。
- **唯一下一步**：仅静态、有界地核验是否存在官方符号/映射或可核验格式字符串，并检查 `0x1800278` 处理记录字段与 `0x3447280`/`0x3448a00` 事件码之间是否存在可核验的静态关联；在 `0x3448a00` 注册点与 AF 归属闭合前维持 UNTESTED 与冻结。
## v0.3.69-r60-event-queue-bridge — 2026-12-31 第62轮 docs/370 同步与 `0x1f830d60` 回调槽写者及事件队列桥接有界取证（DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/370_EVENT_QUEUE_BRIDGE_2026-12-31.md` 同名不存在后逐字节复制项目版（65 行 / 9987 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 计数 158→159（实测不含 README `.md` 共 159 份）并新增 370 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 370 一行（项目 CRLF、仓库 LF，旧行不改）。
- **docs/370（VERIFIED 字节 / UNTESTED 运行期；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：217 个 0x400 B 有界窗、无全局 CFG；`[x0+0xd60]` 精确写者 1 条 `0x17ee934 adrp x1,#0x1f83000` + `0x17ee938 str x0,[x1,#0xd60]`（窗 SHA `0d956591acddb551a77525aab01de28efa337a5992c839634b2cebe33675bc87`），与消费侧 `0x17eecf0/0x17eecf4` 槽位恒等 `0x1f830d60` VERIFIED；`0x1f830d60` 超 98,672,640 B 基线末尾 `0x19a16d60 B`，标静态不可证达/UNTESTED；全局事件队列表注册/清除 `0x17ee940`（表基 `0x2884b60+(category-1)*0x18`、索引表 `0x252f1a8+(category-1)*4`、清除 `0x17eec54 str xzr,[x1,#0x10]`）静态表全零、运行期表项 UNTESTED，`0x17ee934` 调用者 0 命中；`0x3447280` 绝对指针形成 1 处（`0x3447ae4/ae8`，作为 0x17e6 载荷 slot0）、`0x3448a00` 绝对指针/表项/分支 0 命中，注册关系不可证，桥接是否可证：否。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、真机 NOT TESTED、AF 补丁冻结、不命名业务状态机、禁止补丁地址与刷写建议；有界 0 命中 ≠ 全局不存在；未跑模拟器、未触真机/原件/真实 SD、未改校验脚本、未提交禁提交文件。
- **唯一下一步**：仅静态、有界地在保持 ≤`0x400 B` 窗、不建全局 CFG、不命名业务状态机前提下，对 `0x17ee934` 的调用链及其 `x0` 来源、以及 `0x3448a00` 的运行时注册点做进一步有界溯源（含官方符号/映射或可核验格式字符串）；在 `0x1f830d60` 回调身份与 `0x3447280`↔`0x3448a00` 表项关系静态闭合前维持 UNTESTED 与冻结。
## v0.3.68-r59-af-author-writer-closure — 2026-12-31 第61轮 docs/369 同步与 `0x4940588` 作者侧写者及指针参数链闭合取证（DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/369_AF_AUTHOR_WRITER_CLOSURE_2026-12-31.md` 同名不存在后逐字节复制项目版（120 行 / 22,772 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 计数 157→158（实测不含 README `.md` 共 158 份）并新增 369 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 369 一行（项目 CRLF、仓库 LF，旧行不改）。
- **docs/369（VERIFIED 字节 / INFERENCE 跨函数恒等 / UNTESTED；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：目标 `T=P+0x169a0` / `0x4940588` 常量 `2`/`4` 静态作者侧写者 **0 条（VERIFIED 有界）**（`0x344e734..0x344f000` 73 条 store 中以 `x20` 为基址 0 条）；正对照相邻 `Q2` 常量 `2` 写者 2 条（`0x344e9ac mov w0,#2; 0x344e9b0 str w0,[x21]`、`0x344c150 cset w0,ne; 0x344c154 lsl w0,w0,#1; 0x344c158 str w0,[x20]` 值域 `{0,2}`）+ `0x344becc str w21,[x19]` 证检测器有效。VERIFIED 指针链 `0x3447aa8/0x3447aac` 形成 `ctx=0x4b13620`、`0x3447ab0 ldr x0,[x20,#0x3468]`→`0x3447ab4/0x3447ab8 add` `T=P+0x169a0`、`0x3447abc str x0,[sp,#0x58]`（指针 spill 非字段写）、`0x3447ae0 add x1,sp,#0x58`→`0x3447aec bl 0x34498b0`；VERIFIED 4 槽数组 `[回调(0x3447280), T, Q2, Q3]`（`0x34498bc stp x4,x5,[x1]` / `ldp`、`0x34498d8 mov w0,#0x17e6; bl 0x344958c`、`0x34495c4 str x20,[sp,#0x38]`、`0x34495d0 bl 0x17eecb8`）；`0x17eecd8` 查表 `0x252f1a8`（`0x40 B` 全零）、`0x17eecf4 ldr x1,[x0,#0xd60]` 指向 `0x1f830d60`（超出 98,672,640 B 基线文件末尾、运行期填充）、`0x17eecfc blr x1` ⇒ 跨函数指针恒等不可静态证达；`0x17eede8`→`bl 0x17f20c8`（`memcpy`）仅复制指针值入队、不向 `T` 写值（VERIFIED）。消费侧读/写分离：`0x3448ab0 mov w0,#0x17e6`→`0x3448ab4 cmp w2,w0`→`0x3448ac0 bl 0x344e734` VERIFIED，`0x344e760 ldr x20,[x19]`→`0x344e764 ldr w0,[x20]`→`cmp #2/#3/#5/#4` 消费 `[x20]` 在函数内 VERIFIED，但 `x20=T` 跨 `blr` 仅 INFERENCE；数据流未闭合；官方符号 0 / 可核验 `%` 格式字符串 0 / 绑定 `2`/`4` 的命名枚举表 0 ⇒ 业务命名不可闭合，禁命名 AF/追焦状态机。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；AF 补丁冻结、门禁不变（G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、AF 归属未证、`P=P2`=INFERENCE）；禁止输出补丁地址与刷写建议；未跑模拟器、未触真机/原件/真实 SD、未改校验脚本、未提交禁提交文件。
- **唯一下一步**：仅静态、有界地针对 `0x17eecb8` 运行时 `blr` 回调与 `0x3448a00` 处理器之间的静态可核验桥接（事件队列表/回调注册写者，或官方符号/映射、可核验格式字符串）溯源，以判定 `x20=T` 的跨函数恒等与 `2`/`4` 作者侧写者；在此之前保持 UNTESTED 与冻结。

## v0.3.67-r58-af-semantic-anchors — 2026-12-31 第60轮 docs/368 同步与 `0x4940588` 作者侧业务锚点有界取证（DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/368_AF_GATE_SEMANTIC_ANCHORS_2026-12-31.md` 同名不存在后逐字节复制项目版（56 行 / 10,471 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 计数 156→157（实测不含 README `.md` 共 157 份）并新增 368 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 368 一行（项目 CRLF、仓库 LF，旧行不改）。
- **docs/368（VERIFIED / UNTESTED / CONFLICT 0；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：APP 线性扫 `0x2cca000..0x3af2000` 共 14,496 个 `0x400 B` 窗，846 个 ADRP/P_LOAD 种子，每种子前向 `<=0x140 B` 线性常量传播（无 CFG、无跨函数摘要），CONFLICT 0；同一 P 结构（`P∈{0x49297c0,0x4929be8}`）至少 3 个不同 EA 混合宽度读访存 VERIFIED：`0x4940580` u8 读 2 常量集合 `∅`、`0x4940588` u32 读 2 常量集合 `{2,4}`（直接写者 0 命中）、`0x49405b0` u8 读 3 常量集合 `∅`，`0x4940584/0x494058c` 0 命中 UNTESTED ⇒ 多字段混合宽度状态/索引容器 VERIFIED，字段名/枚举业务含义与作者侧写者 UNTESTED（有界 0 命中≠全局不存在）；事件 `0x17e6`/`0x344958c` 下游格式字符串 0、可核验命名枚举/状态名表 0、绑定 `2`/`4` 的业务命名常量 0，仅 2 条非格式化 ASCII 模块标签 `0x3a51ef8 "paf_sub0"`、`0x3a51f08 "paf_sub1"`（错误路径 `0x3449628`/`0x34496ac`，归属 UNTESTED）；链路 `0x3447ab0/ab8/abc`→`0x34498d8 mov w0,#0x17e6; bl 0x344958c`→`0x34495b0/0x34495d0 bl 0x17eecb8`→`0x3448ab0 cmp w2,w0; bl 0x344e734` VERIFIED（业务语义 UNTESTED）。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；不能命名 AF/追焦状态机，作者侧 `2`/`4` 写者仍缺，保持 UNTESTED 与冻结；门禁不变（AF 归属未证、补丁冻结、禁止输出补丁地址与刷写建议、G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、`P=P2`=INFERENCE）；未跑模拟器、未触真机/原件、未改校验脚本、未提交禁提交文件。
- **唯一下一步**：仅静态、有界地沿 `0x3447abc [sp,#0x58]`→`0x34498b0`→`0x344958c`→`0x17eecb8`→`0x3448ab0`/`0x344e734` 做逐窗指针参数与作者侧写者闭合，确认是否存在把 `2`/`4` 写入 `P+0x169a0`（`0x4940588`）的作者侧静态写者；并需官方符号/映射或可核验格式字符串佐证，在此之前保持 UNTESTED 与冻结。

## v0.3.66-r58-af-c7a-index-closure — 2026-12-31 第59轮 docs/367 同步与 `[x20,#0xc7a]` UNRES 索引候选跨窗闭合（DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/367_AF_C7A_INDEX_CLOSURE_2026-12-31.md` 同名不存在后逐字节复制项目版（60 行 / 7,914 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 计数 155→156（实测不含 README `.md` 共 156 份）并新增 367 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 367 一行（项目 CRLF、仓库 LF，旧行不改）。
- **docs/367（VERIFIED / UNTESTED / CONFLICT 0；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：4 区 61,318 窗 / 12,371,182 指令跨窗寄存器+栈值流扫描（≤`0x400 B` 窗、无全局 CFG），3 条 UNRES 索引候选全部 VERIFIED 排除（`0x33742d0` EA∈[0x4a5b520,0x4a5b720) 最小高于目标 `0x4a5b43a` `0xe6`；`0x347ae2c`/`0x347aee4` 基 `0x4a5cf40` EA∈[0x4a5cf40,0x4a6cf3e) 高于目标 `0x1b906`）；`0x4a5b43a` 读取 0、`strb wzr`/写 0 清除 0、基于该字节条件判定 0、CONFLICT 0，已知写者 2（docs/366），有界 0 命中≠全局不存在；`#0xc76/#0xc77/#0xc78` 清零 EA `0x4a5b436/437/438` 与 `#0xc7a` 同属连续字节数组 `0x4a5b428..0x4a5b50f`，`#0xc7a` 无 `wzr` 清零，数组/格位业务语义 UNTESTED；业务命名不可闭合（UNTESTED），禁命名 AF/追焦状态机。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；AF 补丁冻结、门禁不变（G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、AF 归属未证与补丁冻结、`P=P2`=INFERENCE）；未跑模拟器、未触真机/原件、未改校验脚本、不输出补丁地址或刷写建议、未提交禁提交文件。
- **唯一下一步**：仅静态、有界地追查 `0x4940588` 作者侧业务锚点；在此之前保持 AF 命名与补丁冻结，不宣称业务归属、不输出补丁地址或刷写建议、不触真机或原件。

## v0.3.65-r57-af-c7a-readers — 2026-12-31 第58轮 docs/366 同步与 `[x20,#0xc7a]` 读取者/清除者有界静态追查（DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/366_AF_C7A_FLAG_READERS_2026-12-31.md` 同名不存在后逐字节复制项目版（75 行 / 9,718 B，UTF-8 无 BOM / LF，SHA256 `0f51ebb3…4625`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 计数 154→155（实测不含 README `.md` 共 155 份）并新增 366 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 366 一行（项目 CRLF、仓库 LF，旧行不改）。
- **docs/366（VERIFIED / CONFLICT 关键勘误 / UNTESTED；STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）**：`0x332775c add x20,x19,#0x131,lsl #12` ⇒ `x20=0x4a5a7c0`，`[x20,#0xc7a]` 绝对字节 `0x4a5b43a`（非 `0x49297c0` 直接派生），控制组 `0x492a43a` 全镜像 0 命中；写者 2（`0x33277a8` w0 来自 `bl 0x345dddc`，`0x3327838` w1=1 即 docs/257 消费者）；读取者 0、清除者 0、基于该字节 tbz/tbnz/cmp/tst 0、等价 add 解析 0（61,318 窗 / 12,371,182 指令、4 区线性有界传播，无全局 CFG；有界 0 命中≠不存在）；3 条 UNRES 索引候选 `0x33742d0`/`0x347ae2c`/`0x347aee4`；邻域 `#0xc76/#0xc77/#0xc78` 有 `strb wzr` 清零而 `#0xc7a` 无；业务命名不可闭合（UNTESTED），`0x4940588` 归属未证，禁命名 AF/追焦状态机。
- **门禁与边界**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；AF 补丁冻结、门禁不变（G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、AF 归属未证与补丁冻结、`P=P2`=INFERENCE）；未跑模拟器、未触真机/原件、未改校验脚本、不输出补丁地址或刷写建议、未提交禁提交文件。
- **唯一下一步**：对 3 条 UNRES 索引候选 `0x33742d0`/`0x347ae2c`/`0x347aee4` 与 `0xc68..0xd4f` 邻域做 ≤`0x400 B` 跨窗寄存器/栈值流补证，闭合 `0x4a5b43a` 是否存在读取者或 `wzr` 清除者（docs/367 在产）；在 `0x4940588` 作者侧业务锚点与读取侧闭合前继续冻结 AF 命名与补丁。

## v0.3.64-r57-gate-decision-matrix — 2026-12-31 第57轮 docs/365 同步与 G3 字面门禁现状及可选下一步决策清单（DOC SYNC ONLY / READ-ONLY / EMULATOR ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/365_G3_GATE_DECISION_MATRIX_2026-12-31.md` 同名不存在后逐字节复制项目版（123 行 / 22,924 B，UTF-8 无 BOM / LF，SHA256 `7bf1be63…ed4fab4`，`cmp` 通过）至 `docs/internal/`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 365 一行（项目 CRLF、仓库 LF，仅追加不改旧行，691→692）；`docs/internal/README.md` 实测不含 README 计数 153→154 并补 365 索引行与最新批次说明；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.64-r57-gate-decision-matrix`）、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」。
- **docs/365（G3 字面门禁现状与可选下一步决策清单，VERIFIED-RUN / VERIFIED 静态字节 / INFERENCE / UNTESTED；EMULATOR ONLY / v7.30 / 真机 NOT TESTED）**：只读复跑 `check_g3_pass.py` 20 项逐项分级（15 PASS / 4 FAIL / 1 NOT_FOUND，均 VERIFIED-RUN / VERIFIED 静态字节）、`analyze_v5_g3.py` 9 PASS / 1 FAIL；可解释字面差异 F1 `stop_reason=wall-clock-limit`（内部 600 s 先触发以完成 `post_mortem`、guest 7.800028205 s）、F2/F3 计数型 `dump-1b000240.bin` 27→105（仅偏移 0/4 两词、105 == 105 次 combo 桥调用，105 是否预期 UNTESTED）、N1 `RESULT.md` 缺失（产物口径，非功能缺口）；真缺口 F4 `SCRATCH_FULL_SHA=fa112332…cda4ea`（docs/362 410 文件基线 0 命中、docs/364 历史全量口径 UNTESTED）、105 次预期、轻负载 8.0 s、真实内存峰值、`0x1803ba0` 运行期 x0 均未证；列明 8 类不应擅改字面量；方案 A（提供确证 716,708 B 全量基线/原始生成命令后只读定案，5–15 min）、B（轻负载 guest ≥8.0 s 受控观测，20–30 min）、C（保持字面 FAIL 与 G4 BLOCKED、继续静态有界回溯，10–20 min/轮），推荐 A 前置未满足时维持 C 零动态静态冻结、不启动 B。
- **门禁与边界**：DOC SYNC ONLY / READ-ONLY / EMULATOR ONLY / X-H2S v7.30 / 真机 NOT TESTED；门禁全不变（G3 字面门禁 FAIL 15 PASS/4 FAIL/1 NOT_FOUND、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、AF 归属未证与补丁冻结、`P=P2`=INFERENCE、真机 NOT TESTED）；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未改校验脚本/期望值/旧文档、未提交禁提交文件。
- **唯一下一步**：由总控提供/核验确证 716,708 B 全量基线文件或生成 `fa112332…` 的原始命令文本（方案 A 前置）以只读定案 F4；在此之前维持 C 零动态静态冻结，不改校验脚本/期望值、不进 G4、不写真机可用/可刷建议、不触真机或原件。

## v0.3.63-r56-scratch-sha-provenance — 2026-12-31 第56轮 docs/364 同步与 docs/362 补充限定（DOC SYNC ONLY / READ-ONLY TEXT PROVENANCE / EMULATOR ONLY / X-H2S v7.30 / 真机 NOT TESTED）
- 核对仓库 `docs/internal/364_SCRATCH_SHA_PROVENANCE_2026-12-31.md` 同名不存在后逐字节复制项目版（50 行 / 6,373 B，UTF-8 无 BOM / LF，`cmp` 通过）；项目版 `362_SCRATCH_BYTE_DIFF_2026-12-31.md` 已由 43 行 / 6,548 B 更正为 46 行 / 7,084 B（第 24 行 §2 尾追加「【2026-12-31 13:02 由 docs/364 补充限定】」句、第 26 行新增指向 docs/364 的引用，原句未删、§1/§3 未改），覆盖更新仓库 `docs/internal/362_SCRATCH_BYTE_DIFF_2026-12-31.md` 并 `cmp` 核验；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 364 一行（项目 CRLF、仓库 LF，690→691），`docs/internal/README.md` 实测不含 README 计数 152→153 并补 364 索引行。
- **docs/364（`SCRATCH_FULL_SHA` 字面量溯源与生成口径核对，UNTESTED/基线未确证）**：`VERIFIED（文本证据）` 显示 `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea` 首次本地文本出现为 `E:/AIWorkspace/cache/tmp/wave_core_v5/run_g3_v5core_c/RESULT.md:32`（2026-12-29 17:28:14，明记 `dump-6300000.bin, 716708 B` 与 `full scratch SHA256 782e9184… (prediction fa112332…)`），后续 `run_g3_v5core_d/RESULT.md:32-33,46`、`docs/256:57`（git `57ba8a9`）、`docs/258:53`、`docs/268:144`、`docs/304:42`、`check_g3_pass.py:34` 全为「716,708 B 全量 scratch / HOST 全网格预测」；v4/combo 文本 0 命中、v5 5 命中，无一关联 238,592 B 或 hist-only；docs/362 §2 的 hist `[0,238592)` SHA 精确相等是 2026-12-31 `VERIFIED（静态字节/SHA）` 静态等价发现，不能反推历史生成口径，确证的 716,708 B 全量基线文件与生成命令仍 UNTESTED/基线未确证，不得臆造。
- **门禁与边界**：DOC SYNC ONLY / READ-ONLY / EMULATOR ONLY / X-H2S v7.30 / 真机 NOT TESTED；门禁不变（G3 字面门禁 FAIL 15 PASS/4 FAIL/1 NOT_FOUND、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0`、AF 归属未证与补丁冻结）；未改 `check_g3_pass.py` 期望值/校验脚本、未跑模拟器、未触真机/原件、未提交禁提交文件。
- **唯一下一步**：由总控决定是否提供/核验确证的 716,708 B 全量基线文件或生成 `fa112332…` 的原始命令文本以定案字面量生成口径；在此之前不改校验脚本/期望值、不进 G4、不写真机可用/可刷建议、不触真机或原件。

## v0.3.62-r55-scratch-diff-and-watch — 2026-12-31 第55轮 docs/361 更正与 docs/362–363 同步及 PR #1961/7.31 SD 启动限制更正（DOC SYNC ONLY / TRACKING ONLY / DOC ONLY / EMULATOR ONLY）
- 覆盖更新仓库 `docs/internal/361_G3_LITERAL_GATE_DIFF_2026-12-31.md`（项目版 32 行 / 6,525 B，UTF-8 无 BOM / LF，`cmp` 通过；§1 第 13 行尾标作废「真实字节差异/未解释」归类、新增 §2b 更正记录）；核对同名不存在后逐字节复制项目版 `362_SCRATCH_BYTE_DIFF_2026-12-31.md`（43 行 / 6,548 B）与 `363_FUJIFILM_TRACKING_2026-12-31_R55.md`（66 行 / 14,446 B）至 `docs/internal/`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 362/363 两行（项目 CRLF、仓库 LF，688→690），361 行尾补注「12:57 由 docs/362 标作废 scratch 归类」；`docs/internal/README.md` 实测 150→152 并补 362/363 索引行。
- **docs/362（scratch 全量 SHA 差异只读定位与计数型判据口径，VERIFIED 静态字节/SHA + STATIC INFERENCE / EMULATOR ONLY / v7.30 / 真机 NOT TESTED）**：限 410 文件只读检索未找到 716,708 B 期望基线（`SCRATCH_FULL_SHA=fa112332…cda4ea`）；r54 产物 `dump-6300000.bin` hist `[0,238592)` SHA256 精确等于期望 `fa112332…cda4ea`、间隙 `[238592,715776)` 与尾区 `[716242,716708)` 全零、edges `[715776,716242)` 466 B SHA `a89eeceb…bfc` PASS ⇒ 差异属哈希覆盖长度/口径不一致（STATIC INFERENCE；差异区含 466 B 功能 edges、非纯非功能尾区），非真实未解释字节差异，终验 UNTESTED；`dump-1b000240` 仅前 2 词 27→105，计数型判据与 v4 不等价，105 是否预期 UNTESTED；不改校验脚本/门禁阈值/期望 SHA。
- **docs/363（Fujifilm / X-H2S 跟踪 R55，窗口 02:55Z→04:55Z，TRACKING ONLY / DOC ONLY）**：实质新增 4 条（N1 PR #1961 commit `e06ecc75` 的 `plan()` 拒绝回归与文档、N2 评论 `8242590901` 11:06 +08:00、N3 作者回复评论 `8242978213` 11:26 +08:00、N4 PR #1963 commit `969a229c` Dynarmic 写监视不退化逐指令）；公开 CLI `plan()` 将 `xh2s-730/731` 的 `sd-card-start` 钉为 `Stage::BootRom` 拒绝，7.31 SD 卡启动模拟结果系绕过 `plan()` 的 Python API `Board.from_inputs` 且因无 X-H2S boot ROM 使用 X100VI boot ROM，仅说明 loader 与 7.31 更新在模拟器中协同、不说明 X-H2S 自身 boot ROM、未上机；官方仍 Ver.7.31 / `FWUP0027.DAT`，不可平移地址/补丁/DAT。
- **双版 docs/350/360 标作废/限制更正**：按 AGENTS.md「新证据推翻旧结论时在原文档标作废」，在项目版与仓库版 `350_FUJIFILM_TRACKING_2026-12-31_R50.md` 第 18 行「自述…使用 X100VI boot ROM」句尾追加最小精准标作废备注（不删原句、不改其它行），在双版 `360_FUJIFILM_TRACKING_2026-12-31_R53.md` 文末追加「docs/363 N1–N3 补充限制」一行。
- **门禁与边界**：DOC SYNC ONLY / TRACKING ONLY / DOC ONLY / EMULATOR ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 字面门禁仍 FAIL（15 PASS/4 FAIL/1 NOT_FOUND）、G4 BLOCKED、222 排他 / 1 有界未证达 `0x1803ba0` 不变；未跑模拟器、未触真机/原件、未改校验脚本、未提交禁提交文件。
- **唯一下一步**：以 docs/362 的口径更正结论与 docs/363 N1–N3 的 CLI 拒绝/X100VI boot ROM 限制交总控决定是否启动只读口径修订与证据总表更新；在此之前不改校验脚本/门禁阈值、不写真机可用/可刷建议、不平移外部地址/补丁/DAT。

## v0.3.61-r54-g3-literal-gate-diff — 2026-12-31（第54轮：docs/361 同步，DOC SYNC ONLY / EMULATOR ONLY / READ-ONLY AUDIT ONLY）
- 核对仓库 `docs/internal/361_G3_LITERAL_GATE_DIFF_2026-12-31.md` 同名不存在后，逐字节复制项目版（26 行 / 5,217 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md`各追加 361 一行摘要（项目 CRLF、仓库 LF，仅追加不改旧行，687→688）；`docs/internal/README.md` 实测不含 README 计数149→150 并加 361 索引行与最新批次说明；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.61-r54-g3-literal-gate-diff`）、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」；`git diff --check` 后单批提交并推送。
- **docs/361（G3 字面门禁只读逐项对照，EMULATOR ONLY / v7.30 / 真机 NOT TESTED）**：只读对照既有 r54 产物与只读校验脚本，未改校验脚本/门禁阈值、未重跑模拟器、未生成补丁/图片/打包；实测复跑 `check_g3_pass.py` 得 `PASS=15 FAIL=4 NOT_FOUND=1 OVERALL=FAIL`（exit 1），`analyze_v5_g3.py` 10 项中 9 PASS / 1 FAIL（等同第 2 项）。四项 FAIL：①`stop_reason=wall-clock-limit` vs `guest-time-limit`——内部 `--wall-seconds 720→600` 先触发以完成 `post_mortem` 落盘，guest 7.800028205 s 距 8 s 差 0.199972 s，但 `scratch hist_sum=16711632`（100% 全网格）与 `G3.1 canvas=1758d7ab…dc694` 均 PASS，属宿主高负载扰动下墙钟预算差异而非 Pass 写回缺失；②`dump-1b000240.bin=322adc488b5e16c6b1fe20309c19a8c8e3a4bbefab665d706289247545fdbe59` vs v4 combo 基线 `731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904`（48 B），首 8 B `69000000 69000000`=105/105 与 docs/359 §4 的 105 次 combo 桥调用一致，按 docs/305 §1.2 / docs/312 该字段为调用计数而非初值异常，v4 B 基线对应 27 次，故计数型 SHA 与 v4 27 次不等价、连带 `G3.5 合计` 与 `analyze_v5_g3.py` 唯一 FAIL，但「105 次是否属预期、是否影响 G3 功能」UNTESTED，不得自行改写期望值；③`scratch 全量 SHA=f3df843adef8fd5fd6c7b4cdac0a57f45a0af8bd058781ca49f00c6fd982b1e6` vs `fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea`（`dump-6300000.bin` 716,708 B），同一 dump 的 `hist_sum=16711632` 与 `edges SHA=a89eeceb…bfc` 均 PASS，差异位于其余字节（尾区/状态区/填充），属未解释真实字节差异、原因 UNTESTED，不能仅归因于字面口径过时；④NOT_FOUND `RESULT.md`（r54 独立产物仅含 `stdout.log`/`precondition.txt`/`dump-*.bin`，属产物缺失的信息性一致性检查，非功能缺口）。
- **门禁与边界**：G3 字面门禁仍 **FAIL**、G4 **BLOCKED**、222 排他 / 1 有界未证达（`0x1803ba0` 运行期 x0 UNTESTED）不变；docs/359 §4 的 `VERIFIED-RUN` 结论（105 次调用、唯一完整 Pass 在第 0 次 0.035622083 guest s / 35,466,221 指令、`dump-6100000.bin=1758d7ab…dc694`）保持；H1「从未完成 Pass」CONFLICT、H2 本轮终态未复现；AF 归属未证与补丁冻结、真机 **NOT TESTED** 不变，不写真机可用/可刷建议、不输出补丁地址；未重跑模拟器、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径、未改校验脚本、未提交禁提交文件。
- **唯一下一步**：对 `dump-6300000.bin` 与 `fa112332…cda4ea` 对应基线做只读逐字节 diff 定位首个差异偏移并判定是否仅属非功能尾区；同时按 docs/305 §1.2 / docs/312 明确 `dump-1b000240` 计数型判据的适用口径。在此之前不修改 `check_g3_pass.py` 与 `analyze_v5_g3.py` 期望值、不进入 G4、不写真机可用/可刷建议、不触真机或原件。

## v0.3.60-r53-six-witness-r54 — 2026-12-31（第53轮：docs/359 同步，DOC SYNC ONLY / EMULATOR ONLY / VERIFIED-RUN）
- 核对仓库 `docs/internal/` 359/360 同名不存在后逐字节复制项目版（52/52 行，12,955/10,537 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 359/360 两行摘要（项目 CRLF、仓库 LF，仅追加不改旧行，685→687）；`docs/internal/README.md` 实测不含 README 计数 147→149 并加 2 条索引行与最新批次说明；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.60-r53-six-witness-r54` / `v0.3.60b-r53-fujifilm-watch`）、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」；`git diff --check` 后单批提交并推送。
- **docs/359（G3 六见证 PC 受控动态观测，VERIFIED-RUN / 模拟器）**：首跑 10:53:46–11:06:49 `EXIT=124`（guest 7.262 s、dumps=0），按 `m07836` 唯一 1 次有界补跑 11:07:17–11:18:08 `EXIT=0`（guest 7.800028205 s、74.89 host s/guest s，`--wall-seconds 600` 先触发落盘、`stop_reason=wall-clock-limit`）；六见证 PC 526 条（`0x9000164`=105、`0x60017a8`=105、`0x60009a4`=105、`0x6000334`=105、`0x6001a08`=1、`0x9000178`=105），严格顺序 105 次调用、唯一完整 Pass 在第 0 次（Δguest=0.035622083 s、ΔCPU0_instr=35,466,221），105 次 `0x9000178` x0 全为 0，`count(0x1b000240=105)==count(0x60017a8)`；`dump-6100000.bin`=`1758d7ab…dc694`（G3.1 由 FAIL 转 PASS、hist_sum=16711632）；但 `stop_reason=wall-clock-limit`、G3.5 `dump-1b000240` 字面 SHA `322adc48…fdbe59`、scratch 全量 SHA 仍 FAIL（`check_g3_pass.py`: 15 PASS/4 FAIL/1 NOT_FOUND；`analyze_v5_g3.py`: 9/10 PASS），**G3 FAIL、G4 BLOCKED、222 排他 / 1 有界未证达（`0x1803ba0` 运行期 x0 UNTESTED 未闭合）、门禁未放宽**；H1「从未完成一次 Pass」CONFLICT、H2 覆盖机制在本轮终态未复现；不写真机可用/可刷建议与补丁地址。
- **门禁与边界**：DOC SYNC ONLY / EMULATOR ONLY / TRACKING ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL / G4 BLOCKED、`P=P2`=INFERENCE、AF 命名与补丁冻结不变；物理峰值 NOT TESTED 与 CPU 高负载扰动下的时序降级保留；未跑本任务模拟器/重负载扫描、未触真机/真实 SD/固件 DAT 原件/刷写路径、未改校验脚本、未生成图片、未提交禁提交文件。
- **唯一下一步**：将 docs/359 §4–§5 的 VERIFIED-RUN 新证据交总控，由总控决定是否另行安排只读口径修订与证据总表更新；docs/360 仅以只读元数据跟踪 PR #1961/#1952/#1679 与官方固件页；在此之前不进入 G4、不写真机可用/可刷建议或补丁地址。

## v0.3.60b-r53-fujifilm-watch — 2026-12-31（第53轮：docs/360 同步，DOC SYNC ONLY / TRACKING ONLY / DOC ONLY）
- **docs/360（Fujifilm / X-H2S 外部跟踪，TRACKING ONLY / DOC ONLY）**：窗口 10:01→10:55（`02:01Z→02:55Z`）实质新增 2 条——PR #1961 新提交 `6cd6f5ae6110`（X-H2S 7.31 恢复配方补 `stock_selector`，Emulator only、未上机）、PR #1958 评审评论 `8241984956`（X-M5 共享 SdHost 条件性测试缺口，Source review only）；官方仍 Ver.7.31 / `FWUP0027.DAT`，main HEAD 仍 `03bfc0a517f3`，0 新提交/发布；OpenGateXT5 与 justjake/fujimod 的 Core API 403 限流按基线不变；不可平移地址/补丁/DAT。
- **门禁与边界**：DOC SYNC ONLY / EMULATOR ONLY / TRACKING ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL / G4 BLOCKED、`P=P2`=INFERENCE、AF 命名与补丁冻结不变；物理峰值 NOT TESTED 与 CPU 高负载扰动下的时序降级保留；未跑本任务模拟器/重负载扫描、未触真机/真实 SD/固件 DAT 原件/刷写路径、未改校验脚本、未生成图片、未提交禁提交文件。
- **唯一下一步**：将 docs/359 §4–§5 的 VERIFIED-RUN 新证据交总控，由总控决定是否另行安排只读口径修订与证据总表更新；docs/360 仅以只读元数据跟踪 PR #1961/#1952/#1679 与官方固件页；在此之前不进入 G4、不写真机可用/可刷建议或补丁地址。

## v0.3.59-r52-memory-gate-a1-cpu-block — 2026-12-31（第52轮：docs/357–358 同步，DOC SYNC ONLY / GATE MEASUREMENT ONLY / EMULATOR ONLY / 未启动模拟器）
- 核对仓库 `docs/internal/` 357/358 同名不存在后逐字节复制项目版（51/66 行，6331/7295 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 357/358 两行摘要（项目 CRLF、仓库 LF，仅追加不改旧行，683→685）；`docs/internal/README.md` 实测不含 README 计数 145→147 并加 2 条索引行与最新批次说明；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.59-r52-memory-gate-a1-cpu-block`）、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」；`git diff --check` 后单批提交并推送。
- **核心口径（B）**：**docs/357（A1 口径澄清）**：按用户 m07728「我显示授权，但内存没办法，看看还有别的解决思路吗」+ m07743「好，完成后授权你继续推进就行」逐字溯源确认显式授权；`docs/323:25`「空闲物理内存 ≥10 GiB」因可见物理总量 7.85 GiB 结构性 FAIL（历史记录保留、不改写），`CONTINUOUS_TASKS.md:567,579` / `PROJECT_STATE.md:484,500` 为「空闲提交 ≥10 GiB」；模拟器 CLI 无降 RAM 开关（docs/356）；采用 A1「空闲提交 ≥10 GiB」判读本轮六见证跑，**物理总量 7.85 GiB 下真实运行峰值 NOT TESTED 的残余风险如实注明，绝不写成「放宽原门槛」或「真机可用/可刷」**；CPU 连续 3 次 ≤40%、进程 0、显式授权三项原门禁全部保留。 **docs/358（门禁实测与未启动）**：授权 PASS；模拟器进程 0（18/18 采样 PASS）；空闲提交 10.824–12.438 GiB PASS（A1 口径；可用物理仅 1.178–2.330 GiB，物理口径 `docs/323:25` 仍结构性 FAIL）；**CPU 连续 3 次 ≤40% FAIL**（10:33:59–10:41:27 共 18 次采样 43–100%，最小 43%，0 次 ≤40%，8 分钟窗口耗尽）；因此**未启动模拟器**，独立新目录不存在，unknwon 1–4 / 六见证 PC 命中 / `0x1803ba0` 运行期 x0 全部 UNTESTED，G3 仍 FAIL、G4 仍 BLOCKED、222 排他 / 1 有界未证达不变；输入 SHA 已核验（exe `6ef3c189…`、patch `69052f04…`、core `31b3ea56…`/`1681869f…`、bridge `f0dcd7fe…`）；唯一下一步待 `CPU 连续 3 次 ≤40% ∧ 进程 0 ∧ 空闲提交 ≥10 GiB` 同时满足且授权仍有效时单次执行（独立新目录 + `timeout 720`）。
- **门禁与边界**：DOC SYNC ONLY / GATE MEASUREMENT ONLY / EMULATOR ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL / G4 BLOCKED、`P=P2`=INFERENCE、AF 命名与补丁冻结、CONFLICT 0 均不变；物理 7.85 GiB 下真实运行峰值 NOT TESTED、不得宣称放宽门槛或真机可用/可刷；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。
## v0.3.58-r51-static-closure-and-memory-options — 2026-12-31（第51轮：docs/354–356 同步，DOC SYNC ONLY / STATIC/READ-ONLY AUDIT ONLY / UNTESTED）
- **文档同步（A）**：核对仓库 `docs/internal/` 354/355/356 同名不存在后逐字节复制项目版（109/45/88 行，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 354/355/356 三行摘要（项目 CRLF、仓库 LF，仅追加不改旧行，680→683）；`docs/internal/README.md` 实测不含 README 计数 142→145 并加 3 条索引行与最新批次说明；同步 `STATUS.md`、`CHANGELOG.md`（`v0.3.58-r51-static-closure-and-memory-options`）、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」；`git diff --check` 后单批提交并推送。
- **核心结论（B）**：docs/354：`0x1803ba0` 的 `x0` 为入口 `{u32 base,u32 count,u8 *src}` 指针；APP 仅 2 处 BL（`0x2d56c30` 排他 `0x1fdd3/4`、`0x2f24d18` 实参 `x0=sp+0x30` 来自运行期 `[0x29e3584/8]`）；222 排他 / 1 有界未证达不变，已可收口为「UNTESTED 有界未闭合」，需运行期证据。docs/355：Fix1 `0x344835c cmp w1,#2` 与 `0x3327828 ldr w0,[x0,#0x2dc8]; cmp w0,#4` 两消费者在 ≤2 级/≤`0x400 B` 内均为通用事件分发下游 arm，未找到可 VERIFIED 区分 2/4 业务场景的入口事件码；AF 归属 UNTESTED，不命名、不补丁。docs/356：门槛口径存在实质歧义——`docs/323:25`「空闲内存≥10 GiB」（物理总量 7.85 GiB 结构性 FAIL）vs `CONTINUOUS_TASKS.md:567,579` / `PROJECT_STATE.md:484,500`「空闲提交≥10 GiB」（10:29 采样可用提交 12.285 GiB 达标但 CPU 88% 未过）；行号勘误 `docs/352:56` 与任务书 560/572、478/494 → 实为 567/579、484/500；模拟器 CLI 无降 RAM 开关（VERIFIED，B 不可行）；三路径 A1/A2/A3 待拍板；本批同步只记录方案，不代表门槛已改判或动态跑已启动。
- **门禁与边界（C）**：DOC SYNC ONLY / STATIC/READ-ONLY AUDIT ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL（G3.1、G3.5 dump-1b000240 FAIL，其余 8 PASS）/ G4 BLOCKED、`P=P2`=INFERENCE、AF 命名与补丁冻结、CONFLICT 0；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。 三路径 A1/A2/A3 待拍板，本批同步只记录方案，不代表门槛已改判或动态跑已启动。
## v0.3.57-r50-upstream-watch-gate-preadudit — 2026-12-31（第50轮：docs/350–353 同步与双版 116 六行标作废，DOC SYNC ONLY / STATIC / TRACKING / 精准作废）
- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制 350–353（53/56/74/94 行，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；按 docs/352 §2 在双版 `116` `:439/:467/:604` 共 6 行就地追加精准作废标注（不删原行、不改写其余内容），并更正 `docs/312:82` 行号笔误 `:440/:468/:605`→`:439/:467/:604`；双版 `116` 追加 350–353 四行摘要（676→680）；`docs/internal/README.md` 不含 README 计数 138→142并加 4 条索引行与最新批次说明；`git diff --check` 通过后单批一次提交并推送至 origin/main，远端 `ls-remote origin refs/heads/main` 核实同哈希。
- **核心结论（B）**：docs/350 上游只读跟踪 PR #1961/#1962：地址/补丁/哈希/卡文件不可平移，不写入 DAT。 docs/351 `0x33f4c80 bl 0x17edb98` 注册参数组有界读取，`0x33f4b8c` 后续用途 UNTESTED；`[0x28710c00]` 写者 {0,1}、无写 2 精确写者，不可 VERIFIED 为状态枚举。 docs/352 G3 门禁与六见证 PC 只读前置核对：资产/脚本语法/既有 dump SHA READY，10 GiB 结构性不可能，六见证跑待显式授权；据 docs/312:6,79-82 与 docs/305 §1.2 标作废旧「初值/≠ v4 期望」解读（combo 桥调用计数 B/C/D/E=27/53/20/109）。 docs/353 多主线功能本地可复核锚点清单：反挤压按 docs/309 已终止，222 排他 / 1 有界未证达 `0x1803ba0`，CONFLICT 0，业务命名 INFERENCE。
- **门禁与边界（C）**：DOC SYNC ONLY / STATIC / TRACKING ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、G3 FAIL（G3.1、G3.5 dump-1b000240 FAIL，其余 8 PASS） / G4 BLOCKED、`P=P2`=INFERENCE、AF 命名与补丁冻结、CONFLICT 0；反挤压按 docs/309 已终止；宿主 10 GiB 物理门槛结构性不可能，不放宽、不启动模拟器；六见证跑待显式授权；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。 唯一下一步：只读跟踪上游 PR #1961/#1962 与官方页，并按 docs/353 §5 执行精确锚点只读复核；六见证跑与任何动态/真机动作均须显式授权。
## v0.3.56-r49-p3-entry-anchors — 2026-12-31（第49轮：docs/349 同步，DOC SYNC ONLY / STATIC ONLY / VERIFIED 有界负结果 / UNTESTED）
- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 349（77 行 / 13125 B，UTF-8 无 BOM / LF，`cmp` 通过，SHA256 `2f83a83cb7b6f23f11e37e80fbed6d7ff1ead272c2d420791163c5fbff0a0be3`）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 计数 137→138 并加一行索引；双版 `116` 各追加 349 一行（项目 CRLF、仓库 LF 675→676，只追加不改旧行）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」。
- **核心结论（B）**：`0x33f4b74` 入口锚点有界负结果（15 个字面量全在 `0x3a22b20` code 表；唯一 `ADRP #0x33f4000` 形成 `0x33f4b8c` 非 `0x33f4b74`，经 `0x33f4c74 str [sp,#0x48]` 与 `s2calcc\0` 等由 `0x33f4c80 bl 0x17edb98` 注册）；`0x4c90d08` 写 1/0 上层封装唯一 `0x33f4cc8`/`0x33f4cdc`，2 级调用 `0x32c4588 bl 0x33f4cc0`（前置门 `cmp w0,#2` 即 `[0x28710c00]==2`）与 `0x32c42ec bl 0x33f4cd4`（无局部门）；`0x4a5cce8` 425 条 ADRP 窗精确写者 0（静态值 0，运行期 UNTESTED）；222/1、G4 BLOCKED、`P=P2` INFERENCE、AF 命名冻结、真机 NOT TESTED 均不变，CONFLICT 0；三项在 ≤`0x400 B` / ≤2 级口径已可收口静态扩展，不再扩大新地址族。
- **门禁与边界（C）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达 `0x1803ba0`、CONFLICT 0、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2`=INFERENCE；有界 0 命中 ≠ 运行期不存在，运行期 UNTESTED；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。
## v0.3.55-r48-p3-code-upstream — 2026-12-31（第48轮：docs/348 同步，DOC SYNC ONLY / STATIC ONLY / VERIFIED 有界 / UNTESTED）
- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 348（79 行 / 11898 B，UTF-8 无 BOM / LF，`cmp` 通过，SHA256 `563703ffc490cfc9cd0c5c9ca09bc84362fe86efa0013885b64c909bab1766a6`）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 136→137 并加一行索引；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 348 一行摘要（项目 CRLF、仓库 LF 674→675，只追加不改旧行）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」。
- **核心结论（B）**：`0x4a5cce8` 精确静态写者 0（VERIFIED 有界，静态值 0），唯一写者 `0x33f6f30 str w2,[x3,#4]` 写 `0x4a5ccec`；`0x3adaf00` 索引由 `[0x4c90d08]` 提供且合法 `w1∈{0,1}`、`w1=2` 写者 0（有界），`0x3adaf00/08/10/18 = 0/0x3a22b20/0x3a22cb8/0x19`。
- **新证与闭合链（C）**：`0x3a22b20` 为 15 条 16 B `(code,ptr)` 目录表，含 `0xf8`@`0x3a22b40`、`0x99`@`0x3a22b50`，ptr 全 `0x33f4b74`；静态闭合链 `0x3adaf08`→`0x3a22b20` code→`0x33f4e14`→thunk `0x33f4b74`→`0x33f6f1c`→`0x33f6f44 bl 0x33f4e14`(`x0=0x3adaf10,w1=0,w2=code`)→P3 `0x3a22cb8`→`blr 0x33f62a4`/`0x33f6970`；`0x33f4f0c mov w0,#0x99` 属独立事件链。
- **门禁与边界（D）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT 0、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2`=INFERENCE；运行期 `w1`/`code`/`blr` 目标与有界 0 命中≠运行期不存在均 UNTESTED；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。
## v0.3.54-r47-p3-parent-table — 2026-12-31（第47轮：docs/347 同步，DOC SYNC ONLY / STATIC ONLY / VERIFIED 有界负结果 / UNTESTED）
- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 347（54 行 / 9825 B，UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 135→136 并加一行索引；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 347 一行摘要（项目 CRLF、仓库 LF 673→674，只追加不改旧行）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」。
- **核心结论（B）**：P3 `0x3a22cb8..0x3a22d80` 13 条 16 B `(u32 code,u64 ptr)`，唯一表基字面量 `0x3adaf10`（窗 SHA `1687436b047b9ddb07fe2c00fe9a7da43d258660809397c2490d12dd5b23d039`）；合法索引 = `0x33f4e14` code 键线性扫描（`0x33f4e18 ldr x0,[x0,w1,uxtw #3]`、`cmp w5,#0x170`、`0x33f4e60 blr x4`），`code=0xf8`→`idx1`→`0x33f62a4`、`code=0x99`→`idx2`→`0x33f6970`，非 x25/x23；`docs/346` §6 近邻基址索引不成立（VERIFIED 有界负结果）。
- **x24 状态表写者（C）**：`0x3786e50`(id `0x1b`) 含 `16/20/26`、`0x3784598`(id `0x20`) 含 `17/21` 静态合法值；38 窗可达 `str*` 精确写者 0 命中（UNTESTED，有界 0≠运行期不存在），`w19/w26/w27` 序列与 `0x4b19068+2*id` 耦合均 UNTESTED。
- **门禁与边界（D）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT 仅更正旧结论未新增排他项、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2`=INFERENCE；唯一下一步反查 `0x4a5cce8` 与 `0x3adaf10`/`0x3adaf00` 索引 `w1` 上游来源及 `code=0xf8/0x99` 调用链；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。
## v0.3.53-r46-callback-parent-closure — 2026-12-31（第46轮：docs/343–346 同步与 docs/344/340 双版精准勘误，DOC SYNC ONLY / STATIC ONLY / CONFLICT 仅更正旧结论）
- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 343（87 行 / 14450 B）、344（78 行 / 13301 B）、345（82 行 / 13615 B）、346（77 行 / 11527 B）（均 UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 131→135 并加四行索引；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 343–346 四行摘要（项目版 CRLF 669→673、仓库版 LF 669→673，只追加不改旧行）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **双版精准勘误（B，14 处唯一命中，仅按旧原文片段、保留原行尾、不改其他文字）**：docs/344 §3/§6 双版各 5 处标「**已作废/勘误（docs/346 §3 CONFLICT）**：`r44_dispatch_index/s3_index.py` 字典反转 bug 导致 `HIT_COUNT=0` 误判；经 x25/x23 精确闭合 **5/7**（P1-A/B/C `state=16/20/26`、P2-A/B `state=17/21`），P3-A/B 0 命中仍 UNTESTED」；docs/340 §3 双版各 1 处标「**已作废/勘误（docs/344 §3）**：真 id=`0x1b`(27)/`0x20`(32)，为 2 倍算术误读」；docs/340 §4 双版各 1 处补注 docs/344 §4 `0x32a808c`/`0x32a80a0` 批量清零共享写者路径。
- **核心口径（C）**：docs/343/345 一层/二层直接调用点 `0x81000` 有界 0 命中但运行期来源 UNTESTED、CONFLICT 0；docs/346 经 x25/x23 精确 `(id,state)` 闭合 7 父槽 5/7（45 条正索引 / 81 条窗口命中），P3-A/B 0 命中仍 UNTESTED，7 槽运行期写入锚点 0 命中。
- **门禁与边界（D）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT 仅更正旧结论未新增排他项、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2`=INFERENCE、BL→`0x46228`=62；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。
## v0.3.52-r43-percpu-af-dispatch — 2026-12-31（第43轮：docs/336–342 同步与 docs/333/335/245/338 双版精准勘误，DOC SYNC ONLY / STATIC ONLY / CONFLICT 仅更正旧结论）
- **文档同步（A）**：补推 `242027b1b21ae4fac7dd2348ba682a6ce02a7357` 至 origin main 成功（第 2 次尝试，DNS pin `140.82.112.4`）；核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 336（104 行 / 15627 B）、337（75 行 / 14212 B）、338（121 行 / 26636 B）、339（73 行 / 12381 B）、340（91 行 / 11108 B）、341（94 行 / 16695 B）、342（78 行 / 13304 B）（均 UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 124→131 并加七行索引；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 336–342 七行摘要（项目版 CRLF 662→669、仓库版 LF 662→669，不改旧行）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **双版精准勘误（B，7 处唯一命中，仅按旧原文片段、保留原行尾、不改其他文字）**：333 §1/§6 2 处标「**已作废/勘误（docs/336 §1 CONFLICT）**」；335 §2.1 1 处标 VA 勘误（`0x3327754 13b000d0` / `0x3327758 73021f91` / `0x332775c 74c64491`，窗 `0x3327400..0x3327800` SHA `089c0c22…2e782e3bdf`）；245 §3 所指旧结论 2 处标「**已作废/勘误（docs/337 §1 CONFLICT）**」；338 2 处按 docs/338/341 最小补注 60→61 与 `0x52160 ret` 分隔；334 §5–§6 在 242027b 已含 docs/335 §3 勘误，跳过避免重复标注。
- **核心口径（C）**：核心口径：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT 仅更正旧结论未新增排他项、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议、`0x4940588` 未命名 AF/追焦状态机、`P=P2` 维持 INFERENCE；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件。
## v0.3.51-r39-percpu-resolution-caller2 — 2026-12-31（第39轮：docs/333/335 同步与 docs/329/334 双版精准勘误，DOC SYNC ONLY / STATIC ONLY / CONFLICT +2）
- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 333（44 行 / 9822 B）、335（78 行 / SHA `900082df42ae7d07b796b340d56f8975f146eed4fc0268abc209e29dedb39cb0`）（均 UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 122→124 并加两行索引；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 333/335 两行摘要（项目版 CRLF、仓库版 LF，不改旧行）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **双版精准勘误（B，CONFLICT +2，仅更正旧结论未新增排他项）**：按 `AGENTS.md` 对本项目版与仓库版 `docs/329` §1.2 与 `docs/334` §5–§6 按旧原文片段唯一命中做最小必要改动、保留原行尾、不改其他文字：329 在 `0x44eac 015834f8` 与 `0x473d0 835822f8` 旁标注「**已作废/勘误（docs/333 §3 CONFLICT）：实为 [0x5e3a0] 写者**」（由 `0x44ea4 00800e91`、`0x473c8 84800e91` 得基址），并补记 `x20=0x740490+(w0-1)*0x230` 与 `0x81000` 差 `-7074960`、`mod 560(0x230)=80≠0`、任意整数 w0 无解（排除 docs/327 §1.3 `x0=x20=0x81000`）；334 在 §5/§6 三处过宽负结果旁标注「**已作废/限定（docs/335 §3 CONFLICT）：P+0x169a0 在事件 0x17dd 分支有精确 u32 静态读，但不在 0x17d1 的 0/4/5/7 直接分支体内且运行期未证达**」。
- **核心口径（C）**：docs/333 有界枚举 78 条 64 B 寄存器变址 `STR`，`0x81000` 不可静态闭合；docs/335 caller2 `0x3327828` 与 `0x3327a9c` 同路径先后次序 VERIFIED，0/4/5/7 直接分支体 `P+0x169a0` 精确访问有界 0，同 handler 窗 `0x3448000..0x3448400` 事件 `0x17dd` 分支存在精确 u32 静态读 `0x3448350`→`0x3448354`→`0x3448358`（`cmp w1,#2`，P=P2 时 EA=`0x4940588`，条件算术 VERIFIED / 运行期 UNTESTED，须经公共循环头 `0x3447fdc→0x3447ffc→0x3448000`）。`0x4940588` 未命名 AF/追焦状态机。
- **门禁与边界（D）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、CONFLICT +2（仅更正旧结论未新增排他项）、G3 FAIL / G4 BLOCKED、AF 补丁冻结 / 禁止刷写建议不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件；不等待或同步 docs/336/337。
## v0.3.50-r38-cmd-crosswindow-af-payload — 2026-12-31（第38轮：docs/332/334 同步，DOC SYNC ONLY / STATIC ONLY / CONFLICT +0）
- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 332（38 行 / 7959 B）、334（62 行 / 10379 B）（均 UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 120→122 并加两行索引；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 332/334 两行摘要（项目版 CRLF、仓库版 LF，不改旧行）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **核心口径（B，CONFLICT +0）**：docs/332 5 条 `0x9e8` 存储跨窗均可界定且非 `[0x28f59e8]` 页、3 处 `0000d1b1` 在无 LDR literal 指向的 `0xd1xx` 半字表、多步链未闭合、建议将 `[0x28f59e8]`/`[0x29dcbcc]` 运行期写者挂起 UNTESTED 且无新精确地址不再扩大静态扫描；docs/334 三提交者 x2 静态形成 `0x4bb7e08`/`0x4929be8`(P2)/`0x47f5830`、caller2 到 P 槽完整有界数据流边但互斥且运行期消费哪条 UNTESTED、P=P2 条件可达/INFERENCE、三处均无 `0x4940588` 直接静态证达、AF 未命名。
- **门禁与边界（C）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 未证达（`0x1803ba0`）、CONFLICT +0、G3 FAIL / G4 BLOCKED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件；不等待或同步 docs/333/335。
## v0.3.49-r37-cmd-percpu-af-ctx — 2026-12-31（第37轮：docs/328/329/330 同步与 docs/327 双版精准勘误，DOC SYNC ONLY / STATIC ONLY / CONFLICT +2）

- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 328（52 行 / 10,225 B / SHA `bf7ce1f34a849f8b14448a6db4664618bfea2a3347dd325ee1375597dbb7f489`）、329（27 行 / 6,609 B / SHA `403effa2d87be78bfcf4df80e6e91c667deb729ae56f4ec766c48011cb0fc9c6`）、330（67 行 / 9,697 B / SHA `49b639fa4a32049725ae57df143093f76de85fcf9578da39424b5f242ddbadc5`）（均 UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README `.md` 计数 117→120 份并补三行索引；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 328/329/330 三行摘要（项目版 CRLF、仓库版 LF，不改旧行）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **勘误与结论（B，CONFLICT +2，仅更正旧有界结论未新增排他项）**：按 `AGENTS.md` 在项目版与仓库版 `docs/327_PERCPU_CURRENT_SLOT_WRITERS_2026-12-30.md` §1.2、§1.3、§2 对 3 处旧原文片段精准标作废（每版 3 处命中、双版合计 6 处；保留原行尾，不改其他文字）：§1.2 标「**已作废（docs/329 §3 CONFLICT）：枚举不完备**」并附 `0x5f498` 新命中列表（含 `0x46588 135822f8`/`0x465c0 135822f8`、`0x46890 9f5b38f8`、`0x468b4 975b38f8`、`0x468e4 135838f8`、`0x44eac 015834f8`、`0x44f24 015822f8`、`0x46db0 3f5820f8`、`0x46f78 025835f8`、`0x471f0 1f5835f8`、`0x473d0 835822f8` 等，`0x4660c` 的 `x24` 为运行期 rbit/clz 位索引）；§1.3 标「**已作废（docs/329 §4 CONFLICT）**」并更正 `0x4ce84 e00314aa` 的 `x20=0x740490+(w0-1)*0x230` 为运行期索引指针、非静态常量 `0x81000`（窗 `[0x4cd20..0x4cea4)` SHA `f22f005f2a3095cf39cf100976acdb555f7e963d877dbc4c3f84bbd09341369b`）；§2 同步「唯一写者/已闭合」口径。docs/328 `0xd1b1` 有界 0 命中、`[0x28f59e8]` 与 17 B 串写者 UNTESTED；docs/329 `0x81000` 不可静态闭合；docs/330 `x19=0x4b13620`、`P=u64[0x4b13630]`、间接写链 `0x17eeee8→0x17f20c8`、扩展枚举 8108 候选 `MATCH_ABS=0`、AF 归属未闭合。
- **门禁与边界（C）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件、不等待或同步 docs/332–334。

## v0.3.48-r36-fujifilm-tracking-20261231 — 2026-12-31（第36轮：docs/331 Fujifilm / X-H2S 外部跟踪同步，DOC SYNC ONLY / WEB RESEARCH / DOC ONLY / CITED）

- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 `research-history/docs/331_FUJIFILM_TRACKING_2026-12-31.md`（103 行 / 17,503 B / UTF-8 无 BOM / LF / SHA `f7d6036b6b334c9c32d10a9834433030fd949c8f35e79c19c81635eb8297198a`，`cmp` 通过；任务书标 104 行，实测 `wc -l`=103）至 `docs/internal/331_FUJIFILM_TRACKING_2026-12-31.md`；`docs/internal/README.md` 按实测不含 README 的 `.md` 计数 116→117 份并补 331 索引行；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 331 一行摘要，不改写旧结论；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **窗口结论（B，2026-12-30 07:35Z→2026-12-31 00:32Z）**：docs/331 Fujifilm / X-H2S 外部跟踪（2026-12-31，窗口 2026-12-30 07:35Z→2026-12-31 00:32Z，WEB RESEARCH / DOC ONLY / CITED / 只读检索 / X-H2S v7.30 / 真机 NOT TESTED）：实质新增 11 条（全部来自 openfugaku/openfugaku-tools，3 条直接涉及 X-H2S）：PR #1952（draft）新增 X-H2S 7.31 firmware record 与 stock emulator start（自述 610 tests 通过、仅 stock 启动、无真机运行/无 7.31 SD boot）；PR #1679 评论 rebase X-H2S 7.30 SD boot v2 facts（依赖未合并 #1231、含作者自述一台 7.30 真机两次启动）；Issue #1672 评论明确无 7.31 SD boot 镜像并警告「7.30 卡禁用于 7.31 机身，代码地址不同」；另有 main HEAD `03bfc0a517f3` + 4 prerelease 与 PR #1959/#1958/#1960/#1957/#1956/#1954/#1953/#1951/#1885/#1871/#1851 等其他机型/模拟器条目（N4–N11）。官方 X-H2S 页仍 Ver.7.31 / `FWUP0027.DAT` 无实质新增；`arrebolmedia/xh2s-cine-mod`、`ocf-archive/fujifilm-x-h2s-firmware-tools`、OpenGateXT5、fujimod.com 与 camerafirmwarehacks.com 基线不变；官方公告页 / Fuji Rumors / `fujimod.com/bodies/x-h2s/` 直连超时按基线不变处理。全部外部地址/补丁/哈希/卡文件禁平移到 X-H2S v7.30、真机 NOT TESTED、G1/G2/G3 FAIL、G4 BLOCKED 不变；唯一下一步：仅以只读元数据跟踪 PR #1952 / PR #1679 是否合并或出现新评论/新提交，并留意官方页是否越过 Ver.7.31。
- **门禁与边界（C）**：DOC SYNC ONLY / WEB RESEARCH / DOC ONLY / 只读检索 / X-H2S v7.30 / 真机 NOT TESTED；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片、未提交禁提交文件；不等待 docs/328–330、不改旧证据文档。

## v0.3.47-r35-cmd-percpu-af-alias — 2026-12-30（第35轮：docs/325/326/327 同步与 docs/314 范围性结论标作废，DOC SYNC ONLY / STATIC ONLY / CONFLICT +1）

- **文档同步（A）**：核对仓库 `docs/internal/` 同名不存在后逐字节复制项目版 325（54 行 / 8266 B / SHA `12f16864ea2eaf5ad99e76facc5f772fef8ced7ed787b91418994148c5244bf7`）、326（34 行 / 7442 B / SHA `0a43951aedc3a75276f4e1480b125879e110e11c49e8198c76fd84ddb0806b30`）、327（30 行 / 6568 B / SHA `8c4a5a2827aea4e293ff97e38dfb5d9ef7d3ffa471f13e0b44a3e51d07bce3b0`）（均 UTF-8 无 BOM / LF，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测不含 README 的 `.md` 计数 113→116 份并补 325/326/327 索引行；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 325/326/327 三行摘要（326 注明 CONFLICT +1）；按 AGENTS.md「新证据推翻旧结论标作废」在项目版与仓库版 `docs/314_FFBOOT_DYNAMIC_WRITERS_R3_2026-12-30.md` 对 `[0x29dcbcc]`「0 命中/未见写者」片段加精准标作废注记（保留原行尾与其余结论）；同步 `STATUS.md`、`docs/02-progress.md` 及项目 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」节。
- **有界结论（B，CONFLICT +1 / 未新增排他项）**：docs/326 `[0x29dcbcc]` 经非 ADRP 多步链定位 6 处 STRH 写者 `0x2f0baa8/0x2f0baf8/0x2f0bad0/0x2f0bb14/0x2f2b388/0x2f2b364`，更正 docs/314 R3-1.1/1.3 与 docs/324 §3 旧范围性 0 命中表述（CONFLICT +1），`0xd1b1` 字面量 0 命中、`0x29dcc70` 半字表全 0、`[0x28f59e8]` UNTESTED；docs/327 `0x456b8` 为字面量池 `0x5f458`，每 CPU 当前对象槽 `[0x5f458+cpu*8]` 唯一写者 `0x451d8/0x451dc`，上游 `[0x5f498+idx*8]` 写者 `0x461fc/0x4660c`，`0x45320` 经 `0x45e00` 写线程栈帧与 `eret`/`elr_el1`，`0x81000` 恒等 NOT VERIFIED / UNTESTED；docs/325 38 处 `#0x3468` = 3 store + 35 load，P 槽写者 `0x3447cf0` 源自 `0x3447cec ldp x2,x3,[x19,#0x10]` ⇒ `P=u64[ctx+0x10]=u64[0x4b13630]`，4 区 61,318 窗/12,371,182 指令/608,819 store/13,241 索引 store ⇒ `0x4940000..0x4941000` 写 0 命中（有界 0 ≠ 不存在；两处全零区间未解码），`P=P2` 仍 INFERENCE，AF 不命名。
- **门禁与边界（C）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；**222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED** 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。

## v0.3.46-r34-1803ba0-entry-closure — 2026-12-30（第34轮：docs/324 `0x1803ba0` 入口有界定点追查与命令码绑定同步，DOC SYNC ONLY / STATIC ONLY / VERIFIED_STATIC）

- **文档同步（A）**：新增前核对仓库 `docs/internal/` 无同名，逐字节复制项目版 `research-history/docs/324_1803BA0_ENTRY_CLOSURE_2026-12-30.md`（60 行 / 10713 B / UTF-8 无 BOM / LF / SHA `526854bbf5940c27b2912cbee8e23c288d60def4f2ade521dd061060becff2d8`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 按实测不含 README 的 `.md` 计数 111→113 份并补 324 索引行；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 324 一行摘要（项目版 CRLF、仓库版 LF，不改旧结论）。
- **有界结论（B，VERIFIED_STATIC / 条件见证）**：`0x1803ba0` 入口有界定点追查与命令码绑定（STATIC ONLY / X-H2S v7.30 / VERIFIED_STATIC / 真机 NOT TESTED）：第二道相等门 `0x2f24be0`（窗 SHA `714af7ccfabd8d6b2e0e5c1f8e6cb5d8f70ff74667ada3e5f9c1a5a7bebba7c4`）解析 `[0x28f59e8]` 字符串并强制相等门 `[0x29e3584]`(B)/`[0x29e3588]`(C)，确认 `0x1803ba0` 参数 `w0=[0x29e3584]+k (0<=k<C)`；`0x1803b64` 仅 2 处 BL（`0x2d56c30` 排他解、`0x2f24d18`），`0x2f24d18` 唯一直接调用者 `0x2f24be0`、后者唯一直接调用者 `0x2f2cdfc`（窗 SHA `53e2e8dcee91c244d0005f905c75f1935fcaaca9253d19504130ec331f6bb94c`）；跳表索引 432 ⇒ 命令码 `0xd1b1` 经 `[0x29dcbcc]` 分派至 `0x2f24be0`；条件见证：若运行时 `[0x28f59e8]` 为 `000001fdd3,0001,...` 且 `[0x29dcbcc]=0xd1b1` 触发，则 `0x1803ba0` 写 `[0x23dbc30]=0x1fdd3`（非运行时证明）；222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED / 真机 NOT TESTED 不变。 唯一下一步：在 APP 内对 `[0x29dcbcc]` 与 `[0x28f59e8]` 写者做 ≤`0x400 B` 有界定点追查（docs/326 已在产）。
- **门禁与唯一下一步（C）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL / G4 BLOCKED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。唯一下一步：追 `[0x29dcbcc]` 与 `[0x28f59e8]` 写者（docs/326 已在产）。

## v0.3.45-r34-task5e-x0 — 2026-12-30（第34轮：docs/320 任务 `0x5e` `x0` 包装层同步，DOC SYNC ONLY / STATIC ONLY / VERIFIED / UNTESTED）

- **文档同步（A）**：新增前核对仓库 `docs/internal/` 无同名，逐字节复制项目版 `research-history/docs/320_TASK5E_X0_BINDING_2026-12-30.md`（33 行 / 8326 B / UTF-8 无 BOM / LF / SHA `6112fd0fe53ff6e2a259b7a9491d7e6be861692445929ef47a6675d5056e9b84`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 实测计数 111→113 份并补 320 索引行；双版 `116` 各追加 320 一行摘要（项目版 CRLF、仓库版 LF，不改旧结论）。
- **有界结论（B，CONFLICT 0）**：任务 `0x5e` 记录 `[+0x198]→[+0x178]` 线程启动包装层实参与 `x0` 最终绑定有界追踪（STATIC ONLY / X-H2S v7.30 / VERIFIED / UNTESTED / 真机 NOT TESTED）：包装层 VERIFIED 闭合——`0x560c0 ldr x1,[x19,#0x178]`、`0x560c4 ldr x0,[x19,#0x198]`、`0x560c8 blr x1`（窗 SHA `62cfa0d144a217...377`）；入口 `0x4ce78..0x4ce88` 传 `x20=0x74490+(id-1)*0x230`；`0x442a0` 存 `0x5609c` 与 `0x81000`，`0x45320` 经每 CPU `0x456b8` 当前对象 `blr x1`；**运行期对象恒等 `0x81000` 的 1 跳 UNTESTED**，故 `0x1800f80` 运行期 `x0` 最终绑定 NOT VERIFIED；CONFLICT 0，222 排他 / 1 有界未证达（`0x1803ba0`）与 G4 BLOCKED、真机 NOT TESTED 不变。 唯一下一步：追 `0x456b8` 每 CPU 当前对象槽一层静态写者与 `0x45320` 的函数指针来源。
- **门禁与唯一下一步（C）**：DOC SYNC ONLY / STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；222 排他 / 1 有界未证达、G4 BLOCKED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。唯一下一步：追 `0x456b8` 每 CPU 当前对象槽一层静态写者与 `0x45320` 的函数指针来源。

# CHANGELOG

本项目同时记录**版本**与**证据等级变更**。结论被推翻时**不删旧条目**，只加「已证伪 / 作废」注记 —— 这是刻意的：错过的路也是结果。

格式：`版本 · 日期 · 变更 · 证据等级 · 作用域`

## v0.3.44-r34-af-const-extended — 2026-12-30（第34轮：docs/321 常量 2/4 扩展源与索引 store 有界枚举同步，DOC SYNC ONLY / STATIC ONLY / VERIFIED（有界）/ CONFLICT 0 / UNTESTED）

- **文档同步（A）**：新增前核对仓库 `docs/internal/` 无同名，逐字节复制项目版 `research-history/docs/321_AF_CONST_EXTENDED_WRITERS_2026-12-30.md`（67 行 / 8,771 B / UTF-8 无 BOM / LF / SHA `aec902d37d187e4b2d53f7dd0cd18658927f5f5943bc2eedab239a769aec817a`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 按实测不含 README 的 `.md` 计数 110→111 份并补 321 索引行；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 321 一行摘要，不改写旧结论；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节；不等待或同步在产的 docs/320/324/325。
- **有界取证（B，CONFLICT 0）**：承接 docs/318 §6，APP+OS+LAZY 共 40,706 个 ≤`0x400 B` 块 / 8,510,373 条指令，常量 2/4 源扩展至同块算术/位运算/移位/查表/寄存器合并并纳入 12,774 条索引 store，8,093 条候选；`MATCH_ABS=0`/`MATCH_P_169A0=0`/索引变体=0/`CONFLICT=0`（有界 0 命中≠不存在）；正对照 `0x3327754→0x3327824` 解析 `0x4940588` 与 docs/318 一致（VERIFIED）；最接近写 `0x3304668 str w1,[x0,#0x510]`⇒`0x4928510`（差 `0x18078`，窗 SHA `b48b4423…137a`）；OS `0x161a6dc`/`0x161a6f8` 两处 `#0x3468` ±`0x400 B` 常量候选 0，LAZY 0 处，两区 `0x4940000`/`0x4b13000` 页锚点 0；直接写者未闭合、AF 归属 UNTESTED、不命名 AF/追焦状态机；G3 FAIL、222 排他 / 1 有界未证达（`0x1803ba0`）、G4 BLOCKED、AF 补丁冻结与禁止刷写建议不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。
- **唯一下一步（C）**：按 docs/321 §6 在 ≤`0x400 B` 有界、不建全局 CFG、不命名 AF 状态机前提下，从 OS 两处与 APP 36 处 `#0x3468` 位移出发对向 `P` 写入的指针做有界 2 级别名闭合，并枚举 `0x4940000..0x4941000` 页全部宽度 1/2/4/8 静态写（含 `[Xn,Xm,{shift}]`）；在直接写者及其业务锚点被证明前 AF 名称与补丁操作继续冻结。

## v0.3.43-r34-fujifilm-tracking — 2026-12-30（第34轮：docs/322 Fujifilm 外部进展增量跟踪 14:52–15:35 窗口同步，DOC SYNC ONLY / RESEARCH / DOC ONLY / CITED）

- **文档同步（A）**：新增前核对仓库 `docs/internal/` 无同名，逐字节复制项目版 `research-history/docs/322_FUJIFILM_TRACKING_2026-12-30_R34.md`（74 行 / 13,350 B / UTF-8 无 BOM / LF / SHA `45c4748b0b87c9fcc0022ca30102567f1b6e611ab3d6c57f9d9a522b370a4124`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 按实测不含 README 的 `.md` 计数 109→110 份并补 322 索引行；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 322 一行摘要，不改写旧结论；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节；不等待 docs/320/321/324。
- **窗口结论（B，14:52–15:35 +08:00）**：窗口 2026-12-30 14:52–15:35 +08:00（06:52–07:35Z），RESEARCH / DOC ONLY / 纯离线只读检索：**实质新增 1 条**——`openfugaku/openfugaku-tools#1526` 新评论 `issuecomment-8213020971`（`2026-12-30T07:01:31Z`，维护者 `teiermobi`）：X-E5 1.12 第二台未写入机身首次安装并 survives automatic power off、`FUREZ.BIN` 载荷名称字段列入安装程序待办、下一版本 `1.1.10` 处于最后一轮测试、**卸载/移除仍只在模拟器跑过**、要求保留 SD boot v1 卡作为回退路径；证据等级 `未测`（社区一手自述、本项目未复现），**不可平移、真机未测**。官方一手直连 15:30 HTTP 200 确认 Fujifilm X-H2S 固件页 `Version: 7.31 Last Updated: 11.10.2026`、`FWUP0027.DAT`（补齐 docs/317:38 与 docs/265:63 的 403 缺口），官方无实质新增；Fuji Rumors RSS 无 X-H2S 条目；`arrebolmedia/xh2s-cine-mod` HEAD `991dd91ce08d`、`ocf-archive/fujifilm-x-h2s-firmware-tools` HEAD `810db318cac4`、OpenGateXT5 `9bbf0c789ef1`、openfugaku-tools main `744c01989259` 与 release `build-744c0198925932332749d2ec50581b05a22de1e5`、fujimod.com / camerafirmwarehacks.com 均基线不变（补齐 docs/317 两限流仓库核对）。门禁 G1/G2/G3 FAIL、G4 BLOCKED 不变，外部地址/补丁/boot_rom/DAT/卡文件禁平移；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。
- **唯一下一步（C）**：继续按「仅只读元数据」跟踪 `openfugaku/openfugaku-tools#1526` 中 `1.1.10` 是否正式发布及移除/回滚路径是否由模拟器推进到真机验证；不下载、不构建、不平移任何 X-E5 地址或 `FUREZ.BIN` 到 X-H2S v7.30，不改变 G1/G2/G3/G4 门禁。

## v0.3.42-r34-host-resource-gate — 2026-12-30（第34轮：docs/323 宿主资源门禁结构性不可能判定同步，DOC SYNC ONLY / VERIFICATION / HOST MEASUREMENT ONLY）

- **文档同步（A）**：新增前核对仓库 `docs/internal/` 无同名，逐字节复制项目版 `research-history/docs/323_HOST_RESOURCE_GATE_STRUCTURAL_2026-12-30.md`（43 行 / 3,671 B / UTF-8 无 BOM / LF / SHA `c8a34fc032b8c1cf7b036df1d6d6a8298b511d8c4384d219614c636f8ba9f5a1`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 按实测不含 README 的 `.md` 计数 108→109 份并补 323 索引行；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 323 一行摘要，不改写旧结论；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节；不等待或同步在产的 docs/320–322。
- **只读宿主采样与门禁判定（B，VERIFIED / BLOCKED）**：2026-12-30 15:26:19 / 15:26:49 / 15:27:19 三次只读宿主采样（间隔 30 s）：CPU `LoadPercentage` 91%/70%/71%（PerfCounter 总利用率 69.5%/38.42% 口径不同，均不改变结论）、`Win32_OperatingSystem.TotalVisibleMemorySize` 总可见物理内存 **7.85 GiB**、空闲物理内存 1.451/0.748/1.818 GiB、模拟器进程 0（排除命令自身文本误报）；本地查看器 `server.py --port 49773` 持续监听（PID `15044`，`127.0.0.1:49773`；属本地查看服务，非模拟器进程，不计入门禁）。用户门禁 `CPU 连续 3 次 ≤40% ∧ 无模拟器进程 ∧ 空闲内存 ≥10 GiB`：CPU FAIL、无模拟器进程 PASS、空闲内存 ≥10 GiB **FAIL（结构性不可能）**——物理总量 7.85 GiB < 10 GiB，理论上限比阈值至少低 2.15 GiB，即使 CPU 完全空闲、零进程占用也无法满足，非暂时负载波动。未自行放宽或改写阈值；G3 FAIL、G4 BLOCKED、真机 NOT TESTED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。后续不再以「等待内存回升」轮询本机动态门禁，改以静态有界取证为主；若确需动态验证，须先向用户报告此结构性限制，由用户决定更换更高内存宿主或显式修订判据后再评估。
- **唯一下一步（C）**：后续以静态有界取证为主，不再轮询本机动态门禁；动态验证需先报告结构性限制，由用户更换更高内存宿主或显式修订判据后再评估。

## v0.3.41-r33-af-const-writers-task5e — 2026-12-30（第33轮：docs/318 常量 2/4 写者回溯 + docs/319 任务 0x5e 上游入参同步与 docs/315 地址勘误标注，DOC SYNC ONLY / DOC CORRECTION / STATIC ONLY）

- **文档同步（A）**：新增前核对仓库 `docs/internal/` 无同名，逐字节复制项目版 `research-history/docs/318_AF_CONST2_4_WRITER_BACKTRACE_2026-12-30.md`（58 行 / 8,018 B / UTF-8 无 BOM / LF / SHA `adeef339f5b495aafe4c3492fa57836e5e991f3f5c4468e3d73b996d6de8d69d`，`cmp` 通过）与 `319_TASK5E_CONTEXT_UPSTREAM_2026-12-30.md`（41 行 / 10,402 B / UTF-8 无 BOM / LF / SHA `e72123bb7061ec1d867ff2a8d2bc322b56f0b41e9d91aded125c74edd9cf8e52`，`cmp` 通过）至 `docs/internal/`；`docs/internal/README.md` 按实测不含 README 的 `.md` 计数 106→108 份并补 318/319 索引行；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 318、319 两行摘要，不改写旧结论；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **勘误标注（B）**：按 `AGENTS.md`「新证据推翻旧结论时，在原文档标作废/勘误」，在项目版与仓库版 `docs/315_FFBOOT_DYNAMIC_WRITERS_R4_2026-12-30.md` §3.1 与 §5 两处 `0x1800ee0c` 按原文片段加注「**勘误：应为 `0x1800eec`，见 docs/319**」，保留其余原文与 LF，不删改其他结论（标注后 SHA `8e29859a0a0f5c6b290f9efb4bc387634ee1d0ac9aeb15c03289887e5f6a477b`）。依据 docs/319 R5-1.1：全镜像 BL 目标 `0x18013c0` 唯一调用者实为 `0x1800eec 35010094`，`0x1800ee4` 为 x0 纯直通包装。
- **docs/318 取证（C，CONFLICT 0）**：APP 全段 `0x2cca000..0x3af2000` 14,496 个 ≤`0x400 B` 窗 / 3,710,976 条指令、19,005 条常量 2/4 定义、4,045 条 store 候选，≤2 级基址回溯 `MATCH_ABS=0`/`MATCH_P_169A0=0`/`CONFLICT=0`（有界 0 命中 ≠ 不存在）；检测器正对照校准 **VERIFIED**（`0x3327828` 链命中 `0x4940588`，`0x3447ab8` 后虚拟链命中 `0x169a0`）；`0x344e734` 四分支体 5 组常量→store 均非目标字；AF/追焦归属仍 **UNTESTED/未证实**，拒绝强行命名。
- **docs/319 取证（D，语义 CONFLICT 0）**：`0x1800eec` 唯一 BL 调用者、`0x1800ee4` 纯直通；`0x180228c mov x0,#0`→`0x1802290 bl 0x1800ee4`⇒`0x1801428` 将 0 写入 `0x25516d0`（上游 x0 保存槽，非已证业务对象，业务语义 NOT VERIFIED）；`0x1800f80` 的 x0 是读指针，`ldr x1,[x20]` 写 R2 `[0x296a7e0]`，非 `desc=0x81000`/`[desc+0x178]` 派发；68 窗一层写者核验仅 1 命中即已知 `0x1801428→0x25516d0`，四表/代码槽写者 0（有界 0 命中 ≠ 不存在）。
- **事实备注与门禁（E）**：本回合已按用户要求用老海岸风景帧产出 7 张 HOST PREVIEW / WEB MOCKUP 截图于 `E:/AIWorkspace/cache/tmp/wave_gui_v5/screenshots_20261230/`（仅 host / WEB MOCKUP 产物，非模拟器帧、非真机画面）；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成新图片。 STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL、222 排他 / 1 有界未证达（`0x1803ba0`）、G4 BLOCKED、AF/追焦归属未证（拒绝命名、AF 补丁冻结）；`0x1fdd3/0x1fdd4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE。
- **唯一下一步**：按 docs/319 §4 在同等 STATIC ONLY / ≤`0x400 B` 有界口径下追踪 `0x74490+(0x5e-1)*0x230` 任务记录 `[+0x198]`（`#0x25516d0` 指针）与 `[+0x178]`（`0x1800f80` 入口）到线程启动/`BLR` 的实参传递，以闭合 `0x1800f80` 的 `x0` 最终绑定；备选 docs/318 §6 将常量 2/4 源扩展到同基本块算术/查表/寄存器合并并纳入索引 store 有界枚举、覆盖 OS/LAZY 相邻初始化流；在找到直接写者及业务锚点前 AF 名称与补丁操作继续冻结。

## v0.3.40-r32-fujifilm-watch-late — 2026-12-30（第32轮：docs/317 富士胶片/X-H2S 外部跟踪 14:00–14:52 晚窗口同步，DOC SYNC ONLY / CITED / 只读检索）

- **文档同步（A）**：新增前核对仓库 `docs/internal/` 无同名，逐字节复制项目版 `research-history/docs/317_FUJIFILM_WATCH_2026-12-30_LATE.md`（69 行 / 9,741 B / UTF-8 无 BOM / LF / SHA `12f4a48284037fab914d5cec2e9a255d122b07d60cd07e123608dd0d9b9b0060`，`cmp` 核验一致）至 `docs/internal/`；`docs/internal/README.md` 按实测不含 README 的 `.md` 计数 105→106 份并补 317 索引行；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 317 一行摘要，不改写旧结论；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **窗口结论（B，2026-12-30 14:00–14:52 +08:00）**：以 docs/260/276/292/307 为去重基线，**实质新增 2 条第三方仓库 PR**——N1 [openfugaku-tools PR #1879](https://github.com/openfugaku/openfugaku-tools/pull/1879)（draft）新增 `prores::check_dimensions`（宽/高 16–8192、宽偶数）+ 6 拒绝尺寸回归测试，修正 `board/prores.rs:158–179` 校验前渲染致 16382×8191 约 768 MiB 临时缓冲，补 X-M5 1.30 device-graph/checkpoint 测试（XP5 防御性改动，非 AF/波形补丁）；N2 [PR #1945](https://github.com/openfugaku/openfugaku-tools/pull/1945)（draft）为 X-E4 2.01 `catalog/firmware/xe4/2.01/firmware.json` 补 `boot_rom` 32 KiB @ `0xfff00000`（SHA `2a8b6998…7b24a4`），均未跑真机。另记 1 条 X-H2S 相关社区请求（N3 [issue #1672](https://github.com/openfugaku/openfugaku-tools/issues/1672)「X-H2S 7.31 is out」新评论，无代码/补丁/测试结果，反证 7.31 firmware record 与 SD boot 仍缺，不计实质新增）；官方原文无实质新增（仍 Ver.7.31 / 2026-11-10）；fujimod.com、OpenGateXT5、Camera Firmware Hacks、Fuji Rumors 无窗口内新增。
- **未取得与门禁（C）**：`arrebolmedia/xh2s-cine-mod`（docs/307 基线 HEAD `991dd91ce08d`）与 `ocf-archive/fujifilm-x-h2s-firmware-tools`（docs/260 基线 pushed 12-02）因 atom 30 s 超时 + GitHub core 60/h 限流本轮状态未取得，按基线不变处理；全部外部机型地址、补丁、boot_rom、DAT 与卡文件禁平移到 X-H2S 7.30，上游/模拟器结果≠真机可用或安全可刷；真机 X-H2S NOT TESTED，G1/G2/G3 FAIL、G4 BLOCKED 不变；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。
- **唯一下一步**：GitHub core 配额恢复后，仅补查上述两仓 HEAD 是否越过 docs/307/docs/260 基线，并留意 openfugaku-tools 是否出现 X-H2S 7.31 firmware record / SD-boot 镜像（只读元数据，不下载构建、不平移地址或补丁）。

## v0.3.39-r32-r4-af-event17e6 — 2026-12-30（第32轮：定稿 docs/315 R4 + docs/316 事件 `0x17e6` 指针消费同步，DOC SYNC ONLY / STATIC ONLY / EMULATOR ONLY）

- **文档同步（A）**：先核对仓库 `docs/internal/` 无同名，再逐字节复制项目版 `research-history/docs/315_FFBOOT_DYNAMIC_WRITERS_R4_2026-12-30.md`（44 行 / 12,231 B / SHA `0990cf157b05d64fb4ef47c749c9a2d046b7e5633c622ed1f7386363b76530f5`）与 `research-history/docs/316_AF_EVENT17E6_POINTER_CONSUMPTION_2026-12-30.md`（86 行 / 12,143 B / SHA `e00045c32e19b4f9e1d2d2f941c54199372e3b43ddfbc6147d27449ea9905cae`）至 `docs/internal/`；不等待或同步在产 docs/317。`docs/internal/README.md` 按实测不含 README 的 `.md` 计数 103→105 份并补 315/316 索引行；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 315、316 两行摘要，不改写旧结论；同步 `STATUS.md`、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **docs/315 取证（B，CONFLICT 0）**：`0x1800f80` 入参 `x0` **VERIFIED** 指向任务 `0x5e` 描述符上下文 `0x25516d0`（经 `0x1801414/18`→`0x17edb98`→`0x4ceb8`→`0x4cd20`），非 `desc=0x81000` 或 `[desc+0x178]` 派发；`0x29dcbcc`/`[0x28f59e8]` 非 ADRP 写者 557 窗命中 0、17 B ASCII 字面量 0，均 **UNTESTED**（有界 0 命中≠不存在）；`0x55f68`/`0x4d054` 上游到 R2/两槽可达性 UNTESTED；R3 `ADRP #0x29db000` 页号精确化为 `#0x29dc000`（结论不变）。
- **docs/316 取证（C）**：事件 `0x17e6` 下游搬运链 **VERIFIED**（`0x3447abc`→`0x3447ae0`→`0x34498b0`→`0x3448ab0`→`0x344e734`），接收侧 6 块/6 被调直接写 0；`0x4940588` 同读于 Fix1==2、caller2==4、消费者四值 2/3/5/4（P=P2 ⇒ INFERENCE）；AF/追焦业务归属仍 INFERENCE/UNTESTED、拒绝强行命名，AF 补丁冻结/真机 NOT TESTED 不变。
- **门禁与口径（D）**：STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；G3 FAIL（G3.1 FAIL、G3.5 `dump-1b000240` FAIL、其余 8 项 PASS）、222 排他 / 1 有界未证达（`0x1803ba0`）、G4 BLOCKED、AF 归属 INFERENCE/UNTESTED（未证）；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。
- **唯一下一步**：docs/315 §5 追 `0x1800ee0c` 上游入参与 `0x25516d0` 内容 / `0x4cd20`、`0x43240` 写者核验 / `0x2f290f0` 17 B 串生成逻辑；或 docs/316 §6 作者侧写 2/4 常量回溯（≤2 级基址、≤`0x400 B`）与 `0x344e734` 四状态分支体 Q/R/P 别名写 2/4 有界符号追踪（同一事件 `0x17e6` 下游方向已穷尽，无新唯一下一步）。

## v0.3.38-r32-dynamic-writers-r3 — 2026-12-30（第32轮：docs/310/314 标作废旧结论 + 最终文档同步，DOC CORRECTION / DOC SYNC ONLY / STATIC ONLY）

- **标作废旧结论（A）**：按 docs/314 §4 精确文案，以旧原文片段在**项目版与仓库版** `research-history/docs/306_FFBOOT_DYNAMIC_WRITERS_2026-12-30.md`（两版均 LF）命中并替换第 28 行 §2 D2「均 0 命中」整行，联动更正第 13 行 `CONFLICT 全程 **0**`→`CONFLICT **1**（…）`、第 40 行「无 `BLR/BR`」0 命中表述、第 47 行「0 命中」表述（共 4 处按片段命中），并同步第 41 行 `CONFLICT **0**`→`CONFLICT **1**` 避免内部计数矛盾；其余原文与 LF 行尾保留。
- **勘误与有界事实（B）**：项目版 `research-history/docs/310_FFBOOT_DYNAMIC_WRITERS_R2_2026-12-30.md` 顶部新增 docs/314 §1 勘误块，4 处旧命令码槽 `0x2d7b1cc` 全部按片段标注「勘误：应为 `0x29dcbcc`，见 docs/314 §1」，补 28 个 `0x2f2c260` 直接 BL 调用者逐处前 4 条内均有 `20008052 mov w0,#1`（25 紧邻、3 隔 1 条）、28 窗写者 0 命中、全镜像 17 B ASCII 字面量 0 的有界事实；未删改其余结论。
- **文档同步（C）**：逐字节复制项目版 `docs/310_...`（SHA `c74a49f972a7896eb7945125834e7847f232cc2d568f7be536f5b0ad626d4a35`）与 `docs/314_...`（73 行 / 21882 B / SHA `1b4a05e18e2b615e2f1e03b5b400a737e9aced48802dc5b0188adb1805cc88f0`）至仓库 `docs/internal/`（复制前核对仓库 310/314 均不存在）；`docs/internal/README.md` 份数按实测不含 README 的 `.md` 文件数 101→103 并补 314/310 索引行；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 310、314 两行摘要；同步 `STATUS.md`、`docs/02-progress.md`、项目 `CONTINUOUS_TASKS.md`、`PROJECT_STATE.md`「最新回合」节。
- **门禁与计数口径（D）**：**222 排他 / 1 有界未证达（`0x1803ba0`）**、`0x1fdd3/0x1fdd4` 运行时写入 NOT VERIFIED、业务命名 INFERENCE、G3 FAIL（G3.1 FAIL、G3.5 `dump-1b000240` FAIL、其余 8 项 PASS）、G4 BLOCKED、真机 NOT TESTED；新增 CONFLICT 2（docs/306 §2 D2 广义「均 0 命中」被证伪、docs/310 命令码槽 `0x2d7b1cc`→`0x29dcbcc`）仅更正旧有界否定结论、未新增排他项。
- **唯一下一步**：docs/314 §6 ① 同步批次应用 §4 标作废与 docs/310 §1 勘误（本批已完成）；② 对 `0x29dcbcc` 非 ADRP 路径与 `[0x28f59e8]` 运行期写者做定点有界检索；③ 对 `0x55f68`/`0x4d054` 间接表回溯上游一层；④ 对 `0x1800f80` 入参 `x0` 来源做有界追踪。

## v0.3.37-r32-scratch-cut-compare — 2026-12-30（第32轮：docs/313，四轮 B/C/D/E scratch cut 与画布终态对照，ARTIFACT AUDIT ONLY / EMULATOR ONLY / DOC SYNC ONLY）

- **新增/同步证据**：逐字节复制项目版 `research-history/docs/313_SCRATCH_CUT_CANVAS_COMPARE_2026-12-30.md`（97 行 / 16,267 B，SHA `23a6ec73db87f274a35c1a148666ff78ab3be04040abca1e63136063b2ee5ba1`，UTF-8 无 BOM / LF，新增前核对同名仓库文件不存在）至仓库 `docs/internal/`；项目版（CRLF）与仓库版（LF）`116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 313 一行摘要，不改写旧结论；`docs/internal/README.md` 100→101 份（实测 101 个不含 README 的 `.md`）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」节。
- **docs/313 VERIFIED / CONFLICT（H1 反证）/ UNTESTED（H2 次数）**：四轮 `dump-6100000.bin` 画布 SHA 全同 dimmed 恢复快照 `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc`（≠ C pass1 golden `1758d7ab…dc694`，差 11,365/298,422 px）；`hist_sum` 9,644,488 / 7,823,144 / 13,224,232 / 3,373,944（57.7112% / 46.8126% / 79.1319% / 20.1892%）为末次 `sample_wave_grid` 单次未完成 Pass 相位，与 guest 秒 3.0/4.637/2.601/8.0、墙钟 213.17/468.50/698.61/636.71 s、CPU0 指令 46.42/42.23/52.92/38.95M 非单调脱钩，**吞吐差异不决定终态**；写头后 26/52/19/108 次入口每次 `panel_snapshot(...,true)` 恢复快照覆盖前帧，四轮末次均停在 `sample_wave_grid`，`os_commit/frame` 桥 0 命中无独立提交路径。
- **两假说判定**：**H1「从未完成一次 Pass」= CONFLICT（VERIFIED 反证）**——头 `WAV5/1062/281/0x400069` 唯一由 `wave_render_rgba` 的 `matched=false && rc==0` 分支写入，`0x400069 = Luma` 唯一 `rc==0` 路径在 `lib.rs:894`（位于 `:840` 完整 298,422 px Pass、`:847-892` 合成与 `:893 draw_label` 之后），故四轮至少各有一次（首入口）完整 Pass + 合成写回；**H2「完成但被下次入口恢复快照覆盖」= VERIFIED（机制与终态）/ UNTESTED（完成 Pass 具体次数、紧邻末次前是否刚完成一次）**，恢复动作抹掉前帧证据，不能把「末帧=dimmed」错读为「全程零完成」。
- **门禁与边界**：G3 FAIL（G3.1 FAIL、G3.5 `dump-1b000240` FAIL、其余 8 项 PASS）、222 排他 / 1 未证达（`0x1803ba0`）、G4 BLOCKED、真机 NOT TESTED、历史 Pass 完成与否 UNTESTED 均不变；DOC SYNC ONLY，未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片；不等待或同步在产的 docs/314，不改 docs/306。唯一下一步：若获授权，按 docs/313 §5 做 docs/305 §4 六见证 PC 最小只读取证（`XT5_WATCH_ALL=1 --watch-pcs 0x60017a8,0x6000334,0x60009a4,0x6001a08,0x9000164,0x9000178`），不引入 `FUJIMOD_VERIFY_SETTLED` 变更、不重跑本对照、不宣称 G3 PASS、不外推真机。

---

## v0.3.36-r32-counter-correction — 2026-12-30（第32轮更正：docs/312，标作废旧结论 + 同步证据，DOC CORRECTION / DOC SYNC ONLY）

- **新增/同步证据**：逐字节复制 `docs/internal/312_COMBO_COUNTER_CORRECTION_2026-12-30.md`（104 行 / 13,392 B，SHA `20596d67cd3fd5d7c9e18dacedf5b175779ace6069b3d19a8aadea02f8779697`，UTF-8 无 BOM / LF，同名不存在）至仓库；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 docs/312 摘要行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 99→100 份（实测 101 个 `.md` 含 README）；同步 `STATUS.md`、`docs/02-progress.md` 与项目 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」节。
- **AGENTS.md:19 更正秩序**：按 docs/312 §2 精确更正清单 C1–C5 以**旧原文片段**（非漂移行号）在项目与仓库版 `docs/304`、`CONTINUOUS_TASKS.md`、`PROJECT_STATE.md` 原处标**作废（被 docs/312 推翻）**并补新值：C1 `docs/304` `dump-1b000240.bin` SHA256 行（原「== v4 combo G3，6/6」与 C/D/E「5/6」）；C2 `CONTINUOUS_TASKS.md` run E「== 初值 ≠ v4 combo G3 期望」；C3 `PROJECT_STATE.md` run E 同句；C4 run D「开头 `1400000014000000...`」；C5 run C「开头 `35000000...` vs v4 `1b000000...`」。5 条旧片段均实存，全部落点；保留其余原文与 CRLF/LF 原样。
- **docs/312 VERIFIED / CONFLICT 0（STATIC / ARTIFACT AUDIT ONLY / EMULATOR ONLY / v7.30 / 真机 NOT TESTED）**：`bridge_v5_combo_core.bin` 468 B / SHA `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f` 反汇编证实 `+0x2c..+0x34` 每次进入 combo 桥无条件 `[0x1b000240]+=1`、`+0x68..+0x78` geometry-zero 条件 `[0x1b000244]+=1`，四轮 B/C/D/E = 27/53/20/109 且 `0x240==0x244`；C/D/E 12 个 u32 仅前 2 词与 v4 combo G3 的 27 不同、后 10 词全同（B 与 v4 12/12 全同 `73142309…3da904`）；四轮 `dump-1b000100.bin` 均 `magic=0xdeadbeef, rc=0`、`0x120`/`0x180` 全零、画布均 dimmed 快照 `125b102f…14bcc`，排除「初值」解释；字面 SHA 比对 6/6、5/6 与 G3.5 5/6 PASS 事实不变。
- **门禁与边界**：G3 FAIL（G3.1 画布独立成立）、222 排他 / 1 有界未证达（`0x1803ba0`）、G4 BLOCKED、真机 NOT TESTED、历史 Pass 完成与否 NOT VERIFIED 均不变；DOC CORRECTION / DOC SYNC ONLY，未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片；不同步或等待在产的 docs/313/314、不修改 docs/306。唯一下一步：由总控按 docs/314 清单执行 docs/306 §2 D2 标作废，再决定是否批准 docs/305 §4 一次最小只读 `XT5_WATCH_ALL=1 --watch-pcs` 六见证 PC 观测跑计数 `0x6001a08`。

---

## v0.3.35-r32-runtime-intel — 2026-12-30（第32轮补充：docs/305/309/311，EMULATOR ONLY / STATIC ONLY / DOC SYNC ONLY）

- **新增/同步证据**：逐字节复制 `docs/internal/305_G3_RUNTIME_TIMING_EVIDENCE_2026-12-30.md`（129 行 / 16,445 B，SHA `b676855a4e459f5d6fd1f7d23e98bc88b7fd363f7f5f916daaf3330f5672951b`）、`docs/internal/309_ANAMORPHIC_CONSUMERS_2026-12-30.md`（62 行 / 13,224 B，SHA `9fd007fbe98c9731037e5778ebc9e894396b84d6df3574150b4c903aed9b4123`）、`docs/internal/311_VERIFY_COST_LOCAL_CROSSCHECK_2026-12-30.md`（72 行 / 13,302 B，SHA `a8dd62009bdee5add73052d51a58f769dbc60ad00b9fc8a5bd38c26aac60c272`）；双版 `116` 各追加 305/309/311 三条摘要行（项目版 CRLF、仓库版 LF），`docs/internal/README.md` 96→99 份；不改写旧结论；本批仅如实登记 305 既有结论，`0x1b000240` 计数器语义更正留待下一批 docs/312。
- **docs/305 VERIFIED / INFERENCE / UNTESTED（EMULATOR ONLY / HOST / v7.30 / 真机 NOT TESTED）**：既有 B/C/D/E 产物 VERIFIED 解出 combo 桥/核心调用计数器 `0x1b000240` = 27/53/20/109（`0x1b000244` 同值、`ctrl1=1`）与终止态无最终帧写回（四轮画布 SHA `125b102f…14bcc` 恢复快照）；状态行双触发（guest `--status-every` 默认 30 s `run.rs:216` / 宿主墙钟 10 s `run.rs:251,647-649,785-855`）非指令级 trace；入口 `panel_snapshot(...,true)` 每次覆盖前帧，**不能证明此前从未完成过一次 Pass**（NOT VERIFIED）；最小只读 `XT5_WATCH_ALL=1 --watch-pcs` 六见证 PC 方案待总控批准（判据 `count(0x6001a08)>0` 曾完成 / `==0` 从未完成），不推荐 `--watch-writes`/`--trace`；本轮未启动新 G3 完整重跑，G3 仍 FAIL。
- **docs/309 VERIFIED / CONFLICT 0 / UNTESTED（STATIC ONLY / v7.30 / 真机 NOT TESTED）**：≤`0x400 B` 有界静态判定 `0x3ad89d0` 24 B 模式索引上游分派与 `0x37806b0` 几何表六处 `ldrh` 消费者；与 AF 阈值 `0x10ba1` 仅共享通用 helper `0x17bac60`→`0x17ba9c0`，属 helper 级间接交集、非实质路径相交；**有界未进入 HDMI/LCDC 监看缩放，维持「无反挤压锚点」并终止该分支**；未平移外部地址、不输出补丁地址。
- **docs/311 VERIFIED（静态）/ INFERENCE（对照排除强）/ UNTESTED（DOC/INTEL ONLY / EMULATOR ONLY / 外部项目不可平移）**：本机源码 `board/mod.rs:396-454,4667-4696` 与 `gicv3.rs:903-904` 确有 PR #1942 所述 `Settled::new` + `g.gic.save()` `serde_json::to_value` 每指令深比较机制，但本机 release exe（默认 `verify=0`）、既有脚本未设 `FUJIMOD_VERIFY_SETTLED`、日志 0 settled 报错 ⇒ **本轮 G3 host CPU 饱和与 PR #1942 机制「不同构」**；PR 文本 ~10k 分配/指令、98.6% CPU 与 cherry-pick `c4e943c35` 未复现，不值得为后续重跑调整该 env。
- **门禁与边界**：EMULATOR ONLY / STATIC ONLY / DOC SYNC ONLY；G3 FAIL、222 排他 / 1 未证达、G4 BLOCKED、真机 NOT TESTED、外部项目不可平移；未跑模拟器、未触真机/真实 SD/固件 DAT 原件/刷写路径、未生成图片。唯一下一步：请总控决定是否批准一次受控的最小只读观测跑（docs/305 §5 六见证 PC 方案）；不批准则以 docs/305 既有产物结论结案，不得盲跑、不得宣称 G3 PASS。不同步或等待在产的 docs/310/312/313。

---

## v0.3.34-r32-static-intel-round — 2026-12-30（第32轮：docs/306–308，STATIC / DOC SYNC ONLY）

- **新增/同步证据**：逐字节复制 `docs/internal/306_FFBOOT_DYNAMIC_WRITERS_2026-12-30.md`（47 行 / 13,196 B，SHA `af533bdc0c3eb4a4a03af45d684359cad4725da4fc5280a40ac1f4d545111c70`）、`docs/internal/307_FUJIFILM_TRACKING_2026-12-30.md`（126 行 / 23,515 B，SHA `8ab2af897fe5202b1537107f2eff252cd5aed26fd0733c3627248d8f0056d661`）、`docs/internal/308_ANAMORPHIC_LOCAL_ANCHOR_2026-12-30.md`（73 行 / 10,467 B，SHA `333cae6e8e5794ee426cddfcadef14ea4552b986b4cb465ae16ea794de62ee27`）至仓库（均 UTF-8 无 BOM / LF、与项目版逐字节一致）；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 306/307/308 三条证据摘要行（项目版 CRLF、仓库版 LF，不改写旧结论）；`docs/internal/README.md` 93→96 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」同步。
- **docs/306 VERIFIED / UNTESTED**：承接 docs/303 §唯一下一步，D1 `0x1801414/18`→`0x17edca0`→`0x4ceb8`→`0x4cd20` 将 `0x1800f80` 写入 `[0x81000+0x178]`（注册边 VERIFIED，非调用边）、D3 `R2=[0x296a7e0]=[回调入参 x0]`（结构传递 VERIFIED）、D4 `0x55e44`→`0x40754` 分配链、D5 `0x442a0` 对象构造、D6 `[0x98dd8]` 与 D7 `[0x2749c50]` 动态索引/邻槽读写 VERIFIED；D2 全镜像 161 条 `+0x178` LDR 后继 ≤`0x400 B` 的 `BLR/BR` 0 命中、`0x1800f80` 直接 `BL/B` 0，调用边与 `x0` 运行值 UNTESTED；B/C 与 R2 均不能收敛到排他 `0x1fdd3/4`，CONFLICT 0，维持 222 排他 / 1 有界未证达（`0x1803ba0`）、`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、G4 BLOCKED。
- **docs/307 VERIFIED / INFERENCE / UNTESTED**：openfugaku-tools 窗口内 6 项实质新增（N1 PR #1941 main 合并、N2 build-744c01989 prerelease、N3 PR #1943 X-T5 SD-boot parked cores、N4 PR #1918 XP5 CardHandoff/LCDC backdrop 审稿阻断项、N5 PR #1942 CLI mod-attach 两处缺陷、N6 issue #1944 X-T4 ROM 指令预算双倍计数）；AF/LUT 监看窗口内负结果；`fujimodcine.com` AF Plus+ 为非窗口内新增方法论线索。外部项目地址/补丁/DAT 不可平移到 X-H2S v7.30、真机 NOT TESTED。
- **docs/308 VERIFIED / CONFLICT 0 / UNTESTED / INFERENCE**：7.30 本地 `0x37806b0`（外部 docs/274 字面候选，未平移）40 B 步长几何记录含 6240×4160 重复 7 次、0x400 B 切片 SHA `4367d029…8dbe2`，15 处精确 ADRP+ADD 代码引用独立印证 0x28 步长；`0x3aee0f8`/`0x1f3f0b0` 字节 VERIFIED/归属 UNTESTED，6 组关键词字面 ASCII 0 命中；与 AF/波形主线 VA 分离；**明确否定「已发现反挤压锚点」**，不证明反挤压倍率/标志或机内去挤压分支。
- **门禁与边界**：STATIC / DOC SYNC ONLY；G3 FAIL、222 排他 / 1 未证达、G4 BLOCKED、真机 NOT TESTED、外部项目不可平移；不输出补丁地址或真机动作、不跑模拟器、不触真机/真实 SD/固件 DAT 原件/刷写路径。唯一下一步：仅按 docs/306 §4 与 docs/308 §7 的同等 ≤`0x400 B` 有界静态口径做定点闭合（或停止几何分支），在此之前维持上述门禁与口径。

---

## v0.3.42-r31-g3-grid-progress-triage — 2026-12-30（第31轮：docs/304，G3 网格推进与画布恢复触发条件只读分诊）

- **新增/同步证据**：逐字节复制 `docs/internal/304_G3_GRID_PROGRESS_TRIAGE_2026-12-30.md`（81 行 / 13,595 B，UTF-8 无 BOM / LF）至仓库；双版 `116` 各追加 1 行；`docs/internal/README.md` 92→93 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md` 同步。
- **VERIFIED-RUN + VERIFIED**：B/C/D/E 四轮 `hist_sum/56` 精确等于 `cut_row*1062+cut_x+1`，cut 百分比 57.71%/46.81%/79.13%/20.19% 与 guest 秒数非单调；`sample_wave_grid` 每次调用清零、`wave_render_rgba` 入口先恢复快照，scratch 非全量值为单次未完成 Pass 相位现场；完成需一次完整 Pass + 合成写回（0.037–0.053 guest s 静态下界，INFERENCE）。
- **门禁**：G3 仍 FAIL、真机 NOT TESTED；未解强约束为四轮 CPU0 指令量远超单次 Pass 却无一次最终帧写回；取得运行期调用/写回时序证据前不得盲跑、不得宣称 PASS、严禁外推真机或 SD 写路径。

---

## v0.3.41-r30-ffboot-caller-trace — 2026-12-30（第30轮第二批：docs/303，FFBOOT 全镜像四入口逐跳回溯与 R2/B/C 不可判定证明）

- **新增/同步证据**：逐字节复制 `docs/internal/303_FFBOOT_CALLER_TRACE_2026-12-30.md`（52 行 / 12,668 B，UTF-8 无 BOM / LF）至仓库（与项目版字节级一致）；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 docs/303 对应 1 条证据行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 91→92 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」同步提交哈希与唯一下一步。
- **VERIFIED 有界**：以完整 stock RAM 镜像 `ffboot.bin`（98,672,640 B / `0x5e1a000`，SHA `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，`load_address=0`）做四入口逐跳 ≤`0x400 B` 回溯（CONFLICT 0）：H1 `0x1801414/18` 物化回调 `0x1800f80` 并写注册结构 `[sp+0x40]`（回调注册点非调用点），`0x1800eec` 为其唯一直接 BL 调用者且全 FFBOOT 无直接调用方；H2 `0x17edca0 bl #0x4ceb8`→H2b/H2c `0x4cd20` 构造描述符 `+0x178=0x1800f80`（E1 路径），H2d `0x442a0` 窗内无回调 `blr`，H3/H4 非投放路径；`[0x28f59e8]` 全镜像 256 条 ADRP 命中 33 条 64 位 LDR / 0 STR / 0 qword / 0 17 B ASCII 格式串；`0x1800f80` 直接 BL/B 0、字面量 0、161 条 `LDR Xt,[Xn,#0x178]` 后继 ≤`0x280 B` 的 `BLR/BR` 0 命中。
- **UNTESTED / INFERENCE / 门禁**：`[0x28f59e8]` 动态写者、`0x2f24940` 间接触发者、`0x1800f80` 实际调用边与入参 `x0`、`R2=[0x296a7e0]` 均 UNTESTED（有界 0 命中 ≠ 不存在）；`B∈[0,0x7dffff]`、`C∈[1,0x20]`（守卫 `1<=C<=0x20`、`(B+C) mod 2^32<=0x7e0000`）同时含 `0x1fdd3/4` 与大量排他解 ⇒ `B`/`C` 与 `R2` 静态排他**不可判定（UNTESTED）**；维持 222 排他 / 1 有界未证达（`0x1803ba0`）无变化、`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、G3 FAIL、G4 BLOCKED、P=P2 与 AF 归属 INFERENCE；不输出补丁地址或真机动作、不进 G2/G3/G4、不触真机/真实 SD/原件或刷写路径，真机 X-H2S NOT TESTED；STATIC ONLY / v7.30。唯一下一步（静态线，若需闭合）：针对 `[0x28f59e8]` 动态写者与 `0x2f24940` 间接触发者、描述符 `[desc+0x178]` 调用点与 `x0`、`0x55e44`/`0x442a0` 分配链及 `0x98dd8`/`0x2749c50` 槽做同等 ≤`0x400 B` 定点有界取证；G3 主线保持 docs/301 §6 只读 host 侧 run E vs B/C/D scratch cut 对照。

---

## v0.3.40-r30-g3-run-e-isolation — 2026-12-30（第30轮：docs/301，G3 隔离 run E 监护与 FAIL 归因）

- **新增/同步证据**：逐字节复制 `docs/internal/301_G3_RUN_E_ISOLATION_2026-12-30.md`（82 行 / 10,052 B，UTF-8 无 BOM / LF）至仓库（与项目版字节级一致）；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 docs/301 对应 1 条证据行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 90→91 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」同步提交哈希与唯一下一步。
- **VERIFIED-RUN / VERIFIED**：隔离 run E `run_20261230_105218_9484`（PID `12448`、`exit=0`、`elapsed_s=651.4`、`stop_reason="guest-time-limit"`、`wall_seconds=636.7117031`、**79.5889628875 host s/guest s**，较 run D 268.5941500576701 加速 3.37×，优于 run C 101.0354，墙钟余约 83.3 s）；G3 仍 FAIL——G3.1 `dump-6100000.bin` SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` == run B/C/D dimmed 恢复快照 ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`（差 11365/298422 px、`first_diff_byte=776028`），G3.5 `dump-1b000240.bin` SHA `34f650cb5bab9e88af802d24b1a416c46ffbe9f7785b6ae29bf5f16b4d37f582`（`6d0000006d000000…` 初值）≠ v4 combo G3 期望；G3.2/3/4 PASS、G3.5 5/6 PASS；面板区裁剪 SHA `137b6d09…f8129` == `dump-63aefa4.bin[16:]` 快照 payload；scratch `hist_sum=3,373,944/16,711,632`=20.19%（cut row 56/x=776，host_parity 增量 L1=0）。
- **UNTESTED / INFERENCE / 口径**：网格进度与 guest 秒数非单调脱钩的具体机制 UNTESTED/待定位（run D 2.601 s 曾到 79.13%、row 222/x=382）；FAIL 新根因不是 wall 预算不足也不是已知 2.66× 吞吐退化复发，隔离与扩大墙钟预算均不足以解决 G3.1；维持 G3 FAIL、G4 BLOCKED、P=P2 与 AF 归属 INFERENCE；不写真机可用/可刷、不给补丁地址或真机动作，真机 X-H2S NOT TESTED；EMULATOR ONLY / STATIC ONLY / v7.30。唯一下一步：只读 host 侧对比 run E 与 run B/C/D 的 scratch cut 与 `sample_wave_grid` 推进/画布恢复触发条件，算出完成全网格 `hist_sum=16,711,632` 所需 guest 时间后再决定是否做单次受控重跑，不得盲跑。

---

## v0.3.39-r29-external-stream-bound — 2026-12-30（第29轮：docs/302，完整 stock RAM 镜像与四流之外外部流有界来源核查）

- **新增/同步证据**：逐字节复制 `docs/internal/302_EXTERNAL_STREAM_BOUND_2026-12-30.md`（73 行 / 11,461 B，SHA `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32` 为源 FFBOOT 镜像 SHA，文档源文件 UTF-8 无 BOM / LF）至仓库（与项目版字节级一致）；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 docs/302 对应 1 条证据行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 89→90 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」同步提交哈希与唯一下一步。
- **VERIFIED 有界**：v7.30 catalog `FWUP0027-730catalog.DAT` 仅 4 个 method4 流、原四流外无第 5 流；但发现完整 stock RAM 镜像 `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`（98,672,640 B / `0x5e1a000`，SHA `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，`load_address=0`，文件偏移==VA，`0x1705344` 字 `60164079` = `0x79401660`），与 F12_OS/APP/LAZY/PARAM 四流逐字节相等，可建 VA 基址；≤`0x400 B` 有界窗内 `0x2749c48/50/58`、`0x28f59e8`、`0x98dd8` 落盘全零，五目标 8 B qword / 4 B word32 字面量 0 / 0，`0x28f59e8` 33 条 64 位 LDR / 0 STR、17 B ASCII 格式串 0 命中，`0x4ceb8` 窗 `0x1801414/18` 物化与直接 BL 3 处，CONFLICT 0。
- **UNTESTED / INFERENCE / 门禁**：`0x4cd20..0x4ceb8` 为运行态动态分配链（`0x55e44`/`0x442a0` 分配并回写描述符），回调 `0x1800f80` 入参 `x0` 与 `R2=[0x296a7e0]` 无静态可证值；`B`/`C` 与 `R2` 均未收敛（NOT VERIFIED / UNTESTED，CONFLICT 0），`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE；维持 222 排他 / 1 有界未证达（`0x1803ba0`）、G3 FAIL、G4 BLOCKED、P=P2 与 AF 归属 INFERENCE；不输出补丁地址或真机动作、不进 G2/G3/G4、不触真机/真实 SD/原件或刷写路径，真机 X-H2S NOT TESTED；STATIC ONLY / v7.30。

---

## v0.3.38-r28-descriptor-fnptr — 2026-12-30（第28轮：docs/299–300，描述符链 `+0x8` 写者与 `[0x28f59e8]`/`0x17edca0` 回调分派有界交叉取证）

- **新增/同步证据**：逐字节复制 `docs/internal/299_DESCRIPTOR_FNPTR_WRITERS_2026-12-30.md`（156 行 / 23,532 B）与 `docs/internal/300_RUNTIME_SOURCE_CROSS_BOUND_2026-12-30.md`（65 行 / 11,376 B）至仓库（UTF-8 无 BOM / LF，与项目版字节级一致）；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 docs/299–300 对应 2 条证据行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 87→89 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」同步提交哈希与唯一下一步。
- **VERIFIED 有界**：APP `0x3adaf18` 15 节点 ×`0x18` B 静态链 `[0x3adaf18,0x3adb080)` 节点 `+0x8` VA=`0x3adaf20+i*0x18`（i=0..14），精确页仅 `0x3ada000`/`0x3adb000`（排除 mod-2MiB 别名）；四流精确页 ADRP 命中仅 APP 63 条（OS/LAZY/PARAM 均 0），精确 `ADRP+ADD` 仅 `0x33f7c68`→`0x3adaf18` 只读登记 1 处、0 条物化 `+0x8` VA；8 B qword 14 条全为链自身 `+0x10` 下一节点链接，精确 `ADR` 1 条落 `node[6]+0xe` 数据样区；链内直接 disp MEM 0、反向 store 驱动 0、节点 `+0x8` 写者 0（OS/APP/LAZY/PARAM 均 0），7 处初筛假阳性定点复核排除；15 个落盘 `+0x8` 全为 APP 代码指针，与 `0x32a0b70`/`0x33f4e14` 的 `w1` 路径无静态连接；不可覆盖为 `0x1803b64`（四流 qword `0x1803b64` 与 ADRP `#0x1803b000` 均 0）。
- **VERIFIED 有界（docs/300）**：`[0x28f59e8]` 精确页 `0x28f5000` + mod-2MiB 别名 7 页 334 条 ADRP 窗内 8 B qword / 4 B word32 字面量 0、33 条访问全为 64 位 LDR（OS 1 / APP 32）、0 STR / 0 指针物化、同页 70 条静态 STR 0 命中 `T`、17 B ASCII `10位十六进制,4位十六进制,\0` 格式串 0 命中；`0x17edb98` 对 `id=0x5e` 计算槽 `0x2749c48`（`+8=0x2749c50` 回调指针、`+0x10=0x2749c58` 标志），该槽、分派表 `0x25c9678` 与导入目标 `0x4ceb8` 均不在四流地址范围，四流字面量 0 且 527 条 ADRP 后继窗 0 物化/0 LDR/STR；四流对 `0x4ceb8` 直接 BL 共 3 处（均 OS，`0x17edca0` 为 `w0=0x5e`、`x1=sp+0x40`），`0x1800f80` 注册结构 `[sp+0x40]=0x1800f80`、`[sp+0x48]=0x25516d0`。
- **UNTESTED / INFERENCE / 门禁（docs/300）**：`B`/`C` 仅守卫 `1<=C<=0x20`、`B+C<=0x7e0000`，既含 `0x1fdd3/4` 可达解也含排他解，不可静态约束/排他/证达，具体运行时值 UNTESTED；`0x4ceb8` 回call 与 `x0`、`R2=[0x296a7e0]` 均无静态可证值 UNTESTED（首 qword 作 `x0` 则 `R2=0` 属 INFERENCE/UNTESTED）；CONFLICT 0。
- **UNTESTED / INFERENCE / 门禁**：有界 0 命中 ≠ 不存在，BSS 运行期值与 `0x3a730b4` 所在数据样区 UNTESTED；docs/286 共享表/键 = NO 仍成立、CONFLICT 0，`P=P2` 与 AF 归属 INFERENCE，两份文档均维持 222 排他 / 1 有界未证达（`0x1803ba0`）、`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、G3 FAIL、G4 BLOCKED；不输出补丁地址、不进 G2/G3/G4、不触真机/真实 SD/刷写路径，真机 X-H2S NOT TESTED；STATIC ONLY / v7.30。


---

## v0.3.37-r27-registry-reverse — 2026-12-30（第27轮：docs/298，`0x2f24928` 直接调用链与 `0x1800f80`→`0x4ceb8` 注册反向有界静态取证）

- **新增/同步证据**：逐字节复制 `docs/internal/298_REGISTRY_REVERSE_BOUND_2026-12-30.md`（86 行 / 12,577 B）至仓库（UTF-8 无 BOM / LF，与项目版字节级一致）；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 docs/298 对应 1 条证据行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 86→87 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」同步提交哈希与唯一下一步。
- **VERIFIED 有界**：四流对 `{0x2f24928,0x2f24940,0x1800f80,0x1800ff4}` 精确扫描合计 2 命中（ADR/qword/word32 均 0）——APP `0x2f2cdf0 bl #0x2f24928` 为 `0x2f24928` 唯一直接 BL（`0x2f24928` 为函数入口、`0x2f24940` 为函数内第 4 条指令），`0x2f2c260` 有 28 个直接 BL 调用者、间接函数指针注册 0；OS `0x1801414`/`0x1801418` ADRP+ADD 唯一物化 `0x1800f80`（直接 BL 0）；`B`/`C` 仅来自运行时字符串 `[0x28f59e8]`（四流 33 处 64 位 LDR、0 STR、0 qword）经 `0x2f08f3c`→`0x2f0df94` 解析并仅守卫 `1<=C<=0x20`、`(B+C) mod 2^32<=0x7e0000`；`[0x296a7e0]` 唯一静态 STR `0x1800ff4` 复制 `[x20]`，非静态表/常量初始化；四流 qword `0x1803b64` 与 `ADRP #0x1803b000` 均 0。
- **UNTESTED / INFERENCE / 门禁**：`B`/`C` 具体运行时值与写者 `0x2f24940` 触发者 UNTESTED（守卫上界含 `0x1fdd3/4` 亦含排他解，静态不可排他亦不可证达）；`0x1800f80` 一跳注册链 `0x1801434 bl #0x17edb98`→`0x17edca0 w0=0x5e` 交四流外导入目标 `0x4ceb8`，其回call 与 `x0` 及 `[0x296a7e0]` 运行时值 UNTESTED（「`x0` 恰为 `0x25516d0`」属 INFERENCE/UNTESTED）；对「经 `R1`/`R2` 静态构造 `0x1803b64`」假设 CONFLICT；维持 222 排他 / 1 有界未证达（`0x1803ba0`）、`0x1fdd3/4` 写入与持久化/菜单归属 NOT VERIFIED、业务命名 INFERENCE、G4 BLOCKED、G3 FAIL、P=P2 与 AF 归属 INFERENCE；不输出补丁地址、不进 G2/G3/G4、不触真机/真实 SD/刷写路径，真机 X-H2S NOT TESTED；STATIC ONLY / v7.30。


---

## v0.3.36-r26-os-indirect-calls — 2026-12-30（第26轮：docs/296–297，OS 间接边界与 `0x2f24d18` 实参写者链有界静态核查）

- **新增/同步证据**：逐字节复制 `docs/internal/296_2F24D18_ARG_WRITERS_2026-12-30.md`（63 行 / 9,335 B）与 `docs/internal/297_OS_INDIRECT_CALLS_BOUND_2026-12-30.md`（126 行 / 13,168 B）至仓库（UTF-8 无 BOM / LF，与项目版字节级一致）；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 296–297 两条证据行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 84→86 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」同步提交哈希与唯一下一步。
- **VERIFIED 有界**：docs/296 四槽 `B/C/R1/R2` 四流 qword/word 字面量 0、APP 计算基址 `0x29e3100` 7 条访问；`B`/`C` 唯一静态写者 `0x2f249e0`/`0x2f249e4` 守卫 `1<=C<=0x20`、`(B+C) mod 2^32<=0x7e0000`，`R1=[0x25516e8]` 唯一静态 STR `0x1802124` 调用者 `0x2d0f0cc` 传 `0x31b8680`→`0x31b7f50` ≠ `0x1803b64`（VERIFIED / CONFLICT 对指向 `0x1803b64` 假设），`0x1803ba0` 的 `x0` 收敛为 `B+k (0<=k<C)`；docs/297 `0x17b516c blr x0` 一跳目标为 APP `0x3adaf18` 15×`0x18` B 静态描述符链节点 `+0x8` 静态函数指针（`w0==0` 可达 7 个，首个 `0x33f7bb0` 仅传整数 `w0=#0x74,w1=0` 至 OS `0x185b230`），非登记表 `+0x8` 占用整数、非有界证据支持的运行时回调（OS 精确 ADRP 页 `0x3ada000` 0、四流 qword `0x3adaf18` 0、APP 精确 `ADRP+ADD` 仅 `0x33f7c64` 只读登记 1 处）；核心区 41 条 `str` 无经该链回写 `[0x3adaf18]` 或节点 `+0x8`；`0x17b5540` getter `mov x20,x1` + `str x0,[x20]` 仅复制登记表 `+0x10` 指针，不涉及 `+0xc` 与 `w1`；无 `+0xc`→`w1`（`0x32a0b70`/`0x33f4e14`）传播，docs/286 NO 仍成立、CONFLICT 0。
- **UNTESTED / INFERENCE / 门禁**：docs/296 `B`/`C` 运行时输入与写者 `0x2f24940` 触发者、`R2=[0x296a7e0]` 写者 `0x1800ff4` 的 `[x20]` 来源均 UNTESTED，上界含 `0x1fdd3/4` 亦含排他解 ⇒ 静态无法排他/证达、维持 222 排他 / 1 有界未证达与 G4 BLOCKED；docs/297 `0x17b5540` 输出槽 `x20`（`x1`）来源四流 0 直接 BL/ADR/精确物化命中 → UNTESTED；动态运行时经未覆盖路径改写节点 `+0x8` 仍 UNTESTED（有界 0 命中 ≠ 不存在）；`P=P2` 与 AF 归属继续 INFERENCE，维持 222 排他 / 1 有界未证达与 G4 BLOCKED，G3 FAIL；不输出补丁地址、不进 G2/G3/G4、不触真机/真实 SD/刷写路径，真机 X-H2S NOT TESTED；STATIC ONLY / v7.30。


---

## v0.3.35-r25-os-bss-closure — 2026-12-30（第25轮：docs/295 两份，OS BSS 注册表闭包与 `0x1803b64` 间接注册链有界取证）

- **新增/同步证据**：逐字节复制 `docs/internal/295_OS_BSS_REGISTRY_CLOSURE_2026-12-30.md`（114 行 / 15,839 B）与 `docs/internal/295_INDIRECT_REGISTRY_1803B64_2026-12-30.md`（91 行 / 11,210 B）至仓库（UTF-8 无 BOM / LF，与项目版字节级一致）；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 295 两份两条证据行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 82→84 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`「最新回合」同步提交哈希与唯一下一步。
- **VERIFIED 有界**：295 OS BSS 登记表 `0x28ad9e0` 精确 21 条 ADRP 引用（OS 15 ADRP+ADD + 6 直接 `[x,#0x9e0]`、APP 0），核心区 `[0x17b50fc,0x17b5820)` 23 条表内 MEM，**无经 `+0x10` 指针回写 `[0x3adaf18]`**、**无 `+0xc` 传播到 `0x4c90d08`/`0x4a5cce8` 的 `w1`**，docs/286 共享表/键 = NO 仍成立、CONFLICT 0；295 间接注册链四流 8B qword / 精确 ADRP 页 `0x1803b000` / 精确 ADR 均 0，111 邻域 ≤0x400 B 窗无间接构造，**新发现 APP 两处直接 BL `#0x1803b64`**（`0x2d56c30` 排他 `B=0xa3,C=1`，`0x2f24d18` 实参 OS BSS `[0x29e3584]`/`[0x29e3588]` 有界未证达）。
- **UNTESTED / INFERENCE / 门禁**：`0x17b516c blr x0` 间接析构目标、`0x17b5540` 的 `x20` 来源、二跳以上传播、`0x2f24d18` 运行时 BSS 值与三邻域 BLR 目标均 UNTESTED（有界 0 命中 ≠ 不存在）；`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED，维持 222 排他 / 1 有界未证达，兄弟 `0x1803aec` 唯一调用者 `0x162b508` CONFLICT 假设维持；`P=P2` 与 AF/「照片 LUT 两槽选择」归属 INFERENCE；G3 FAIL、G4 BLOCKED、AF 冻结，真机 X-H2S NOT TESTED；STATIC ONLY / v7.30，不输出补丁地址、不进 G2/G3/G4、不触真机/真实 SD/刷写路径。

---

## v0.3.34-r24-t3-lazy-lut-bound — 2026-12-30（第24轮：docs/292–294，T3 LAZY/PARAM/OS 入口边界与 LUT 14→1 有界收敛）

- **新增/同步证据**：逐字节复制 `docs/internal/292_T3_LAZY_OS_BOUNDARY_2026-12-30.md`（124 行 / 14,947 B）、`docs/internal/293_LUT_14_ENTRIES_BOUND_2026-12-30.md`（96 行 / 17,536 B）、`docs/internal/294_LUT_1803BA0_SOURCE_BOUND_2026-12-30.md`（120 行 / 17,608 B）至仓库（UTF-8 无 BOM / LF，与项目版字节级一致）；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 292–294 四条证据行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 79→82 份；`STATUS.md` 与 `docs/02-progress.md` 同步，项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md` 记录提交哈希与唯一下一步。
- **VERIFIED 有界**：docs/292 LAZY/PARAM 22,131,168 B 三页 ADRP 0、6 qword 字面量 0；OS `0x185d974` 入口 ≤0x400 B 与直调 `0x17b52ac` ≤0x200 B 对 `[0x3adaf18]` 0 store，仅登记指针到 OS BSS 表 `0x28ad9e0`，docs/286 NO 未推翻、CONFLICT 0；docs/293 223 入口中 222 处静态排他 `0x1fdd3/4`（13 处表值 ∈ `[0x0074f05d,0x0075da60]` 与加数上界收敛），仅 `0x1803ba0` UNTESTED；docs/294 `0x1803b64` 入口 `x0={u32 base,u32 count,u8 *src}` VERIFIED、OS 全像 0 处 `bl/b #0x1803b64`。
- **UNTESTED / INFERENCE / 门禁**：APP BSS `[0x3af2000,0x4ff7000)` 落盘无字节、OS BSS 表 `0x28ad9e0` 后续读者回写、12 处邻域 `blr` 运行时目标均 UNTESTED；`0x1803ba0` 仅可证 `C!=0`、`((B+C) mod 2^32)<=0x7e0000`，存在排他解也存在含两 id 的解 ⇒ 无法收敛排他；`0x1fdd3/4` 运行时写入与持久化/菜单归属 NOT VERIFIED、`P=P2` 与 AF/「照片 LUT 两槽选择」归属 INFERENCE；G3 FAIL、G4 BLOCKED、AF 冻结，真机 X-H2S NOT TESTED；不输出补丁地址、不进 G2/G3/G4、不触真机/真实 SD/刷写路径。

---

## v0.3.33-r23-t3-writer-lut-bound — 2026-12-30（第22轮第三批增补：docs/290–291，T3 索引写者闭包与动态 id 上界回溯）

- **新增/同步证据**：补同步 `docs/internal/290_T3_INDEX_WRITER_CLOSURE_2026-12-30.md`（84 行 / 14,532 B）与 `docs/internal/291_LUT_DYNAMIC_ID_UPPER_BOUND_2026-12-30.md`（109 行 / 16,398 B，SHA256 `7f21e8904cbc3da7639b4fdf8e66b6aa2c79f97f627a848e07529f9dea636862`），均 UTF-8 无 BOM/LF、与项目版字节级一致；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各再追加 290/291 两条证据行（项目版 CRLF、仓库版 LF）；`docs/internal/README.md` 77→79 份；`STATUS.md`、`docs/02-progress.md` 与项目侧 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md` 同步。
- **VERIFIED 有界**：docs/290 `0x4c90d08` 精确 3 写者值域 `{0,1}`（不可能 >2）、`0x4a5cce8` 有界 0 写者、docs/286 共享表/键 = NO 未推翻、CONFLICT 0；docs/291 223 处动态 `add/sub` id 入口中 209 处静态区间下界 `>0x1fdd4`、223 窗内 `0x001fdd3/4` 字面量 0 命中、CONFLICT 0。
- **UNTESTED / INFERENCE / 门禁**：`0x4a5cce8` BSS 运行期未加载切片写入 UNTESTED（「全局绝不可能 >2」未证）；docs/291 14 处有界未证达（E/F 组），`0x1fdd3/4` 运行时写入与持久化仍 **NOT VERIFIED**，G4 维持 **BLOCKED**；`P=P2` 与 AF/LUT 菜单归属继续 INFERENCE；STATIC ONLY / v7.30，真机 X-H2S NOT TESTED，不输出补丁地址、不进 G2/G3/G4、不触真机/刷写路径。

---

## v0.3.32-r22-upstream-viewer-dynamic — 2026-12-30

- **新增/同步证据**：`docs/internal/284`–`289` 六份（FujiMod 上游 GitHub 对照、官方 `--actions` 语义与探针/查看器增量设计、T3 目录表交集、LUT 缓存写者检索、上游 GUI 前端范围、动态风景实时波形通路）逐字节同步至 `docs/internal/`（71→77 份）；新增 `tools/viewer/` 仅文本源码（`fuji_shell.html` 1108 行、`server.py` 464 行含 `/fuji`、`/classic`、`/dynamic`、`/api/actions-controls` 与 `RUN_LOCK=RLock` 死锁修复，以及简短 `README.md`），不含 assets/dynamic 帧/runs/golden/JSON/TOML/模拟器二进制；双版 `116_EVIDENCE_LEDGER_2026-12-23.md` 各追加 284–289 六条证据行；`STATUS.md`、`docs/02-progress.md` 同步。
- **VERIFIED / CITED**：`docs/284`/`288` 上游 `openfugaku/openfugaku-tools` 身份、CLI/controls.json 同源强证据与 GUI 前端源码公开均 CITED（远端逐字节 SHA、Releases 资产、GUI 二进制下载未取得）；`docs/285` 官方 `--actions` schema/7.30 键名映射 VERIFIED、查看器蛇形 id CONFLICT；`docs/286` T3 共享表/键 = NO 有界 VERIFIED 并派生订正 docs/278 §4；`docs/287` `0x17baba4` 756 调用窗无 `0x1fdd3/4` 复合量有界 VERIFIED；`docs/289` 官方 `picture`/`FUJIMOD_WAVEFORM=1` 源码 VERIFIED + 24 帧 HOST ALGORITHM PREVIEW。
- **INFERENCE / UNTESTED / 门禁**：`P=P2` 与 AF/LUT 菜单归属继续 INFERENCE，`0x1fdd3/4` 写入/持久化 NOT VERIFIED；真按键探针、上游 GUI 构建、动态 `picture` 冒烟均未执行（宿主门槛未达），真机 X-H2S NOT TESTED；`/fuji` 是 WEB MOCKUP、`/dynamic` 是 HOST ALGORITHM PREVIEW，禁止当官方 GUI、G3 PASS、模拟器帧或真机证据；不平移外部项目地址/补丁，不改证据结论，不进 G2/G3/G4 或真机/刷写路径。

---

## v0.3.31-r22-evidence-276-283 — 2026-12-30（第22轮第二批：外部跟踪、SD 启动本地协议核对、静态锚点与接受判据，docs/276–283）

- **新增/同步证据**：同步 [`docs/internal/276_FUJIFILM_GITHUB_TRACKING_2026-12-30.md`](docs/internal/276_FUJIFILM_GITHUB_TRACKING_2026-12-30.md)（137 行）、[`docs/internal/277_SD_BOOT_PROTOCOL_LOCAL_CHECK_2026-12-30.md`](docs/internal/277_SD_BOOT_PROTOCOL_LOCAL_CHECK_2026-12-30.md)（88 行）、[`docs/internal/278_TABLE_DISPATCHER_STATIC_2026-12-30.md`](docs/internal/278_TABLE_DISPATCHER_STATIC_2026-12-30.md)（72 行）、[`docs/internal/279_PHOTO_LUT_FILMSIM_ANCHORS_STATIC_2026-12-30.md`](docs/internal/279_PHOTO_LUT_FILMSIM_ANCHORS_STATIC_2026-12-30.md)（128 行）、[`docs/internal/280_52MB_ACCEPTANCE_FALSIFIABLE_CRITERIA_2026-12-30.md`](docs/internal/280_52MB_ACCEPTANCE_FALSIFIABLE_CRITERIA_2026-12-30.md)（64 行）、[`docs/internal/281_LUT_MONITOR_ANCHOR_CROSSCHECK_2026-12-30.md`](docs/internal/281_LUT_MONITOR_ANCHOR_CROSSCHECK_2026-12-30.md)（283 行）、[`docs/internal/282_FOCUS_SPEED_STABILIZER_ANCHORS_2026-12-30.md`](docs/internal/282_FOCUS_SPEED_STABILIZER_ANCHORS_2026-12-30.md)（89 行）、[`docs/internal/283_PHOTO_LUT_SLOT_PERSISTENCE_STATIC_2026-12-30.md`](docs/internal/283_PHOTO_LUT_SLOT_PERSISTENCE_STATIC_2026-12-30.md)（112 行），均 UTF-8 无 BOM/LF；项目版与仓库版 `116_EVIDENCE_LEDGER_2026-12-23.md` 按原顺序各追加 8 条 276–283 证据行并去重一致（项目 CRLF、仓库 LF，均 UTF-8 无 BOM）；`docs/internal/README.md` 63→71 份（不含 README）；`STATUS.md`/`docs/02-progress.md` 同步；仓库版 268 第 70 行订正核对已在、未重复/覆盖。
- **VERIFIED / CITED（本地只读字节 + 外部一手，STATIC/DOC ONLY / v7.30）**：docs/277 `ffboot.bin` 150,999,492 B = `0x90011C4`、SHA `ec5d7436…09b3d5`，协议项 12 合规 / 2 不确定 / 0 不合规，`@0x1fa10` 长度与 `@0x1fa18` CRC-32 `0x397a673f`、10 段 64 KiB 零 run 与 marble 请求逐项相等、距 1 GiB 上界余量 922,742,332 B；#13 `@0x9002000` 越 EOF 3,644 B、#14 同机型真机接受仍不确定，**本地字段自洽不得写成真机可启动/可刷**。docs/279 订正 `0x1f3eaa8`/count=4/`0x169b750` 在 OS stream_00 非 APP、4×`0xb640` 结构与 APP setter `0x31796d0` 编码 VERIFIED；docs/281 27 锚点 21 VERIFIED（显示路径 + movie 3D LUT 共享 `0x169b750` 调用编码）、2 CONFLICT（A21 `0x3180244`、A27 `0x318e338`）、4 UNTESTED（A13/A19/A20/A26）；docs/283 `0x1fdd3/0x1fdd4` 经 OS `0x17ba9c0` 字节缓存 GET 与派生槽字节喂 `0x169b750` VERIFIED。docs/276 外部 5 簇增量 CITED 禁平移，官方仍 7.31/2026-11-10。
- **INFERENCE / UNTESTED（STATIC ONLY / 真机 NOT TESTED）**：docs/278 `0x32a0b70` 统一索引 41 项并行表覆盖 T1/T2、`k=w19*w26+w27` 运行期键值与 T3 归属 INFERENCE，有界窗口未见同时索引 T1/T2/T3 的单一派发器，P=P2 与 AF 补丁冻结不变；docs/280 L1–L5 + 条件门禁可证伪判据与 #13 O-A/O-B/O-C，§2 仅文本授权探针方案（前置授权/备份回滚、只读观测、PASS/FAIL/INCONCLUSIVE），无补丁字节/刷写命令；docs/282 17 窗口有界负结果（与 9 AF 目标 0 直接引用，0≠不存在），无固件注入入口、唯一步纯 host 数值原型；docs/283 两槽 id 持久化/菜单归属 NOT VERIFIED（INFERENCE）、自定义 LUT 加载有界未见。**G3 仍 FAIL、G1/G2/G3 FAIL/G4 BLOCKED 无变化，真机 X-H2S NOT TESTED；docs/284 与查看器 `/fuji` 外壳留下一批。**

---
## v0.3.30-r22-static-crosscheck — 2026-12-30（G3 吞吐源码成因、外部 RE/功能借鉴与 AF P 父上下文，docs/272–275）

- **新增/同步证据**：同步 [`docs/internal/272_G3_THROUGHPUT_SOURCE_STATIC_2026-12-30.md`](docs/internal/272_G3_THROUGHPUT_SOURCE_STATIC_2026-12-30.md)（86 行）、[`docs/internal/273_ARREBOL_RE_AF_CROSSCHECK_2026-12-30.md`](docs/internal/273_ARREBOL_RE_AF_CROSSCHECK_2026-12-30.md)（76 行）、[`docs/internal/274_EXTERNAL_FEATURE_REUSE_SCOPE_2026-12-30.md`](docs/internal/274_EXTERNAL_FEATURE_REUSE_SCOPE_2026-12-30.md)（182 行）、[`docs/internal/275_AF_P_PARENT_CONTEXTS_STATIC_2026-12-30.md`](docs/internal/275_AF_P_PARENT_CONTEXTS_STATIC_2026-12-30.md)（69 行），均 UTF-8 无 BOM/LF；257/261/263 两版标题下各追加 2 行中文勘误（不删原文）；仓库版 268 补同步 `r21-sd-protocol` 的 `docs/277 §3` 订正行；两份 `116` 追加本批 VERIFIED/CITED 关键条目（≤15 行，含真机 NOT TESTED）；`docs/internal/README.md` 59→63 份，`STATUS.md`/`docs/02-progress.md` 同步；首页门禁 DO NOT USE / L4「永不自动刷写」/「实验卡≠可用」保持不变。未跑模拟器/未触真机、真实 SD 卡、固件 DAT 原件或刷写路径。
- **VERIFIED / INFERENCE（STATIC ONLY / `EMULATOR ONLY`）**：docs/272 计时口径无缺陷；CPU 争用 INFERENCE、VEH 4 MiB/fault 与 5×128 MiB TCG 内存压力及 TB 失效放大机制 VERIFIED/触发 UNTESTED，排除日志/PNG/SD/spin/Dynarmic；三条宿主侧最小缓解候选不改 guest 语义与门禁。docs/273 12 条 VERIFIED 编码/局部流 + 1 条 CONFLICT（外部 `+0x149a0`→`+0x169a0`），Fix1 `0x3448360 e0 00 00 54` NOP 后落 `0x3448364` 绕过失效路径、外部旧 caveat 证伪、业务归属 INFERENCE/UNTESTED，`0x14000007` 禁用，外部 SD RAM 小补丁路线零可平移。
- **CITED / VERIFIED / UNTESTED（STATIC ONLY / v7.30 / 真机 NOT TESTED）**：docs/274 9 项功能外部借鉴矩阵 CITED/禁平移，反挤压官方无内建且无公开 RE 锚点，订正外部 `0x1d1dd88` 为 X-T5 旧锚点、7.30 候选 `0x1f3eaa8`/count=4/chokepoint `0x169b750`，PLAN ONLY；docs/275 7 个父入口 BL=0/B=0/qword=1 分属 7 父函数与 T1/T2/T3 三不交簇，三路独立触发路径、有界窗口未发现单一分派器（UNTESTED），P=P2 仍 INFERENCE、AF 补丁冻结；旧「静态三选一」作废→三个独立 caller，P3 笔误→`0x480c1d0`。**G3 仍 FAIL、AF 补丁冻结、真机 X-H2S NOT TESTED；唯一下一步 ≤`0x400 B` 有界回溯表驱动派发器 + 隔离 run E 前置采样。**

---

## v0.3.29-g3-checker-and-run-e-gate — 2026-12-30（只读 G3 准出校验器 + 隔离窗口 6 次采样未启动 run E，docs/269）

- **新增证据与工具**：同步 [`docs/internal/269_G3_ISOLATED_RUN_E_2026-12-30.md`](docs/internal/269_G3_ISOLATED_RUN_E_2026-12-30.md)（44 行）与只读离线校验器 [`tools/check_g3_pass.py`](tools/check_g3_pass.py)（359 行，21 项，`python tools/check_g3_pass.py <run_dir>`，PASS=0/FAIL=1；`tools/README.md` 增用法行），两份 `116` 追加对应证据行，`docs/internal/README.md` 57→59 份，`STATUS.md`/`docs/02-progress.md`/`README.md` 同步。纯只读宿主采样与离线校验；未启动模拟器/CPU 重负载、未改门禁脚本或 core/patch/bridge 字节、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径。
- **VERIFIED（HOST 采样 + 条件决策）**：08:58:51–09:04:12 CST 间隔 60 s 共 6 次 `Win32_Processor.LoadPercentage` = **76/57/25/56/74/49%**，6 次 `fujimod-emulator.exe` 均无；最大连续 ≤40% 计数仅 1，未达「连续 3 次 ≤40%」隔离条件，**严格未启动 run E**（无 `run_g3_v5core_e.sh`/目录、无新 dump/RESULT/SHA/吞吐/cut、无悬挂进程）。既有基线仍为 run D `RESULT=FAIL`（`wall-clock-limit`、268.5941500576701 host s/guest s、G3.1 `125b102f…14bcc` ≠ golden `1758d7ab…dc694`、G3.5 5/6、cut row 222/x=382、`hist_sum=13224232`）。
- **只读校验器回归**：`check_g3_pass.py` 仅读取 run 目录 RESULT.md/stdout.log/timing.txt/dump-*.bin，按 docs/268 §3.4/docs/266 §6.1 精确值核对 G3.1–G3.5 与吞吐；run B/C/D 回归全 FAIL、无待确认 SHA；`EMULATOR ONLY`，PASS 不等于 G4 真机证据。**G3 仍 FAIL；真机 X-H2S NOT TESTED。**

---

## v0.3.28-gap-audit — 2026-12-30（「SD 卡注入固件」差距审计，docs/268，离线只读）

- **新增文档**：同步 [`docs/internal/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md`](docs/internal/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md)（192 行，只读差距审计/综述，**不追加 116**），两份 `116` 追加核心审计结论行，`docs/internal/README.md` 56→57 份，`STATUS.md`/`docs/02-progress.md`/`README.md` 同步并修正首页过时「docs/268（进行中，未同步本批）」指针。未跑模拟器、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径。
- **核心口径**：前任「唯一可交付版本/可交付」（docs/214:10、217:19,44、219:32）仅对应 G1/G2 自检 + 模拟器 `boot --camera … --patch …` 运行时等价字节注入（附卡内不存在的 1,193,688 B 合成画布 seed），**不是** SD 启动 patched ffboot；当前只能称「**离线研究用 combo 实验卡 + G3 FAIL + AF 未证 + 真机未测**」，不构成可刷机包。v5 core 7,086 B `1681869f…c402`、v5 桥 `f0dcd7fe…500f`、补丁 `69052f04…e732`、V5.1..V5.10 静态门全 PASS，但 v5 G3 run B/C/D 全 FAIL；`card_out_r2` 标 SUPERSEDED；SD 启动接受/回滚、loader/CRC/watchdog、AF 效果与 G4 真机全部未测。§3.4 给出 G3.1–G3.5 精确准出数值口径。

---

## v0.3.27-af-state-alias-static — 2026-12-30（AF 目标字别名写者/常量作者/事件 `0x17de` 有界静态核对，docs/263）

- **新增证据**：同步 [`docs/internal/263_AF_STATE_ALIAS_WRITERS_STATIC_2026-12-30.md`](docs/internal/263_AF_STATE_ALIAS_WRITERS_STATIC_2026-12-30.md)（67 行），两份 `116` 追加对应证据行，`docs/internal/README.md` 56 份计数更新与 3 行入口表之一，`STATUS.md`/`docs/02-progress.md`/`README.md` 同步。`STATIC ONLY` / X-H2S v7.30 / 真机 NOT TESTED；未跑模拟器、未补丁/打包、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径。
- **VERIFIED（有界静态负结果）**：方向 A `0x344e734..0x344fc8c` 四分支体 83 条 store 与一级被调对 `T=P+0x169a0` 派生 store 0 命中（写 2 归 Q+0：`0x344e9b0`、`0x344af18`、`0x344c158`）；方向 B 1,328 个常量作者候选 0 命中；方向 C 事件 `0x17de`（`0x3447280..0x344729c` SHA `8f983632…47f3`）→ OS `0x17eecb8..0x17eed7c` 未见回写 P 字段（OS 接收原语 `0x4ff80` 在切片外），全 OS/APP `ADRP+ADD` 指向 P+0x169a0 绝对候选 0 命中。**有界 0 命中 ≠ 无写者**（无全局 CFG、未追二级/三级被调、Q/R 跨消息别名、LAZY/PARAM/DMA/运行期回调）。
- **P 选择收敛**：P=`u64[ctx+0x3468]` 来自事件 `0x17d1` 的 x2，静态三选一（P1=`0x4bb7e08`、P2=`0x4929be8`、P3=`0x47f5830`），**P=P2（`0x4940588`）仍 INFERENCE**；唯一下一步有界核对 `0x345aeec` 三处调用点 `0x32e0e70`/`0x3327a9c`/`0x33f6250` 的上级触发条件，判定运行时哪一路被选中。AF 归属未证、无补丁/无刷写建议、真机 NOT TESTED。

---

## v0.3.26-external-fix1-crosscheck — 2026-12-30（外部 12-29 Fix1 极性 / Fix2 否定结论与本地 v7.30 静态交叉核对，STATIC ONLY）

- **新增证据**：同步 [`docs/internal/267_EXTERNAL_FIX1_POLARITY_CROSSCHECK_2026-12-30.md`](docs/internal/267_EXTERNAL_FIX1_POLARITY_CROSSCHECK_2026-12-30.md)（122 行），两份 `116` 追加对应证据行，`docs/internal/README.md` 55→56 份，`STATUS.md`/`docs/02-progress.md` 同步。纯只读 host 静态字节 + Capstone 反汇编（APP `86c8c9f0…764f`、OS `a32a90b7…06c16`）；假设补丁 SHA 仅在 RAM 复算，未写盘、未运行模拟器/CPU 重负载、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径。
- **VERIFIED（字节/反汇编/SHA）**：本地 APP `0x3448350..0x344837c` SHA `283b24402197c6ea27c4070b200329c5705d92135cfdb8f635511d9a9ab5d7aa`，`0x3448360 e0 00 00 54` = `b.eq #0x344837c`，NOP `0xd503201f` 内存替换后 APP SHA `9a356f3842bde54499ca171071b8a4648bee862415bf48837bfc987689e92f4e` 与外部一致；`b.eq` 落入侧须连过 `[ctx+0x3408]==0`、`u32[P+4]∈{0,7}`、`s16[Q+0x1c]>1`（或 defocus 分支）才进 `0x34483a8..0x34483f0` 5 点 `2`/`0x800` 写入，fall-through `0x3448364` 仅增 hold-counter，方向与 HEAD `patches.json`「NOP=CONSERVA 测量」一致、与旧 `FIX_SPEC_730.md` 矛盾，语义极性仍 INFERENCE / UNTESTED，`0x14000007` 禁用。
- **Fix2 禁用与粒度订正**：五处 `#0x8ca0=36000` 全在 **OS stream_00**（`0x17021fc`/`0x1702394`/`0x17024a0`/`0x17024c0`/`0x1702888`，非 APP stream_01），伴 `0x7482296b asr#46` 模 36000 与 `levelsens` @`0x1c2f4c0`，属 `360.00°` 电子水平角，**禁止应用**；本地 `0x4940588` 四值消费 `cmp w0,#2/#3/#5/#4` 与外部二值简化有粒度差异，外部 `+0x149a0` 为笔误应 `+0x169a0`。**AF 效果/极性/归属/写者/真机 UNTESTED**；外部 Unicorn 7.30 pixel-identical 仅 CITED boot-safety、不建模 AF。

---

## v0.3.25-short-mid-long-roadmap — 2026-12-30（短期 / 中期 / 长期三层路线图整理，PLAN ONLY）

- **新增文档**：同步 [`docs/internal/266_SHORT_MID_LONG_TERM_ROADMAP_2026-12-30.md`](docs/internal/266_SHORT_MID_LONG_TERM_ROADMAP_2026-12-30.md)（226 行），`docs/internal/README.md` 54→55 份，`STATUS.md`/`docs/02-progress.md` 同步。**计划文档不追加 `116_EVIDENCE_LEDGER_2026-12-23.md`**；纯只读整理，未跑模拟器/未触真机/原件/刷写路径。
- **内容**：整合历史 docs/100/120/122 与当前 250–267，含 §1 短期 S1–S3（G3 run E 隔离条件、AF `0x4940588` 写者方向 A/B/C、每轮证据分级与同步）、§2 中期 M1–M4、§3 长期 L1–L5、§4 历史目标作废对照、§5 三层唯一下一步、§6 卡点→计划项→准出/转向决策表（卡点 1 G3、卡点 2 AF、卡点 3 SD 启动链路、卡点 4 G4 真机）。G3 仍 FAIL、AF 归属/写者未证、Fix2 禁止应用、G4 真机 BLOCKED；卡点 3/4 属外部条件门禁不排入自动执行；不得把静态/模拟器/`CITED` 写成真机可用或安全可刷。

---

## v0.3.24-fujifilm-tracking-1230 — 2026-12-30（Fujifilm 12-29→12-30 增量跟踪，离线只读）

- **新增证据**：同步 [`docs/internal/265_FUJIFILM_TRACKING_2026-12-30.md`](docs/internal/265_FUJIFILM_TRACKING_2026-12-30.md)（75 行），两份 `116` 追加对应证据行，`docs/internal/README.md` 53→54 份，`STATUS.md`/`docs/02-progress.md` 同步。纯离线只读检索（08:51–08:53 +08:00）；未启动模拟器、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径。
- **5 条实质新增（2 个既有仓库）**：[`arrebolmedia/xh2s-cine-mod`](https://github.com/arrebolmedia/xh2s-cine-mod) HEAD `991dd91ce08d5f95e9ea1bf78f513ea847676ee2` + `b1020dff…` 将 Fix1 极性反转为「NOP=CONSERVA 测量」并否決 Fix2「36→32 ms」（`36000` = `levelsens` `360.00°` 电子水平角）；`be26656ccbdc36aafee3044357af22252c175de9` openfugaku/Unicorn 7.30 stock 与 +Fix1 截图 pixel-identical、8 frames nonblack、无崩溃，但模拟器不建模 AF；`38843a8b26425dd617283da30155de4dc21654c3` 放弃闭源 `FUJIMOD.BIN` 改开放 `sd-boot-v1-startup --ram-patches` 手工 recipe，`.DAT` 启动不验 SD 卡交付；`SaltyFish0309/OpenGateXT5` v0.4.0 400 Hz Gyroflow `.GCSV` 边车（X-T5 v4.32）；Color Chrome Video RE / 虚拟操作者防抖概念。官方 12-29/12-30 公告/固件无新增（仍 7.31 / 2026-11-10），`ocf-archive`/fujimod.com 无新增；同仓 `FIX_SPEC_730.md` 与 HEAD `mod/patches.json` 内部矛盾，**禁止依据前者应用 Fix2**。**全部外部成果对 X-H2S 真机未测 / 不可直接平移，G3 仍 FAIL，AF 归属未证。**

---

## v0.3.23-g3-throughput-diag — 2026-12-30（G3 run C→D 吞吐 2.66x 退化定位与 run E 条件评估，未启动）

- **新增证据**：同步 [`docs/internal/264_G3_THROUGHPUT_DIAG_AND_RUN_E_2026-12-30.md`](docs/internal/264_G3_THROUGHPUT_DIAG_AND_RUN_E_2026-12-30.md)（67 行），两份 `116` 追加对应证据行，`docs/internal/README.md` 52→53 份，`STATUS.md`/`docs/02-progress.md` 同步。纯只读日志/算术与宿主 CPU 采样；未启动 `fujimod-emulator.exe`/CPU 重负载、未改 core/patch/bridge/camera JSON/DUMP/G3.1 门禁字节、未触真机/真实 SD 卡/原件/刷写路径。
- **VERIFIED（日志算术 + 模拟器源码）**：`wall_seconds_per_guest_second` 定义在 `emu-src/crates/emulator/src/board/run_report.rs:139`（非分析脚本）：C `468.5013613 / 4.637 = 101.03544561138668` → D `698.6133843 / 2.601 = 268.5941500576701` host s/guest s（**2.6584x**）。`first_frame` wall 0.9508x、`shooting_screen`（guest 1.442 s）wall 0.9732x，退化全在 guest 1.442 s 后（后段 `118.070219 → 526.135837` = 4.4561x）；guest 总指令/guest s 0.9419x、`pl022` 0.8221x、`imaging-resize` 0.6422x，属宿主侧每 guest 秒代价上升；墙钟截断只解释进度不足（C 46.81% / D 79.13%，G3.1 `125b102f…` ≠ golden `1758d7ab…`），不解释速率比。基线 patch/core/bridge/camera/env/DUMP 一致、`7/9` dump SHA 一致、脚本仅 3 处替换。
- **条件决策与边界**：CPU 08:49:07 `90%`、08:51:59 `11%`，`fujimod-emulator.exe=0`；第 1 次 >40% 且同宿主 08:31–08:36 曾 68/39/58% 震荡，**未启动 run E**，无新 dump/无悬挂进程。宿主争用归因为 INFERENCE，隔离恢复 ~101 与 `--seconds` 非线性为 UNTESTED。**G3 仍 FAIL；`EMULATOR ONLY`；真机 X-H2S NOT TESTED。** 唯一下一步：连续核验 CPU ≤40% 且无模拟器进程后仅以 `OUT` 为差异执行隔离 run E，核对吞吐与 G3.1/G3.5；不得盲跑或宣称 G3 PASS。

---

## v0.3.22-g3-host-load-readiness — 2026-12-30（G3 宿主负载就绪评估，未启动 run E）

- **新增证据**：同步 [`docs/internal/262_G3_ENV_READINESS_OR_RUN_E_2026-12-30.md`](docs/internal/262_G3_ENV_READINESS_OR_RUN_E_2026-12-30.md)（47 行 / 6,683 B），两份 `116` 追加 262 的 3 行证据表（项目版共 509 行 CRLF，仓库版 LF），`docs/internal/README.md` 51→52 份，`STATUS.md`/`docs/02-progress.md` 同步。纯离线宿主采样与文档同步；未启动模拟器/CPU 重负载、未改 core/patch/bridge/camera JSON/DUMP/G3.1 门禁字节、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径。
- **VERIFIED（HOST 采样 + 条件决策）**：G5400 2 核/4 逻辑宿主三次 CPU 采样 08:31 `68%`、08:33:57 `39%`、08:36:02 `58%`（均值约 55%，DSH NEXT 多进程/dwm/Intel 服务/msedge/火绒 HipsDaemon，非本项目；`fujimod-emulator.exe` 0）。因第 3 次 `58% > 40%` 阈值，**未启动 run E**，避免再次污染吞吐（run C 101.04 vs run D 268.5942 host s/guest s，2.66x）；无新 dump/RESULT/SHA/吞吐/cut。
- **既有 G3 基线（VERIFIED-RUN / `EMULATOR ONLY`，真机 NOT TESTED）**：`run_g3_v5core_d` `RESULT=FAIL`（`wall-clock-limit`、`elapsed_s=729`、`guest_seconds=2.601`、`268.5941500576701` host s/guest s；G3.1 dimmed 快照 `125b102f…14bcc` ≠ C pass1 golden `1758d7ab…dc694`；G3.5 5/6；cut row 222/x=382、`hist_sum=13224232` vs host `16711632`）。**G3 仍 FAIL**；唯一下一步：隔离宿主 CPU 争用并连续核验 ≤40% 且无模拟器进程后，仅以 `OUT` 为差异执行完整预算 run E（`timeout 780`、`--seconds 8 --wall-seconds 720`，`tools/analyze_v5_g3.py run_g3_v5core_e`）；若吞吐仍 >~101 host s/guest s 先定位退化来源。

---

## v0.3.21-af-event17e6-downstream-static — 2026-12-30（事件 `0x17e6` 下游 `P+0x169a0` 指针消费有界静态追踪，STATIC ONLY）

- **新增证据**：同步 [`docs/internal/261_AF_GATE_EVENT17E6_DOWNSTREAM_STATIC_2026-12-30.md`](docs/internal/261_AF_GATE_EVENT17E6_DOWNSTREAM_STATIC_2026-12-30.md)（132 行），两份 `116` 追加 261 的 4 行证据表，`docs/internal/README.md` 50→51 份。只读字节与 Capstone 反汇编（v7.30 APP SHA `86c8c9f0…764f`）；未改固件/DAT、未运行模拟器、未触真机/真实 SD 卡/刷写路径。
- **VERIFIED（静态字节/反汇编）+ INFERENCE（P=P2）**：精确事件 `0x17e6` 全 APP/OS/LAZY 仅 `0x34498d8`（发射）与 `0x3448ab0`（分派）2 处。`[sp,#0x58]` 窗口 `0x3447abc..0x3447ebc`（0x400 B，SHA `9ad09fbe…`）仅 2 处写、0 处直接 reload、0 处以 reload 为 store 基址；`0x3447ae0` 按地址传 `0x34498b0`，发送/接收链 `0x34498b0..0x34498e4`（`78bd53f8…`）、`0x344958c..0x34495ec`（`65f43564…`）及 OS/APP 段仅搬运指针值。消费者 `0x344e734`：`0x344e760 740240f9 ldr x20,[x19]`（`x20=payload+8=P+0x169a0`）→ `0x344e764 800240b9 ldr w0,[x20]` → `cmp w0,#2/#3/#5/#4`（`0x344e768/0x344e770/0x344e778/0x344e780`，SHA `42bdc75c…e816`），与 Fix1 `cmp w1,#2`、caller2 `cmp w0,#4` 同字，为四值状态消费端。
- **有界负结果与边界**：`0x344e734..0x344fc8c`（0x1558 B，SHA `9fd3c7ad…`）1366 条指令/147 条 store 以 `x20=T` 符号追踪 0 条派生写，6 个一参被调 0 条；对 `0x4940588` 间接写 **0 命中**；假阳性排除 `0x344e9ac mov w0,#2` + `0x344e9b0 str w0,[x21]`（写常量 2 到 Q 而非目标，SHA `af70ae7f…`）及 `0x344eee54/0x344eee7c` 写 3/4 到 `0x4d307b4`。**0 命中≠无写者**（无全局 CFG、未追二级被调/运行期回调/Q/R 跨消息别名/PARAM）；docs/259 §6 唯一下一步已按界穷尽且为负结果，替代方向 A/B/C 见 docs/261 §6。**AF 归属未证、真机 NOT TESTED**。

---

## v0.3.20-fujifilm-tracking-20261229 — 2026-12-29（Fujifilm 破解网络情报增量跟踪，离线只读）

- **新增证据**：同步 [`docs/internal/260_FUJIFILM_TRACKING_2026-12-29.md`](docs/internal/260_FUJIFILM_TRACKING_2026-12-29.md)，两份 `116` 追加 4 条外部情报表行，`docs/internal/README.md` 49→50 份，`STATUS.md`/`docs/02-progress.md` 同步。纯离线只读检索；未启动模拟器、未触真机/真实 SD 卡/固件 DAT 原件/刷写路径。
- **4 条实质性新增（均标「真机未测 / 不可直接平移」）**：① [`SaltyFish0309/OpenGateXT5`](https://github.com/SaltyFish0309/OpenGateXT5) + [`v0.3.0`](https://github.com/SaltyFish0309/OpenGateXT5/releases/tag/v0.3.0)（created 12-25、pushed 12-28、updated 12-29，PUBLIC REPO，X-T5 Ver.4.32 RAM-only 3:2 Open Gate + Touch-AF 修复，SD Boot v1 源自 `justjake/fujimod`，GPL-3.0、2 star；仅方法学间接相关，不跟进产物）；② [`ocf-archive/fujifilm-x-h2s-firmware-tools`](https://github.com/ocf-archive/fujifilm-x-h2s-firmware-tools)（原 `iampaulc`，created 12-01、pushed 12-02、updated 12-21，X-H2S v7.49 Ghidra 12.2 工具，1 star、无 license，第三方称不可安装到相机，与 7.30 无直接可用成果）；③ [Fuji Rumors 2026-12-14](https://www.fujirumors.com/fujifilm-warns-against-modified-firmware-permanent-damage-possible/) 转载 Fujifilm 官方修改固件警告（永久损坏、保修失效），属风险/门禁背景；④ [`openfugaku/openfugaku-tools#1526`](https://github.com/openfugaku/openfugaku-tools/issues/1526)（X-E5 1.12 SD boot + RAM patch 真机确认自述，弱相关）。
- **去重与边界**：已核对 docs/244、fujimod.com/bodies/x-h2s/（静态 9/9、Emulator 4/15、Camera 4/5、FujiMod 2/82，AUTOFOCUS 等 `Not run`）、FujiMod 0.3.1（12-19）及官方下载页；未覆盖 Reddit/X/Discord/中文论坛逐帖与官网原始公告 URL。外部机型地址、外部未验证补丁与卡文件不得用于 X-H2S；G3 仍 FAIL（模拟器），AF 归属未证，真机未测。

## v0.3.19-af-gate-writers-static — 2026-12-29（Fix1 门控全局字 `0x4940588` 写者有界静态追踪，STATIC ONLY）

- **新增证据**：同步 [`docs/internal/259_AF_GATE_FIELD_WRITERS_STATIC_2026-12-29.md`](docs/internal/259_AF_GATE_FIELD_WRITERS_STATIC_2026-12-29.md)（80 行），两份 `116` 追加 3 行证据表，`docs/internal/README.md` 48→49 份。只读 host 静态字节 + Capstone 5.0.7（v7.30 APP 切片 SHA `86c8c9f0…764f`）；未改固件/DAT、未生成补丁或卡、未运行模拟器、未触真机或真实 SD 卡。
- **VERIFIED（有界静态字节/反汇编）**：Pass A 835 ADRP 起点（页 `0x4920000..0x4940000`，≤1500、前向 ≤`0x140` B）+ Pass B 11 个 `ldr x?,[?,#0x3468]` 起点（≤`0x200` B、结构种子上限 1200）+ Pass C 44 条 `str w` disp 候选（前驱 ≤`0x60` B），约 11 万条解码窗口、无全局 CFG；精确目标 `0x4940588` 命中 1 条且为 LOAD `0x3327828 00c86db9 ldr w0,[x0,#0x2dc8]`（base `0x493d7c0`，后 `cmp w0,#4`），**直接 str 写者 0 条、索引 store 候选 0 条**；Pass C 11 条仅 disp 数值巧合，链复核排除。
- **新发现与边界**：P 派生精确地址形成并 spill（非字段写入）`0x3447aa8..0x3447af4` SHA `437c9c5263b77e59ca4d22e8520ed39e4787c86119d8ba16002e2ff86d44a286`，`0x3447ab0 ldr x0,[x20,#0x3468]`（ctx `0x4b13620`）→ `+0x16,lsl#12` → `+0x9a0` 得 `P+0x169a0` → `0x3447abc str x0,[sp,#0x58]`（切片 SHA `96583762…fe8`）；经 `0x3447ae0/0x3447aec bl 0x34498b0` 进入事件 `0x17e6`（`0x34498d8`），callee SHA `78bd53f8…` 仅复制指针值；7 处 P 派生访问全为读，`0x3447aa0 cmp w0,#2` 比较 `bl 0x34470d8` 返回值而非目标字。**0 写者 ≠ 无写者**；2/4 是否属 AF/追焦状态机未证实；唯一下一步有界追事件 `0x17e6` / `0x34498b0→0x344958c` 下游指针消费。**STATIC ONLY / v7.30；real X-H2S NOT TESTED**。

---

## v0.3.18-af-fix1-gate-field-static — 2026-12-29（AF Fix1 `P+0x169a0` 门控字段静态收窄，STATIC ONLY）

- **新增证据**：同步 [`docs/internal/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md`](docs/internal/257_AF_FIX1_GATE_FIELD_STATIC_2026-12-29.md)，`docs/internal/116` 追加 6 行证据表，`docs/internal/README.md` 47→48 份。纯只读 host 静态字节/反汇编（v7.30 APP base `0x2CCA000`）；未改固件/DAT、未生成补丁或卡、未运行模拟器、未触真机或真实 SD 卡。
- **VERIFIED（静态字节/反汇编）**：Fix1 门控 `0x344835c cmp w1,#2; 0x3448360 b.eq 0x344837c` 读 `w1=u32[P+0x169a0]`（`P=u64[ctx+0x3468]`），三 P 候选线性追踪唯一定位 `0x4940588`（caller2）；切片 `0x3448350..0x344837c` SHA `283b24402197c6ea27c4070b200329c5705d92135cfdb8f635511d9a9ab5d7aa`。同字第二消费者（CFG 归属 caller2）`0x3327828 ldr w0,[x0,#0x2dc8]` → `cmp w0,#4` → `strb w1=1,[x20,#0xc7a]`；切片 `0x3327754..0x332783c` SHA `78001e7009a6f8c147f2362f3a7ee39797e40b85a2c071eb271cbc08004ec427`，证明该全局 u32 为多值状态/枚举而非布尔。
- **工具链与边界**：本机实测 Python 3.13.17 + Capstone 5.0.7（订正 docs/254 所记不存在的 `E:/AIWorkspace/cache/Python313/python.exe`），APP 切片 SHA `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f`。3,710,976 条线性追踪与 1,050 个 ADRP 起点前向 `0x140` B 窗口仅得 1 读 0 直接写，属有界负结果，**不能称「无写者」**；业务命名/AF 归属 INFERENCE/未证。**STATIC ONLY / v7.30；real X-H2S NOT TESTED**；唯一下一步有界追 `0x4940588` 写者（含 `0x49297c0+0x16dc8` 等价编码）。

## v0.3.17-g3-budget-extension-d-wall-limit — 2026-12-29（G3 预算扩展 D 仍撞 wall-clock-limit 与吞吐退化）

- **新增证据**：新建 [`docs/internal/258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md`](docs/internal/258_G3_BUDGET_EXTENSION_D_WALL_LIMIT_2026-12-29.md)，`docs/internal/116` 追加 6 行证据表，`docs/internal/README.md` 46→47 份。仅读既有模拟器结果并同步文档；未改固件/DAT/桥/核二进制、未生成卡镜像、未启动新模拟器/CPU 重负载、未触真机或真实 SD 卡。
- **VERIFIED-RUN（模拟器 `EMULATOR ONLY`，FAIL）**：`run_g3_v5core_d`（`run_g3_v5core_d.sh` 1,635 B、SHA `0e57fa1766d8ab28267a42a0127dc80d2f260f581e5633726b84e6f99e77e011`，仅 3 处替换：`OUT`→`_d`、`timeout 540`→`780`、`--seconds 5 --wall-seconds 480`→`--seconds 8 --wall-seconds 720`）**仍 FAIL**：`stop_reason="wall-clock-limit"`、`guest_seconds=2.601`、`wall_seconds=698.6133843`、**268.5941500576701 host s/guest s**（较 run C 101.0354 退化约 **2.66x**，guest 进度反少于 run C 4.637 s）、T0=`1798536600`、T1=`1798537329`、`EXIT=0`、`elapsed_s=729`、CPU0 PC `0x60006b0`（`lr=0x6f`、`x0=0xe9`）。G3.1 画布 FAIL（`125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` == 恢复 dimmed 快照 ≠ golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`，`first_diff_vs_golden=776028`）；G3.2 头 `[0x57415635,1062,281,0x400069]`/快照 SHA `4a595d93…8505`、G3.3 payload `137b6d09…8129`、G3.4 46,616 B 全 PASS；G3.5 5/6 PASS（`dump-1b000240.bin` SHA `a4a833d21f555f3f7a85d635173f15611c10e2bb548f65addf6cb4140eb612b4`，开头 `1400000014000000...`）；rc 字 `0x1b00104=0`/`0x1b00124=0`。scratch `hist_sum=13224232`（host `16711632`，~79.1%）、edges 前 466 B SHA `355c44337e8de50906a4ec025eb9437ac313980c702d468105c5fb8992662b14`、精确 cut = row 222（0-based）/ x=382（到 cut 与 host_parity 增量 0 差异）。
- **本机工具状态（VERIFIED / HOST OVERLAY）**：`E:/AIWorkspace/cache/tmp/wave_gui_v5/server.py`/`index.html` 默认由 5 s/480 s、timeout 540 改为 8 s/720 s、timeout 780（边界 1..60 / 10..780），重启于 `http://127.0.0.1:49773`（PID 4408，GET / 200、/api/status、400 边界验证通过）；仅本机工具状态记录，不宣称 G3 通过。**核心结论**：增加墙钟预算未解决，吞吐退化 2.66x 是主要变量（成因 INFERRED/未证）；**唯一下一步**：隔离宿主 CPU 负载后在宿主吞吐 ≤~101 host s/guest s 条件下重跑完整 ≥8 guest s 网格，或先定位吞吐退化来源（17:58 截止本轮不执行）。**G3 仍 FAIL，`EMULATOR ONLY`，真机 X-H2S NOT TESTED**。

## v0.3.16-g3-budget-extension-c-wall-limit — 2026-12-29（G3 预算扩展 C 仍撞 wall-clock-limit，订正 docs/255）

- **新增证据 / 订正（不删旧条目）**：新增 [`docs/internal/256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md`](docs/internal/256_G3_BUDGET_EXTENSION_C_WALL_LIMIT_2026-12-29.md)，[`docs/internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md`](docs/internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md) §5/§6 追加订正注记，`docs/internal/116` 追加 4 行证据表，`docs/internal/README.md` 45→46 份。仅读既有模拟器结果并同步文档；未改固件/DAT/桥/核二进制、未生成卡镜像、未运行模拟器、未触真机或真实 SD 卡。
- **VERIFIED-RUN（模拟器 `EMULATOR ONLY`，FAIL）**：`run_g3_v5core_c`（仅替换预算：`--seconds 5 --wall-seconds 480`、`timeout 540`）仍为 `stop_reason="wall-clock-limit"`、`guest_seconds=4.637`、`wall_seconds=468.5013613`、101.0354 host s/guest s、T0=`1798535860`、T1=`1798536344`、`EXIT=0`、`elapsed_s=484`、末态 CPU0 PC `0x60005e4`（`lr=0xdf`、`x0=0xff`）。G3.1 画布 FAIL（SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` ≠ golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`），G3.2/3/4 PASS、G3.5 5/6 PASS（`dump-1b000240.bin` SHA `582b21f583529e30aa24aa07ddad743a8823cc1608045d7fc5bf65a326126cd3` 开头 `35000000...` vs v4 `1b000000...`）；scratch `hist_sum=7823144`（host `16711632`）、edges 前 466 B SHA `53e2118b143fca0b3530225752d291cc8c2434e0e0fffffac2efce67806bc278`、精确截断 row 131（0-based）/ x=576、rc 字 `0x1b00104=0`/`0x1b00124=0`。
- **口径与待办**：docs/255 的「5 s/480 s 是正确最小修复」已证伪（墙钟侧不足，需按 ~101 host s/guest s 放大预算，`INFERRED`，不改二进制）；查看器 `http://127.0.0.1:49773` 默认改 `guest=8 / wall=720`（POST/外层 `timeout 780`）由另一任务执行，本轮不改查看器代码。**唯一下一步**：等待 `g31-rerunner-d` 的 run D（8 s/720 s、timeout 780）结果；**G3 仍 FAIL，`EMULATOR ONLY`，真机 X-H2S NOT TESTED**。

## v0.3.15-frame-bridge-tail-and-viewer — 2026-12-29（frame 桥尾部静态核对与本机 v5 查看器上线）

- **新增证据**：新增 [`docs/internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md`](docs/internal/255_FRAME_BRIDGE_TAIL_AND_VIEWER_2026-12-29.md)，`docs/internal/116` 追加 3 行。只读 OS v7.30 切片 + 补丁 TOML + Capstone 5.0.7；未改固件/DAT、未触真机或真实 SD 卡。
- **VERIFIED（静态字节/反汇编）**：frame 桥 `0x9001000` 在 `rc==0` 后 `dc cvac` 刷 `0x6100000..0x62236d8`、`dsb ish`，再以 `x1=0x6100000`、`w2=0x1098`、`w3=1`、`w4=0`、`w5=0`、`w6=0x426`、`w7=0x119` 调 OS `0x18a2fd4`；后者置 `[x0+0x30]+0x8c=1` 并把画布作为源交给 `0x18b0ea4`，**不写画布**，排除「core 返回后由提交函数恢复快照」。`0x18a2fd4` 仅 1 处字面量引用 OS `0x1f94010`；下游业务语义 INFERENCE/UNTESTED。
- **VERIFIED（本机 HTTP/源码，HOST OVERLAY / EMULATOR ONLY）**：交互查看器 `E:/AIWorkspace/cache/tmp/wave_gui_v5/` 启动于 `http://127.0.0.1:49773`（`GET /` 200，19,921 B），默认修正为 `guest=5 / wall=480`（`timeout 540`），避免复现 3 s 截断；模拟器互斥守卫 409 生效。系统 Python 3.13 `os.execve` 到 bundled 3.12 崩溃 `0xC0000005`，直接用 bundled Python 3.12 启动正常。
- **G3.1 根因另案**：`g31-diag` 逐字节证明 3 s `guest-time-limit` 在末次 core 57.67% 处截断（二进制无缺陷）；子智能体 `g31-rerunner` 正以 5 s/480 s 在独立目录 `run_g3_v5core_c` 重跑，结果未出前 G3 仍为 FAIL。**真机 X-H2S NOT TESTED，不得声称可刷。**

## v0.3.14-af-state-path-static-verify — 2026-12-29（AF/追焦 `0x3328500` 状态路径静态复核，STATIC ONLY）

- **新增证据 / 订正**：新增 [`docs/internal/254_AF_FIX1_STATE_PATH_STATIC_VERIFY_2026-12-29.md`](docs/internal/254_AF_FIX1_STATE_PATH_STATIC_VERIFY_2026-12-29.md)，`docs/internal/116` 追加 5 行证据表。仅只读原始字节 + Capstone 5.0.7 CFG/有界线性反汇编（v7.30 APP base `0x2CCA000`）；未运行模拟器、未改固件/DAT、未触真机或真实 SD 卡。
- **VERIFIED（静态字节 + CFG + bounded linear）**：`0x3328500` callees 仅 OS `0x185bd9c` 与条件 `0x185c890`，APP/OS/LAZY/PARAM 全段 `bl 0x3328500` 0 命中、无指针/文字池引用 ⇒ **无静态可见调用者、非 AF 状态转移边**，订正 docs/248/249 的「父函数调用打印状态」。索引勘误：硬件表 `0x3787090+b0*8` 锚点 P1[17]/[21]/[27]=`0x32c0b38`/`0x32c0c6c`/`0x32c10c0`、P2[18]/[22]=`0x32c2da0`/`0x32c2e84`；前导 2 个零 qword 使从首有效指针计为 16/20/26、17/21，旧 14/18/24、15/19 口径差 2 不得混用。
- **VERIFIED（静态字节 + 反汇编）**：caller1 `0x32e0a5c` 以 `u8[0x4c136cc]` 两处 `cmp w0,#2`（`0x32e0bec`/`0x32e0cf4`）门控事件 `0x17d1` 发射（3 直接 BL 前均 `w27[27]=6`）；caller2 `0x33275b8` 2 直接 BL 前均 `w27[32]=3`；两者均不写 w19/w27 表、不调 dispatcher。w19 写者 CFG 集中在 `0x32a6b8c`(row27 19 处)/`0x32a7468`(row32 15 处) 两个 switch，写后 `bl 0x32a0b70`(w0=0x1b/0x20) 忽略返回。目标五 handler 最小可达 `(w19,w27)`：`(6,3)`/`(8,4)`/`(11,13)`/`(5,4)`/`(8,3)`；continuation `-b1` 取值 row27 `{0,9,10}`、row32 `{0,1,5,7}` 无法产生大 w27。741 处 dispatcher 调用点 ±0x40 窗口 0 处直接 `cmp w0,#2`，状态码 2 仅向上传播；真正状态影响来自 w27 写回与 continuation。
- **下一步**：AF 主线仅保持静态证据跟进，无补丁/模拟器/真机动作；波形主线继续 G3.1 根因最小修复与验证。**无 AF 改善证据，动态/实机行为 untested，7.31 与外部机型地址不可平移**。

## v0.3.13-wave-core-v5-g3-emulator — 2026-12-29（wave_core v5 双桥同步与 G3 模拟器验证，G3.1 FAIL）

- **新增证据 / 订正**：新增 [`docs/internal/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md`](docs/internal/253_WAVE_CORE_V5_G3_EMULATOR_VALIDATION_2026-12-29.md)，`docs/internal/116` 追加 5 行证据表；同步订正后的 [`docs/internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md`](docs/internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md) §3（快照头地址 `0x63AEEFA4`、双桥同步第 4 项）。静态 + 模拟器运行；未改固件/DAT、未触真机或真实 SD 卡。
- **VERIFIED（静态字节/反汇编）**：frame 桥 `0x9001000`（452 B）偏移 `0x101`（`0x9001101`）`0xE1→0xF5`（`10e182d2`→`10f582d2`），与 combo 桥 `0x9000000` 偏移 `0x15D` 同步；frame 桥 SHA `020f3121…`→`4944ecb2…`，新补丁 SHA `69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732`（4,807,786 B）。快照头 `need=179177` u32 = 716,708 B = `0xAEF24` ⇒ `0x63AEEFA4`（旧 `0x630AF024` 差 640 B），16 B 头 + 46,600 B payload = 46,616 B（`0xB618`）。`tools/verify_v5_static.py` V5.10 新增双桥校验，V5.1..V5.10 全 PASS。
- **VERIFIED（模拟器运行，`EMULATOR ONLY`）**：`run_g3_v5core_b`（T0=1798534641、EXIT=0、T1=1798534869、228 s、`guest-time-limit`）；`tools/analyze_v5_g3.py` 修复行跨距 bug 后 G3.2 头 `['0x57415635','0x426','0x119','0x400069']` @`0x63aefa4`、G3.3 payload SHA `137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129`、G3.4 46,616 B、G3.5 六侧 dump 全等于 v4 combo G3 均 PASS。
- **FAIL（模拟器运行）**：G3.1 画布 `dump-6100000.bin` SHA `125b102fbf9129355c2145847cc1e6cc60c9cf1961be6dfdd48b3cfdcaa14bcc` ≠ C pass1 golden `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`；面板外 0 px 异于 seed、面板逐字节等于快照 payload（无琥珀边框/绿波形墨迹/F-Log2C 标签），rc word `0x6800000+4`=0。**G3 整体未通过，不得标 PASS**；根因由 `g31-diag` 另案诊断，本版不作根因断言、不声称真机可用。
- **下一步**：完成 `g31-diag` 根因后最小修复并由子代理重跑 G3；真机显示/format/control 字/MMIO 读安全性/启动回滚全部 `未测`。

## v0.3.12-wave-core-v5-fixed-backdrop — 2026-12-29（wave_core v5 固定底图幂等 AArch64 核心与桥静态绑定）

- **新增证据**：新增 [`docs/internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md`](docs/internal/252_WAVE_CORE_V5_FIXED_BACKDROP_AARCH64_2026-12-29.md)，`docs/internal/116` 追加 5 行证据表。独立新目录 `E:/AIWorkspace/cache/tmp/wave_core_v5/` 落地 docs/251 C 方案；host 编译 + 静态字节/反汇编 + host overlay 逐字节对照；无新模拟器运行、无卡镜像、无固件/DAT 改动、无真机或真实 SD 卡操作。
- **VERIFIED（host overlay 逐字节）**：持久画布连续 30 遍逐字节等于 docs/251 C pass1 golden（SHA `1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694`）；scratch 尾部 4 u32 头 `[magic=0x57415635,w,h,config]` + `ow*oh*4` B 面板快照（46,600 B，总 190,831 u32 ≤ 桥 816,678 u32），无全局/静态可变状态；采样前恢复快照是关键顺序（初版采样后恢复造成 2361 px 偏差，已修）。
- **VERIFIED（静态）**：`wave_core.bin` 7086 B ≤ 7114（余 28 B，SHA `1681869fdcf18375fd38457301ab00014999bf9e1e48743c3100afba6d5ec402`）；1682 条指令全解码、0 FP/SIMD/reloc/undef；`wave_render_rgba` `O=0x17a8` ⇒ 卡布局入口 `0x60017a8`。v5 桥变体 468 B（SHA `f0dcd7fea3d68a2b2ce47da65f5175e1ef97c8b73c3150ca6b4889c215d0050f`）相对 v4 桥仅 1 字节不同（偏移 `0x15D` `0xE1→0xF5`）；`tools/verify_v5_static.py` V5.1..V5.9 全 PASS。
- **NOT_RUN**：模拟器 G3、卡镜像、真机显示/format/control 字/MMIO 读安全性、启动与回滚均未测；最小改动清单仅文档化，不打包、不模拟、不上机。

## v0.3.11-wave-idempotent-backdrop — 2026-12-29（波形幂等/固定底图 host 对照评估）

- **新增证据**：新增 [`docs/internal/251_WAVE_IDEMPOTENT_BACKDROP_HOST_EVAL_2026-12-29.md`](docs/internal/251_WAVE_IDEMPOTENT_BACKDROP_HOST_EVAL_2026-12-29.md)，`docs/internal/116` 追加 3 行证据表。只读 host overlay 参考复算 + 既有 `EMULATOR ONLY` G3 dump 输入；无新模拟器运行、无补丁/卡、无固件/DAT 改动、无真机或真实 SD 卡操作。
- **最小常量改法已证伪（VERIFIED / host overlay）**：仅改 `BACKDROP_KEEP_Q100`/`LABEL_KEEP_Q100` 为 0（B1）或 1（B2）**不幂等**——pass1→2 漂移 2410 px/6781 B/Δ230 与 8368 px/15895 B/Δ228，约 26 次收敛；因 `signal_band=(0,h)` 把面板 `(723,182,233,50)` 纳入直方图自采样，归零仅去掉压暗而未去掉反馈。订正 docs/250 §3 的初步方向：非幂等有两个来源（累积 `dim_backdrop` + 信号自采样）。
- **固定底图成立（VERIFIED / host overlay）**：C 方案（一次性面板/标签压暗 46,600 B 快照，每帧从 seed 恢复面板并跳过再次压暗）pass1..30 SHA 全等 `1758d7ab14952d5a…`，严格 0 px/0 B 幂等；相对基线 pass1 差 3328 px/8052 B/Δ224、pass26 差 11163 px/32858 B/Δ233，面板外 pass1 差 0 px。需 46,600 B 持久快照及 core/bridge 改动，**未编译 AArch64、未进模拟器/卡、真机未测**。
- **下一步**：整理 C 方案最小 AArch64 core/bridge 改动清单并先用 host parity 校验，再考虑新模拟器 G3；AF/追焦主线仍以 `docs/249` 状态链接续。

---

## v0.3.10-g3-host-parity — 2026-12-29（G3 画布 47 像素差异归因与 host 逐字节 parity）

- **新增证据**：新增 [`docs/internal/250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md`](docs/internal/250_G3_HOST_PARITY_RENDER_PASS_RESOLUTION_2026-12-29.md)，`docs/internal/116` 追加 5 行证据表。只读 host overlay 参考复算 + 历史 `VERIFIED-RUN`/`emu` dump；无新模拟器运行、无补丁/卡、无固件/DAT 改动、无真机或真实 SD 卡操作。
- **闭合 docs/242 遗留问题**：两份 G3 patch 的 seed（1,193,688 B，SHA `04df1e3c…c8306`）、core（7114 B @`0x6000000`）、frame 桥（452 B @`0x9001000`）逐字节相同，仅桥体 468 B（combo）vs 396 B（observe）不同。用 `wave_core_v4/tools/host_parity.py` 的 `render_reference`（`config=0x400069`，1062×281，format 1）连续渲染同一 seed：**15 次 = observe dump**（SHA `9d545b00…35a8f9`）、**26 次 = combo dump**（SHA `0d8967b0…57153d`），均逐字节相等。`VERIFIED` / `host overlay`，输入为既有 `VERIFIED-RUN` / `emu`。
- **47 px 机制**：`src/lib.rs:548,575-590` 的 `dim_backdrop` 对 `(723,182,233,50)` 执行 `src*55/100`，读当前画布累积压暗逼近固定点；15 vs 26 次未完全收敛，差异 72 B 在 `bbox=(921,209)–(927,230)`（−7..+9 RGB，alpha 255）。combo 桥新增 18 条 ctrl 探针不引起像素差异；combo enter 计数 27 与 parity 26 次差 1 原因未证，不作断言。
- **工程风险（INFERRED）与下一步**：高频调用下累积非幂等会反复压暗底图，需在 host overlay 验证幂等/固定底图改法后决定是否跑新模拟器 G3；真机 control 字、format、MMIO 读安全性、显示可见性与启动/回滚仍未测。

---

## v0.3.9-af-state-transitions — 2026-12-29（AF Fix1 状态字写者、状态转移与布局因果订正）

- **口径订正（用户 2026-12-29）**：此前反复写的「不上机／禁止上机」改为「当前无真机故不执行真机步骤；后续具备指定机身与回滚条件后按 `docs/115` 独立门禁推进；**模拟器允许运行**，结果按 `EMULATOR ONLY` 标注且不等同真机」。固件/DAT 原件只读，不触碰机身刷写路径、内部固件升级或 SD 卡生产介质。v0.3.7/v0.3.8 中「不上机」措辞按本条解释，历史结论不变。
- **新增证据**：新增 [`docs/internal/249_AF_FIX1_DISPATCHER_STATE_TRANSITIONS_2026-12-29.md`](docs/internal/249_AF_FIX1_DISPATCHER_STATE_TRANSITIONS_2026-12-29.md)，同步 `docs/internal/116_EVIDENCE_LEDGER_2026-12-23.md` 追加 6 行，且在 `docs/internal/248_AF_FIX1_DISPATCHER_TABLE_LINK_2026-12-29.md` 顶部就地加订正注记（不删正文）。只读 host Capstone + 有界线性扫描，无补丁/卡、无模拟器新运行、无真机。
- **订正 `0x3328570`**：不是有语义的「行预处理 helper」，而是单条 `ret` 空操作 stub（`c0035fd6`，全 APP 唯一直接引用 `0x32a0bfc`，x30 已由调度器序言保存恢复）；状态计算从 `0x32a0c00 madd` 开始。
- **三表写者（有界线性非 CFG）**：w19 `0x4af3f38`/w27 `0x4b19068` 镜像初值全 0（BSS），步长 `0x3789bb8` 41 项只读（row27=0xf、row32=0x9）；row27 w19 19 处/w27 68 处、row32 w19 15 处/w27 22 处 `strh` 写者候选；`0x32a8020..0x32a80c0` 清零 w27 表；局部 VERIFIED 写者证实 `w0=0x1b/0x20` 是表行号。另有 `0x3328500` 状态快照读取路径。
- **状态转移反推**：row27 `idx=0x5d/0x7c/0xb2` → P1[17]/[21]/[27]、row32 `idx=0x31/0x4b` → P2[18]/[22]，5 个 handler 均写回 `w27[row]`、默认 `mov w0,#2`（提示 `2` 可能是状态机默认返回码）；实际高 w19 写者组合走 `P1[44]/P2[29]` 占位 `mov w0,#3; ret`。
- **因果订正**：v0.3.8 的「5 个父调用点 +8 精确命中 P1/P2」须按**代码布局相邻**理解——写 `w27=6/3` 后调 caller1/2 的分支块以无条件 `b` 跳出，紧随其后的 `+8` 入口是状态机 handler；不能把父调用分支等同于 handler，也不能把 `w27=6/3` 代入公式说选出 P1[17]/P2[18]。动态衔接、业务枚举与 AF 效果未证。
- **下一步**：仅静态追 `0x3328500` callee 与 caller1/2 条件，核对 `mov w0,#2` 返回码消费；随后按用户 m01671 回到波形图+对焦/追焦主线选下一份可验证产物（模拟器可运行）。

---

## v0.3.8-af-dispatcher-table — 2026-12-29（AF Fix1 41 行状态分发表与父调用链结构闭合）

- **新增证据**：新增 [`docs/internal/248_AF_FIX1_DISPATCHER_TABLE_LINK_2026-12-29.md`](docs/internal/248_AF_FIX1_DISPATCHER_TABLE_LINK_2026-12-29.md)，同步 `docs/internal/116_EVIDENCE_LEDGER_2026-12-23.md` 追加 5 行证据表。只读 host Capstone 反汇编与字节统计，未改固件/DAT、未生成补丁/卡、未运行模拟器、未触真机或真实 SD 卡。
- **调度器（host 静态 VERIFIED）**：`0x32a0b70` 是 41 行（0..40）并行表调度器，入口 `w0&0xffff` 为行索引：记录表 `x24=[0x3789c10+row*8]`、主 handler 表 `x25=[0x3789a70+row*8]`、续 handler 表 `x23=[0x3789d58+row*8]`，加三张 u16 表（`0x4af3f38`、`0x3789bb8`、`0x4b19068`）；`bl 0x3328570` 后按 `u8[x24+2*((w19*w26+w27)&0xffff)]` 查 x25，续索引 `i8[+1]>0` 查 x23，否则 `-w1` 写回 `u16[0x4b19068+row*2]`。
- **表归属闭合**：`x25[27]=0x3787090`(P1，48 槽含2前导0)、`x25[32]=0x37846a8`(P2，30 槽含2前导0)，P1/P2 从孤立指针簇升级为第 27/32 行主 handler 表；行27 `x24=0x3786e50`/`x23=0x3787210`/`w26=0xf`，行32 `x24=0x3784598`/`x23=0x3784798`/`w26=0x9`。旧 `parent_table_xrefs.txt` 索引 14/18/24、15/19 未计前导零，统一改 17/21/27、18/22。P3 `0x3a22cb8` 唯一 qword 引用 `0x3adaf10` 不在 x25 内，消费者未证。
- **5 个父调用点精确命中**：docs/247 的 caller1 `0x32c0b30/0x32c0c64/0x32c10b8` 与 caller2 `0x32c2d98/0x32c2e7c` 各 +8 为 `0x32c0b38=P1[17]`、`0x32c0c6c=P1[21]`、`0x32c10c0=P1[27]`、`0x32c2da0=P2[18]`、`0x32c2e84=P2[22]`，均为标准函数序言；41 行子表前 0x100 B 无其它命中，caller3 两父点未命中。行 27/32 记录偶数字节各含目标索引 1 次。父点与 handler 入口相邻，不写成 dispatcher 直接调用那 7 个父点。APP 对齐 BL 到 `0x32a0b70` 共 741 处（B=0），直线窗口句法候选行 27=19、行 32=15（非 CFG）。
- **证据等级 / 下一步**：仅只读 host 静态；`0x3328570` 作用、状态字写者、运行时选中哪一行/handler、业务枚举与 AF 效果均未证。下一步追 `0x3328570` 及 `u16[0x4af3f38+54]`/`u16[0x4b19068+54]`（与行32对应状态字）的写者/读者，不补丁/不打包/不模拟/不上机。

---

## v0.3.7-af-caller-cfg — 2026-12-29（AF Fix1 调用者 CFG、入口订正与父调用）

- **订正**：新增 [`docs/internal/247_AF_FIX1_CALLER_CFG_CORRECTION_AND_PARENTS_2026-12-29.md`](docs/internal/247_AF_FIX1_CALLER_CFG_CORRECTION_AND_PARENTS_2026-12-29.md)，并在 `246` 顶部及 §2.2 就地标注错误配对作废。按直接分支 CFG 可达性，三个真实 caller 入口应为 `0x32e0a5c`、`0x33275b8`、`0x33f5e24`；早先由邻接 `stp x29,x30` 推得的 `0x332672c`、`0x33f5188` 均到不了对应 wrapper `bl`，是别的函数。首个线性 `ret` 不是函数终点，跨 return 的旧 BL 计数作废。
- **CFG 结果（host 静态 VERIFIED）**：caller1 可达 279 地址、唯一 `ret` `0x32e0e84`；caller2 可达 320、唯一 `ret` `0x3327ab4`；删除 wrapper 调用节点后两者都无正常 `ret` 可达。caller3 可达 288、`ret 0x33f5e54`，入口要求 `u32[x0+0x10/+0x14/+0x18]` 全非零，发现经 `0x47f54f8/0x47f5830` 与 `0x345e1bc` 的旁路返回；这是函数 CFG 事实，不证运行时调用/AF 效果。
- **父调用（仅 aligned direct refs）**：caller1 入口 3 个 BL，调用前均写 `u16[0x4b1909e]=6`；caller2 入口 2 个 BL，调用前均写 `u16[0x4b190a8]=3`；caller3 入口 2 个 BL（`0x33f62c8` 前一父点写对象 `+0x10=1`，`0x33f6aa4` 受 `u32[x19+8]==4` 条件门控）。无 aligned B/qword 入口引用；未覆盖 `adrp+add`、非对齐字面量和运行时指针。
- **证据等级**：仅只读 host Capstone CFG/BL引用与文档同步，无新增执行/模拟器/真机证据，无补丁/卡，不改固件/DAT。状态字枚举、对象/回调业务名与 AF 改善未证。同步订正 `docs/116`、`docs/245` 的前序解释。
- **下一步**：沿 7 个直接父调用定位所在函数与入口前驱，查两个状态字的读者、caller3 对象三字段初始化及三个 x0 callee；仍仅静态，不应用/不打包/不上机。

---

## v0.3.6-af-event-writer — 2026-12-29（AF Fix1 event 0x17d1 写者链静态闭合）

- **新增证据**：新增 [`docs/internal/246_AF_FIX1_EVENT_17D1_WRITER_CHAIN_2026-12-29.md`](docs/internal/246_AF_FIX1_EVENT_17D1_WRITER_CHAIN_2026-12-29.md)，在 `245` 顶部及 §6 末尾加后续订正并同步 `116` 证据总表。只读 host Capstone 反汇编 APP/OS，未改固件/DAT、未生成补丁或卡、未运行模拟器、未触真机或真实 SD 卡。
- **写链**：全 APP 扫描找到发送 wrapper `0x345aeec`（event `0x17d1`、queue `0x65`、len `0x30`）；handler `0x3447c48` 把消息 destination 预置为 `ctx=0x4b13620`，OS 接收函数 `0x17eeee8` 调用复制 helper `0x17f20c8(dest=ctx, src=消息内联 payload, len=0x30)`，handler 随后将六 qword 复制到 `ctx+0x3458..3480`。指令/寄存器方向为 VERIFIED（本地静态）；memcpy/API 语义为 INFERRED。
- **参数**：x0..x5 依次到 `ctx+0x3458,+0x3460,+0x3468=P,+0x3470,+0x3478=Q,+0x3480=R`；wrapper 的 aligned direct BL=3（`0x32e0e70`、`0x3327a9c`、`0x33f6250`），无 qword 字面量引用，三调用点实参已登记；不排除间接引用，业务对象、触发条件与字段语义未证。
- **订正**：`245 §6` 的“APP 直接访问 21 读/0 写、raw qword 无头指针”只按原有限口径保留，不再表示 writer 未知或头块疑似只读/恒零；没有证据表明 AF 改善，仍不形成补丁/候选。
- **下一步**：仅静态追三个调用点的高层触发条件、x0 代码入口及 x2/P、x4/Q、x5/R 所指对象的初始化与消费，再评估只观测/隔离假说；不应用补丁、不打包、不上机。

---

## v0.3.5-af-access-scan — 2026-12-29（AF ctx 头块有界静态访问扫描）

- **新增证据**：扩充 [`docs/internal/245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md`](docs/internal/245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md) §6 并同步 `116` 证据总表。只读 host Capstone 单遍常量追踪，未改固件/DAT、未生成补丁/卡、未运行模拟器、未触真机或真实 SD 卡。
- **结果**：APP 中 `ctx[0..0x30)` 有 21 条直接 tracked access，全为读、写 0；span `0x3500` 校准得 171 条并命中 `0x34470bc R ctx+0x3468` 等正例。9 个 x0..x7 常量调用实参候选均在 `ctx+0x2170..ctx+0x34c8`，0 个在头块；OS/lazy 同法为 0 条。三段镜像均无指向 `0x4b13620` 头块的对齐 8-byte raw 字面量。
- **证据边界**：这是有界 host 静态负结果。脚本不建 CFG，不追 spill/reload、索引寻址、描述符成员/指针别名或运行时地址；不能说“没有写者”或头块恒为零，也无 AF 效果/真机验证。
- **下一步**：查 event 0x17d1 的发送/参数来源及间接指针别名，必要时对小片函数作 CFG/手工数据流；不应用补丁、不打包、不上机。

---

## v0.3.4-af-trace — 2026-12-29（AF Fix1 静态追踪：ctx / 事件块 / P/Q/R）

- **新增证据**：`docs/internal/245_AF_FIX1_CTX_STATIC_TRACE_2026-12-29.md`；同步 `116` 证据总表。只读反汇编 `0x3447000..0x3448800`（1536 行），未改固件/DAT、未打包、未运行模拟器、未触真机。
- **静态结论**：`ctx=0x4b13620`，`[ctx+0x3408]=0x4b16a28`；`0x34470b4` 返回 1 iff `u8[P+0xc] <= u8[ctx+0x3408]`。handler `0x3447c48` 的事件 0x17d1 把 `[ctx+0..0x28]` 复制到 `ctx+0x3458..0x3480`，形成 `P=[ctx+0x3468]`、`Q=[ctx+0x3478]`、`R=[ctx+0x3480]`；事件 0x17de 与更新泵 `0x34476b8` 使用 P/Q/R。`0x34471f8` 把 0x24 B 参数复制到 `ctx+0x3414` 并发 event 0x17d7；`0x3447150` 构造 16 B 事件包。
- **证据边界**：以上为 host 静态 VERIFIED 指令 + INFERRED 字段/语义。`[ctx+0..0x28]` 写者、P/Q/R 业务名、`w1==2` 含义仍未证；没有 AF 效果/真机验证。外部 15.9→24 次/秒仍是 X-S20 社区叙述，不是 X-H2S 结果。
- **下一步**：继续纯静态追踪 `[ctx+0x0..0x28]` 的写者并澄清 event 0x17d1 的条件分支。

---

## v0.3.3-intel — 2026-12-29（AF 主线恢复与 7.30 外部 AF 线索静态复核）

- **用户优先级（m01671）**：主线恢复 **波形图 + 对焦/追焦优化**；F3 guides 和 combo `ctrl format` 复核降为备选。本文档同步只反映该优先级与只读情报复核，不是新卡。
- **新增证据归档**：`docs/internal/244_EXTERNAL_AF_INTEL_AND_STATIC_VERIFY_2026-12-29.md`，并更新 `116` 证据总表；`docs/02-progress.md`、`STATUS.md`、`README.md`、`docs/10-af-roadmap.md` 同步当前口径。内部文档 34 份。
- **静态复核**：外部 `arrebolmedia/xh2s-cine-mod` 给出的 OS `0x17021fc`、`0x17024a0`、`0x17024c0` 与 APP `0x3448360` 原字，与本地已校验 7.30 分段镜像逐字吻合；本地 Capstone 确认 OS 三处是 36000 (`0x8ca0`) 的 MOVZ，以及 Fix1 `0x3448360 b.eq 0x344837c` → NOP 后绕过 `0x344837c..0x3448394` 检查直落 `[ctx+0x3408]` 计数路径。**仅 bytes/指令静态事实，控制流语义与 AF 效果未证**。
- **证据边界**：外部仓库是 2026-12-28 新建并自述“效果未在模拟器/真机验证”；Fuji Rumors 转述的 15.9→20.1→24.0 次/秒来自 **X-S20**，不是 X-H2S。本轮无新增模拟器、打包或真机验证；没有提交固件/DAT/卡镜像。
- **作用域**：只读网络/字节/反汇编 + 文档同步。

---

## v0.3.2-docs — 2026-12-29（combo G3 模拟器证据与只读审计同步）

- **新增证据归档**：`docs/internal/241_COMBO_PROBE_CARD_2026-12-28.md`、`docs/internal/242_COMBO_G3_EMULATOR_2026-12-29.md`、`docs/internal/243_FULL_AUDIT_AND_NEXT_CANDIDATE_2026-12-29.md`。同步更新 `116`、`214`、`239` 为本地当前版本（含 G3 结果与后续订正）。
- **最新实验**：combo 探针 468 B 桥 + 7,114 B core + 452 B frame 桥；`card_out_v51_combo` ffboot SHA-256 `ec5d7436…09b3d5`；G2 静态 6 PASS/0 FAIL/2 NOT_RUN，卡级 4/0/0。单次 G3 模拟器 EXIT=0（276 s，guest-time-limit）：magic `0xDEADBEEF`、rc 0、enter=27、ctrl0=0、ctrl1=1、both_zero=0，几何全 0。
- **证据边界**：G3 是 `boot --camera … --patch …` 的运行时等价字节注入，**不是 SD 卡启动**；带合成画布 seed，卡内没有 seed；**真机 G4 仍未开始**。ctrl1=1 仅直接证明该路读回；ctrl0=0/both_zero 不能当独立证据。47 px 画布差未定因。
- **状态板纠偏**：`STATUS.md` 改写为 2026-12-29 口径，不再把 v5.1 plain/observe 或旧 G3 渲染表述写成当前交付或真机成绩；注明没有真机可用交付。`docs/internal/README.md` 更新归档计数（33）与入口。
- **路线图审计**：除既有波形/对焦主线外，F0 readout 最成熟但读数语义未证；F3 构图辅助为下一可见 overlay 候选（仅有 host 静态 core，无专用桥/未进卡）；F2/F4/F7 及 F12–F21 的边界见 243 号文档。
- **作用域**：纯文档同步与只读审计，无新固件/卡镜像/模拟器结果，无真机操作。

---

## v0.3.1 — 2026-12-25（文档与资产校正，不改载荷行为）

- **对焦线说明上线**：新增 `docs/10-af-roadmap.md`（真实强度三档、两个必然失效、12 条"没想到"、离线 10 项 vs 真机 6 项），`README` 增 §2.3「第二条主线：对焦优化（现状老实说）」，`docs/04` 的 F5 行从「算法已就绪」改为「对 X-H2S 零对齐证据 / 不可落机内」。
- **波形线上限复核**：新增 `docs/09-wave-limits.md`（8 件离线可做 + 7 件必须等真机 + L3 几何风险）。
- **核源码校正**：`src/wave_core/` 由 v3 换为交付用 **v4**（`wave_render_rgba` 真实偏移 `+0x1708`，v3 的 `+0x183c` 作废；实编 6,862 B，卡内 7,114 B 为补零镜像），新增 `tools/host_parity.py`（selftest 28/28）。
- **表述订正 12 处**：删除「广播 IRE 刻度 / 网格」（v4 已移除）；「重入」由 `VERIFIED-RUN` 降为 `INFERRED`（拟合非 call-trace）；H0 stock 实为 `ldrh`（`0x79401660`），`mov w0,#3000` 是已清除的污染补丁值。
- **新增 `STATUS.md`**：活状态板（门禁 / 硬事实 / 卡产物 / 未闭合 / 下一步）。

---

## v0.3.0 — 2026-12-25（仓库首次公开，研究基线快照）

> 命名变更：仓库由 `xh2s-osd-waveform` 更名为 **`xh2s-inject`**。原因：注入框架不只服务 OSD 波形，后续 peaking / 构图辅助 / 遮幅 / AF 决策核 / 反挤压都走同一套 hook + 桥 + 核 + 门禁。README 与 `docs/01` 已按「套件」口径改写，波形是首个交付功能。

**内容**

- 波形核 `wave_core`：7,114 B `no_std` AArch64 扁平二进制，0 FP/SIMD、0 重定位，入口 `+0x1708`。
- vg 桥 308 B（plain，可交付）/ 336 B（一次性守卫，仅夹具）/ 364 B（面板-only alpha）。
- 地址布局两套：
  - v4：core `0xF4A000`、画布 `0x12694D0`（`replaces` 必须带 sha256）；
  - v5：core `0x6000000`、画布 `0x6100000..0x62236D8`、scratch `0x6300000`（`replaces` 必须 `null`）。
- 探针卡（只读 `0xff990060` / `0xff9a0068`，48 B payload）、magic 闭环卡、帧桥、overlay 桥。
- 门禁脚本：布局/预算/逐字节/常量解码/落点合法性；`check_all` 4/4。

**证据等级（截至本版）**

| 项 | 等级 | 作用域 |
|---|---|---|
| G1 静态门禁 | `VERIFIED` | host |
| G2 打包（22/0、34/0、33/0） | `VERIFIED` | host |
| hook → 桥 → 核 → magic 写回 | `VERIFIED-RUN` | 模拟器 fujimod |
| 画布 = 参考模型（`a1be0ba7…`，差 0/298,422） | `VERIFIED-RUN` | 模拟器 fujimod |
| alpha 面板-only 强制（11,650/11,650） | `VERIFIED-RUN` | 模拟器 fujimod |
| 门控 A/C 双原型（0↔793 / 0↔808 px） | `VERIFIED-RUN` | 模拟器 fujimod |
| 帧桥拒绝分支 → 补齐运行时三元组后可跑（counter 21、reject 0） | `VERIFIED-RUN` | 模拟器 fujimod |
| 真机像素可见性 / format / stride | `未测` | 真机 X-H2S |

**已知限制（本版明确不做）**

- 不含固件、boot ROM、卡镜像；不提供刷机路径。
- 真机一次未上机，`G4` 空白。
- 波形核源码已入库（`src/wave_core/`，含构建命令、二进制布局与硬约束）。> 订正 2026-12-25：已换为交付用的 **v4**（`lib.rs` sha `7f76ae5c…`、10 个测试、`wave_render_rgba` 偏移 `+0x1708`、实编 6,862 B），初版误收 v3（43 KB vs 39.5 KB）。
- 7.31 固件地址未定位，禁止平移。

---

## 变更纪律（写给未来的自己）

1. 任何结论升级必须附**可复现命令 + 原始 bytes/sha**，否则不得升到 `VERIFIED-RUN`。
2. 模拟器结果**永不**升格为真机结论；同一个「通过」必须写清作用域。
3. 被推翻的结论加注记，不删正文 —— 否则下一个人会重走同一条错路。
4. 四个**静默失效**是前车之鉴（不报错、不崩溃、只是不生效）：非载荷补丁混入交付卡、门控槽写错 4 B、`stock_len` 越 EOF 36 B、flag 地址 0x6400000 vs 0x6800000 混用。每次发卡前逐项检查。
