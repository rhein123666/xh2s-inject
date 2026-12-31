# 332 — 跨窗函数入口级有界参数回溯（2026-12-31）

> 性质：STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED；每跳窗 ≤0x400 B，不建全镜像无界 CFG；不跑模拟器、不补丁/打包/写 SD/触真机或原件、不改旧文档/116/状态文件、不提交或推送 GitHub、不生成图片。有界 0 命中 ≠ 运行期无写者；不命名业务语义；严禁强行闭合 `0x1803ba0`。
> 基线只读：`E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`，VA==文件偏移；Python 3.13 + Capstone 5.0.7，本轮复核 SHA 一致。
> 承接：`docs/328` §7 唯一下一步；新建前已核对 docs/332 同名不存在。脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r37_cmd_crosswindow/`（`s1_context.py`、`s2_entry.py`、`s3_backtrace.py`、`s4_calls.py` 及对应 `.out.txt`）。分级：VERIFIED=有界静态可证、CONFLICT=与既有记录冲突、UNTESTED=有界未覆盖/不可证。

## 1. 有界口径与跳窗账本

- 每跳读取单个对齐 0x400 B 窗并记 SHA256；入口→站点线性传播 11 跳（`0x1661400..0x1663c00`）、8 跳（`0x313b800..0x313bc00`）、9 跳（`0x313d800..0x313dc00`）；调用者回查每目标 ±0x20000 B 共 256 窗 ×3（每窗 0x400 B），调用点窗 SHA 逐条记录。
- 辅助函数：仅查 1 跳窗 `0x166d800` SHA `e3794e1a0110a4a2e2bba73a15a87a50cdec38001cd0fbdc050eb41aaeb8f3b9`（`0x166d948..0x166da00` 全部返回分支）与 `0x1661400` SHA `b157949b99aef9468a50640a93d00bdf91e793c199cc21deb812c0df5fbda60d`（`0x166170c..0x1661758`），各自 ≤0x400 B。
- 字面量引用：全镜像 4 B 对齐 LDR literal 位模式预筛（PC < 0x40000000，非 CFG），候选再落 ≤0x400 B 窗线性解码核验。

## 2. 5 条 `0x9e8` 存储：跨窗入口级判定

- `0x1663c00 str x0, [x19, #0x9e8]` `60f604f9`，窗 `[0x1663c00,0x1664000)` SHA `03875040246bdbf806ddd2d169759e712c3eb03c3006455184eea78de2140f87`；入口 `0x166177c`（窗 `0x1661400` SHA 同上，`stp x29,x30,[sp,#-0x130]!` `fd7bada9`）。跨窗链：`0x16625e8 mov x19,x0`（窗 `0x1662400` SHA `ec0527ff3e1f9fb0a2419efd2078d55e2ddf809b95dd1d089f6242f5d4fae10f`）← `bl #0x166d948`（`0x16625e4 d92c0094`），随后 `0x1662608 add x19,x19,#0x28`（窗 `0x1662600` SHA `21e28170ad0d74fa1bc243d2e8f730f8f22f2248f1afef457b889e0960f9779e`）；直落窗 `[0x1663b00,0x1663f00)` SHA `7dde1f16dedbe5cfc1fe789a6773c3948e227d0c2ac85ed07fccaafa48dfa546`：`0x1663bf4 bl #0x166170c c6f6ff97` → `0x1663bfc add x0,x0,w1,uxtw 0040218b` → 站点。`0x166d948` 全部分支仅返回 ADRP `#0x1bf0000/#0x1bf2000/#0x1bef000` 加小偏移或 0，`0x166170c` 仅依据 `[x1,#0x38]` 返回派生值或 0；两辅助窗内 `ADRP #0x28f5000/#0x29dc000` 与 `0xd1b1` 均 0 命中。故 **VERIFIED（有界）：x19 基址不可能是 `0x28f5000` 页，非多步非 ADRP 合成 `[0x28f59e8]` 写者；写值 `0xd1b1` 的有界静态物化 UNTESTED**。
- `0x313bc88 str wzr,[x0,#0x9e8]` 与 `0x313bcb4` 同字节 `1fe809b9`，窗 `[0x313bc00,0x313c000)` SHA `8c755b31d1d89f47704e8538eee10869c765f063a5bf895489407c68a5f30897`；入口 `0x313bbd0`（窗 `0x313b800` SHA `8ebc978cbe7591b7113ead05c074aade4f3f88aac60f9911805bf21dcaed2a99`：`0x313bbfc adrp x20,#0x41d2000 b48400f0`）。站点前跨窗链：`0x313bc70 mov w0,w19` → `0x313bc74 adrp x1,#0x41d2000` → `0x313bc78 add x1,x1,#0x30` → `0x313bc7c mov x2,#0x58` → `0x313bc80 madd x0,x0,x2,x1` → `0x313bc84 add x0,x0,#0xc,lsl #12` → 站点；`0x313bc94..0x313bcb4` 同式重复。w19 比较上界 `#0x1fe`，基址 `0x41de2030 + 0x58*w19 ∈ [0x41de2030,0x41de9330]`；存储值为 `wzr`。**VERIFIED（有界）：基址为 `0x41dexxxx` 页，非 `[0x28f59e8]`，且写 0 非 `0xd1b1`**。
- `0x313dae4 str w23,[x0,#0x9e8]` 与 `0x313db4c` 同字节 `17e809b9`，窗 `[0x313d800,0x313dc00)` SHA `463f09b8390044383863c6e5ae52f108fcb3c2af05d386df945ebb4fa74fe2b2`；入口 `0x313da24`（同窗 SHA：`0x313da3c mov w23,w0`、`0x313da54 adrp x20,#0x41d2000`、`0x313da58 add x20,x20,#0x30`、`0x313da5c add x24,x20,#0xc,lsl #12` = `0x41de2030`）。站点前 `0x313dacc..0x313dae4`（及 `0x313db34..0x313db4c`）同为 `adrp #0x41d2000 + #0x30 + madd(w19,#0x58) + #0xc,lsl #12` = `0x41de2030 + 0x58*w19`；写值 `w23` 来自入口 `w0`（参数），非 `0xd1b1` 静态物化。**VERIFIED（有界）：基址非 `[0x28f59e8]`；参数运行期取值 UNTESTED**。

### 2.1 函数入口调用点窗 SHA（每跳记录）

- `0x166177c`：±0x20000 B 256 窗内 6 处 BL，全部落于窗 `0x1665000` SHA `f6924311cf0e4878b7d134539f4ad89cbcaba9d9055073a95a305112dc67fdf4`：`0x1665164 86f1ff97`、`0x1665234 52f1ff97`、`0x1665254 4af1ff97`、`0x166532c 14f1ff97`、`0x1665368 05f1ff97`、`0x1665388 fdf0ff97`；调用点前 14 条可见 x0 为小立即数 `#0/#1/#-1/#4/#0xc000002` 或内存读值，无 `ADRP #0x28f5000/#0x29dc000`、无 `0xd1b1`（VERIFIED / 有界）。
- `0x313bbd0`：256 窗内 2 处 BL：`0x313bd68 9affff97`、`0x313bda0 8cffff97`，均在窗 `0x313bc00` SHA `8c755b31d1d89f47704e8538eee10869c765f063a5bf895489407c68a5f30897`（VERIFIED / 有界）。
- `0x313da24`：256 窗内 2 处 BL：`0x313dc44 78ffff97`、`0x313dc80 69ffff97`，均在窗 `0x313dc00` SHA `ead58a6b990bf23ab1b8925261d5b3eccaac079a6f3ca8bfa48c4c48fbf699ef`（VERIFIED / 有界）。

## 3. 3 处精确字面量 `0x0000d1b1`：数据半字表判定

- `0x35c47c8` `b1d10000`，窗 `[0x35c4400,0x35c4800)` SHA `af2e9aecfae9fdb3253ffd4059b4a4b88a5aa121eb25495af9c00342a412b213`：窗首字 `00080080` 在 Capstone 线性解码下 0 条指令（纯数据区）。
- `0x35c9e64` `b1d10000`，窗 `[0x35c9c00,0x35ca000)` SHA `859b65edc2d543df21ca8ded0f43a2c7ae3e6a6b5f99900d78c52c18dab613af`：邻域为 `0xd1b0/0xd1b1/0xd1b2` 连续 16-bit 半字表项（`udf` 伪解码），同窗 1 个 `0xd1b1` 半字。
- `0x3770d94` `b1d10000`，窗 `[0x3770c00,0x3771000)` SHA `674906b9bfb7c7e351d5c1ee07e0c1fcae1dc53192abfa4781efc8b3e98acfee`：同类连续 `0xd1xx` 半字表（`0x3770d90 b0d10000`、`0x3770d98 b2d10000`）。
- 全镜像 PC < 0x40000000 的 LDR literal 位模式预筛：指向上述 3 址者 **0 条候选**（VERIFIED / 有界预筛）；结合 `docs/328` 的 ±0x4000 B 邻域 0 命中，**UNTESTED：未见任何将这些字面量合成为 `0xd1b1` 并送入 `[0x29dcbcc]` 的多步链**；`0xd1b1` 仍仅系 `0xd001+432` 跳表索引与 `0x36afb3c` 索引 432 halfword `0x02ac` 的条件绑定（CONFLICT +0）。

## 4. 门禁复核与唯一下一步

- 多步非 ADRP 链闭合情况：**未闭合**。5 条 `0x9e8` 中 4 条（`0x313bc88/0x313bcb4/0x313dae4/0x313db4c`）跨窗 VERIFIED 解析到 `0x41de2030 + 0x58*w19` 页，1 条（`0x1663c00`）跨窗 VERIFIED 解析到 `0x1bfxxxxx/0x1befxxx` 页 + `#0x28`，均非 `[0x28f59e8]`；3 处 `0x0000d1b1` 为数据半字表项，LDR literal 0 候选，未见送入 `[0x29dcbcc]` 的链。有界 0 命中 ≠ 运行期无写者；外部输入运行期是否经未覆盖范围写入仍 UNTESTED。
- **222 排他 / 1 有界未证达（`0x1803ba0`）：无变化**；未新增排他项，未证达 `0x1fdd3/4` 运行时写入；CONFLICT **+0**。
- **G4 门禁：无变化** —— `0x1fdd3/0x1fdd4` 运行时写入与持久化/菜单归属 NOT VERIFIED；业务命名 INFERENCE；G3 FAIL、G4 BLOCKED；真机 NOT TESTED。
- 本轮仅新增有界静态证据与 docs/332，未修改旧文档/116/状态文件，未提交或推送 GitHub，未触真机或原件，未生成图片。
- 唯一下一步：在同等 STATIC ONLY / 每跳 ≤0x400 B 口径下，对 `[0x28f59e8]` 与 `[0x29dcbcc]` 的**运行期写入证据**仅保留为 UNTESTED 挂起，转向把 `0x1803ba0` 的有界未证达状态与 G3/G4 门禁原样交接；除非获得新的精确地址与窗口，不再扩大静态扫描（禁止强行闭合 `0x1803ba0`、禁止命名业务语义）。
