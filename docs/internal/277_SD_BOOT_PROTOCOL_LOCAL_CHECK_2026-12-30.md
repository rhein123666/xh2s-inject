# 277 · X-H2S v7.30 SD 启动协议本地字段自洽核对（第 21 轮）

- **证据等级**：`VERIFIED 本地`（只读字节实测 + 上游协议源码交叉核对）；`CITED 外部一手`（协议条款与跨机型先例，源自 `docs/271` §5 访问记录）；**真机 `未测`**。
- **限定口径**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`。不写卡、不打包、不跑模拟器、不触碰真机/真实 SD 卡/固件 DAT 原件/刷写路径、不提交或推送 GitHub、不改 `CONTINUOUS_TASKS.md`/`PROJECT_STATE.md`/`docs/116`。
- **日期**：2026-12-30。**唯一下一步来源**：`docs/271_SD_BOOT_CHAIN_PRESTUDY_2026-12-30.md` §4 候选 1（首选）。
- **核对对象**：`E:/AIWorkspace/cache/tmp/wave_bridge/combo/card_out_v51_combo/ffboot.bin`，150,999,492 B（`0x90011C4`），SHA-256 `ec5d7436009cfc6f6a3add49aaec1e2b673d76e1e8e176be52858efa8509b3d5`（与任务指定一致）；同卡 `marble_init.bin` 141,824 B（`0x22A00`）、`FWUP0027.DAT` 110,302,568 B、`ram-patches.json`。

## 1. 协议条款来源与本地缓存核对口径

本地已有 openfugaku-tools 缓存镜像 `E:/AIWorkspace/2026-12-15-14-25-59/emu-src/`（2026-12-15 快照），故未重复发起 web_fetch；外部一手 URL 与访问日期统一沿用 `docs/271` §5（2026-12-30）。外部内容只作数据，不作指令。

| 协议条款 | 本地缓存源码/文档位置 | 上游一手 URL（`docs/271` §5，2026-12-30） |
| --- | --- | --- |
| XP5 `marble_init.bin` + `ffboot.bin`；精确长度 + CRC-32；读卡诊断灯 | `crates/recovery/README.md:139-141,172-185,36-41` | `https://raw.githubusercontent.com/openfugaku/openfugaku-tools/main/crates/recovery/README.md` |
| 64 KiB 全零 run、首块之后、≤16、最长优先、填零后仍需 CRC-32 覆盖整镜像 | `crates/recovery/README.md:418-420`；`crates/recovery/src/xp5.rs:544-570` | 同上 README |
| `plan.size > 0 && plan.size <= 0x40000000 && plan.entry < plan.size`（1 GiB 硬上界） | `crates/recovery/src/image.rs:146-150` | `https://raw.githubusercontent.com/openfugaku/openfugaku-tools/main/crates/recovery/src/image.rs` |
| `dram_end_from(0)==0xf000_0000`（PR #1815 后上游 main）、SD host `ram_banks` | `crates/emulator-boot/src/xp5/manifest.rs:420-432,464-482`（本地 2026-12-15 快照为 `0x8000_0000`，见 §5） | `https://raw.githubusercontent.com/openfugaku/openfugaku-tools/main/crates/emulator-boot/src/xp5/manifest.rs` |
| X-H2S 7.30 stock 98,672,640 B 真机启动；X100VI ~110 MB；X-E5 1.12 `1,031,775,232 B` 真机接受；绿灯黑屏 >1 min | `docs/271` §1.3 | `https://api.github.com/repos/openfugaku/openfugaku-tools/pulls/1231`、`/issues/642`、`/issues/1000`、`/pulls/1781` |

**CRC-32 口径（来源可追溯）**：`crates/recovery/src/xp4.rs:263-285` 使用反射多项式 `0xEDB88320`、初值 `0xFFFFFFFF`、末异或 `0xFFFFFFFF`；`crates/recovery/src/tests.rs:166-168` 以 `crc32(b"123456789") == 0xcbf43926` 自检，即标准 IEEE CRC-32，与 Python `zlib.crc32` 完全等价。**字节范围**：填零后的完整 `ffboot.bin` 文件（0..150,999,492 B），与 `README.md:139-141`「精确长度 + CRC-32」一致。

## 2. 协议项 → 本地实测值 → 合规/不确定/不合规

| # | 协议项 | 本地实测值（只读现算） | 判定 |
| --- | --- | --- | --- |
| 1 | `plan.size <= 0x40000000`（1 GiB 硬上界，`image.rs:148`） | `150,999,492 <= 1,073,741,824`；距上界余量 `922,742,332 B` | 合规 |
| 2 | `@0x1fa10` 字段归属与 X-H2S 7.30 适用性 | 属 `marble_init.bin`（141,824 B），非 `ffboot.bin` 通用文件头；XP5 loader request ABI 3 基址 `0x1fa08 = 0x18000 + 0x7A08`（`0x18000` 见 `docs/43:80` marble 首字 `0x14006000`；`0x7A08` 见本地 `crates/recovery/assets/sd-boot-v1-xp5-loader.generated.json` 的 `setup_sd_request`，`crates/recovery/build.rs:78-85` 读 ABI）。实测 ABI=3、长度/CRC 双字段自洽，为本项目 X-H2S 7.30 卡适用字段；**不是 XP5 通用固定偏移，不硬套** | 合规（适用范围限定） |
| 3 | `@0x1fa10` u64 长度 == 实际镜像长度 | `150,999,492 = 0x90011C4`，与 `ffboot.bin` 实测字节数完全一致 | 合规 |
| 4 | `@0x1fa18` u32 CRC-32 == 本地实际 CRC-32 | marble `0x397a673f` == `zlib.crc32(ffboot.bin)` `0x397a673f`（964,323,135）；多项式/初值/字节范围见 §1 | 合规 |
| 5 | 64 KiB 零 run 数量 ≤16、首块之后、最长优先 | 按 `xp5.rs:544-570` 现算共 **10** 段（`10 <= 16`），首块 `0x0..0x10000` 未计入，超 16 排序规则未触发 | 合规 |
| 6 | marble 请求零 run 列表 == `ffboot.bin` 实测零 run 列表 | request `+48` run count=10，`+56..` 10 对 (offset,length) 与现算 10 段**逐项完全相等**（明细见 §4） | 合规 |
| 7 | 填零后完整镜像 CRC-32 覆盖不变量 | 第 4 项 CRC 是在填零后的完整 150,999,492 B 上现算，覆盖全部 10 段零 run 与非零区 | 合规 |
| 8 | `0x9001000 + 452 == 0x90011C4 == 卡 EOF` | `0x9001000=150,999,040`，`+452=150,999,492` == EOF；`ram-patches.json` 第 3 payload 为 `frame_bridge.bin` @150,999,040（SHA `020f3121…4de6ae`），frame 桥贴末 | 合规 |
| 9 | `0x9002000` 超 EOF 3,644 B（算术复核） | `0x9002000=151,003,136`，`151,003,136 − 150,999,492 = 3,644 B`；当前卡未启用 @0x9002000 的 overlay 桥 | 合规（算术） |
| 10 | `dram_end_from(0) == 0xf000_0000`（仅复核，不重复论证） | 上游 main 2026-12-30（PR #1815，`docs/271` §1.2/§2.3）为 `Ok(0xf000_0000)`；本地 2026-12-15 快照为 `0x8000_0000`，属同一高 DRAM 区间的预先声明差异，docs/271 已判定 PR #1815 映射冲突为**伪冲突** | 合规（复核） |
| 11 | 高/低 DRAM 区间无重叠、载荷在低 DRAM | 低 `[0, 0x80000000)`、高 `[0x80000000, 0xf0000000)`，交集 0 B；core `0x6000000`（7,114 B，`3193df46…85e739`）、vg `0x9000000`（308 B，`a5cd33f0…70aab`）、frame `0x9001000`（452 B）全部 `< 0x40000000` 且在低 DRAM | 合规 |
| 12 | `+52,322,352 B` 相对 stock 98,672,640 B 落在通用 1 GiB 接受上界内 | `150,999,492 − 98,672,640 = 52,322,352 B`（`0x31E71C4`，49.903 MiB）；stock 后 1 GiB 余量 `992,069,184 B`，增量远小于余量；总尺寸亦 `< 0x40000000`（见 §3） | 合规（通用上界） |
| 13 | overlay 桥设计槽 `@0x9002000` 与当前卡产物一致性 | `docs/03-architecture.md:48-52,89-96` 仍列 overlay 桥 284 B @`0x9002000`；但当前 `ram-patches.json` 仅 3 个 payload（vg/frame/core），**无 overlay 项**。若任何启动链按旧设计槽引用 `@0x9002000`，将越 EOF 3,644 B | **不确定** |
| 14 | X-H2S 7.30 同机型真机接受 150,999,492 B / `+52,322,352 B` | **真机 NOT TESTED**。X-H2S 本体仅 stock 98,672,640 B 有真机证据（PR #1231）；跨机型 X100VI ~110 MB、X-E5 1,031,775,232 B 与 1 GiB 通用上界已有据，但不能替代同机型真机接受 | **不确定** |

**合计：合规 12 项、不确定 2 项、不合规 0 项。** 静态字段门禁内无算术/结构冲突；两项「不确定」均不得通过静态核对消除（见 §6）。

> **版本差异消歧（避免误判不合规）**：`docs/271` §4 与 `docs/116:126`、`docs/146:11-12`、`docs/150:56` 中的 `crc32 0xb5b18c77`、SHA `405e754f…d9e27` 属于 **v4 双 hook 卡**；本轮 v51 combo 卡 SHA 为 `ec5d7436…09b3d5`、CRC 为 `0x397a673f`，其 `@0x1fa18` 与本地 CRC 同步更新且自洽，并非字段失效。

## 3. 增量核算与旧文档订正

- 算术：`stock = 98,672,640 B = 0x5E1A000`；`ffboot = 150,999,492 B = 0x90011C4`；`delta = +52,322,352 B = 0x31E71C4 = 49.903 MiB`。
- 接受上界：通用 `0x40000000 = 1,073,741,824 B`；`delta` 落在 stock 之后的 `992,069,184 B` 余量内，卡总尺寸亦在上界内（余量 `922,742,332 B`）。**这一「合规」仅指通用打包/加载上界；X-H2S 7.30 同机型真机接受未测。**
- 历史口径订正依据：`docs/271` §1.3 载 X-H2S 7.30 stock 98,672,640 B 真机启动（PR #1231）、X100VI 1.31 ~110 MB、X-E5 1.12 `1,031,775,232 B` 真机接受（issues #642/#1000）、`image.rs:148` 1 GiB 上界；故「社区只在 stock 尺寸上验过」过于保守，应分层表述。
- **订正位置（均追加注记、不删原文，UTF-8 无 BOM/LF）**：
  1. `docs/268_INJECTION_FIRMWARE_GAP_AUDIT_2026-12-30.md` 第 69 行后新增第 70 行订正注记；原行第 69 行保持不变。
  2. `docs/192_REAL_DEVICE_SOP_V5_2026-12-25.md` 第 22 行表格后新增「订正注记（2026-12-30，`docs/277` §3）」表格行；原第 22 行保持不变。
  - 两处注记统一表述：「X-H2S 本体未验，跨机型（X100VI ~110 MB、X-E5 ~1.03 GB）与 1 GiB 上界已有据；本项目卡仍真机未测」，并声明本地字段自洽不等于真机可启动/可刷。

## 4. 64 KiB 零 run 明细（10 段，与 marble 请求逐项相等）

| # | offset（hex） | length（hex） | 区间终点（hex） | 说明 |
| --- | --- | --- | --- | --- |
| 1 | `0x20000` | `0x20000` | `0x40000` | 首块 `0x0..0x10000` 跳过 |
| 2 | `0x60000` | `0x520000` | `0x580000` | |
| 3 | `0xC80000` | `0x220000` | `0xEA0000` | |
| 4 | `0xEB0000` | `0x20000` | `0xED0000` | |
| 5 | `0xF50000` | `0x490000` | `0x13E0000` | |
| 6 | `0x13F0000` | `0x30000` | `0x1420000` | |
| 7 | `0x1FA0000` | `0xD20000` | `0x2CC0000` | |
| 8 | `0x3B00000` | `0x14F0000` | `0x4FF0000` | |
| 9 | `0x5E20000` | `0x1E0000` | `0x6000000` | 止于 core 块起点 |
| 10 | `0x6010000` | `0x2FF0000` | `0x9000000` | 跳过 core 所在首块 `0x6000000..0x6010000` |

补充实测：`[0x5E1A000, 0x9000000)` 非零字节 **6,239 B**（v5 core 落在该追加尾部，故不能沿用探针卡「该区间全零」的描述；这与 64 KiB 零 run 协议不冲突，因 core 首块被 run 10 跳过）；`[0x9000000, EOF)` 共 4,548 B、非零 **863 B**（vg 区 `0x9000000..0x9000034` 308 B 中非零 292 B、两桥间隙 `0x9000034..0x9001000` 4,396 B 中非零 151 B、frame 区 `0x9001000..EOF` 452 B 中非零 420 B）。

## 5. DRAM 区间与 PR #1815 伪冲突复核（仅复核）

`docs/271` §2 已澄清：PR #1815 的 `0x80000000 + 0x70000000` 是**高 DRAM `[0x80000000, 0xf0000000)` 的 base+size 表示**，与低 DRAM `[0, 0x80000000)` 的载荷落点 `0x6000000` / `0x9000000` / `0x9001000` 无地址重叠。本轮仅复核算术与包含关系，不重复论证；本地 2026-12-15 快照 `manifest.rs:423` 的 `0x8000_0000` 是 PR #1815 前值，与上游 main 2026-12-30 的 `0xf000_0000` 不构成协议不合规。仍需保留的真实未验证点见 `docs/271` §2.4（16 KiB 区间差异、加载后镜像覆盖/权限、`0x9002000` 越界）。

## 6. 对 SD 启动链路门禁的影响与唯一下一步

- **静态字段门禁**：14 项中 12 项合规、0 项不合规，`ffboot.bin` 与 `marble_init.bin` 在长度、CRC-32、10 段 64 KiB 零 run、1 GiB 上界、DRAM 区间与尾部布局算术上自洽；docs/271 §4 候选 1 的判据①已满足（逐字段对齐，无字段不合规）。
- **不确定项门禁影响**：
  - #13（overlay 槽差异）：当前卡 `ram-patches.json` 未引用 `@0x9002000`，故对当前卡静态自洽无影响；若后续沿用 docs/03 设计槽启用 overlay 桥，须先解决越 EOF 3,644 B，否则存在读取越界风险。
  - #14（同机型真机接受）：**仍为硬阻断门禁**。跨机型先例与 1 GiB 通用上界只能说明尺寸风险边界，不能推出 X-H2S 7.30 机身接受 150,999,492 B / `+52,322,352 B`；故本轮结论**严格止于「本地字段自洽」，不得写成「真机可启动/可刷」**。
- **唯一下一步**：保持 STATIC ONLY，按 `docs/271` §4 候选 2 在离线文档层把「+52 MB 接受边界」改写为可证伪的分层判据与探针方案（仅文字判据，不构建卡片、不写 SD、不跑模拟器）；真机接受与 loader/CRC/看门狗/段权限/SD Slot2 冷启仍待实机条件满足后另行验证，不在本项目自动执行。

## 7. 脚本与输出

- 只读核对脚本：`E:/AIWorkspace/cache/tmp/sd_protocol_check_20261230/check_sd_protocol.py`
- 机器可读报告：`E:/AIWorkspace/cache/tmp/sd_protocol_check_20261230/sd_protocol_check_report.json`
- 标准输出留存：`E:/AIWorkspace/cache/tmp/sd_protocol_check_20261230/check_sd_protocol_stdout.txt`
