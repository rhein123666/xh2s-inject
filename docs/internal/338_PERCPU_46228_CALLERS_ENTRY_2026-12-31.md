# 338 · 62 处 `BL→0x46228` 未闭合调用点的一层定点入口回溯（STATIC ONLY）

> **口径与红线**：`STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED`；只读静态字节 + Capstone 5.0.7 定长反汇编与 ≤`0x400 B` 短窗；不跑模拟器、不补丁/打包/触真机或原件、不改旧文档/116/状态文件、不提交或推送 GitHub、不生成图片、不命名业务语义、不强行闭合。判定：`VERIFIED` / `CONFLICT` / `UNTESTED`。有界 0 命中 ≠ 运行期不存在。

| 项 | 内容 |
|---|---|
| 承接 | `docs/336` §6 唯一下一步：在同等 ≤`0x400 B` 口径下，对 62 处 `BL→0x46228`（入口 `0x46228 stp x29,x30,[sp,#-0x80]!` + `0x46238 mov x19,x0`）中 `x0` 未静态闭合者做一层定点入口回溯，确认是否可能引入 `0x81000` |
| 基线 | `E:/AIWorkspace/out/sdtest/xh2s-build/ffboot.bin`，98,672,640 B，SHA256 `8e70038d529322143d5d4446e84df974f1cbf9509d03a572ac02b03a663d1a32`（本轮复核一致，`VA==文件偏移`） |
| 工具与产物 | Python 3.13 + Capstone 5.0.7；`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r39_percpu_callers2/`（`s1_entry_backtrace.py/.out.txt`、`s2_verify.py/.out.txt`、`s3_static81000_scan.py/.out.txt`、`s4_doc.py`）。本文件新建，创建前已核对同名不存在 |
| 窗口记法 | `[lo..hi)`；`W_CALL` = 每个 BL 周围 `lo=max(0,(va-0x200)&~0x3f)` 的 `0x400 B` 窗；`W_FUNC` = 自入口锚点 `E` 向下对齐 `0x40` 起、覆盖 `E→BL` 的 ≤`0x400 B` 窗；表内 SHA256 均为对应窗内容 |

## §1 范围对齐与计数口径复核（CONFLICT：仅计数定义）

- **R11-1（CONFLICT，计数口径，非字节结论）**：`docs/336` §5/§6 将 62 处 `BL→0x46228` 的 `x0` 分布记为「29 处 ≤`0x100 B` 未定值 + 30 处运行期寄存器传递 + 1 处常量 `0x5f618` + 1 处仅见 `adrp #0x5e000` + 1 处无前序定义」，随后以「29 + 30 + 1 = 60」概括未闭合调用点。按 `r38_percpu_callers/s3_caller_x0.out.txt` 实算，`('src','unresolved')` 29 + `mov` 寄存器传递 30（含 `mov x0,x0` 1）+ `adrp 0x5e000` 1 + `none` 1 + `const 0x5f618` 1 = 62；故未闭合实为 **61**（60 核心 + 1 `none`）。本轮覆盖全部 **61** 处，严格包含所要求的 60 处，并额外收口 `none` 一处。
- **R11-2（CONFLICT，维持 `docs/336` 对 `docs/333` 的判定，未改旧文档）**：`0x44e9c bl #0x45c70` 后继为 `0x44ea0 b #0x45004 → 0x45010 ret`，不到 `0x44eac`；`0x45c70` 内字面量 `0x5f478`/`0x5f450` 均非 `0x81000`。本轮不重开该结论。

## §2 一层定点入口回溯方法（全部 ≤`0x400 B`）

1. 在 `[0x40000..0x5c000)` 线性枚举 `BL` 目标 `0x46228`，得 62 处；复现 `docs/336` `x0` ≤`0x100 B` 定值追踪并剔除唯一常量闭合 `0x47acc`（`x0=0x5f618`），得到 61 处待回溯。
2. 对每处 BL 向前 ≤`0x400 B` 搜索栈帧建立点 `stp x29,x30,[sp,#-N]!` 作为入口锚点 `E`，并用 `[E, BL+4)` 内的**有界局部可达性**（仅跟随窗内 `b`/条件分支/`bl` 后继，遇 `ret`/`br` 终止）确认 `BL` 可达；55 处定位到可达 `E`，6 处窗内未定位/不可达（标 `UNTESTED`）。
3. 从 `E` 到 `BL` 做符号定值传播（`ADRP/ADR+ADD`、`MOVZ/MOVN/MOVK`、字面量 `LDR`、寄存器 `MOV`、`BL` 调用者保存/被保存寄存器区分、其余写寄存器保守失效），记录 `x0` 形态与任何 `0x81000` 计算候选；该线性传播为路径不敏感近似，故其常量候选不直接当作静态闭合。
4. 独立校验：对全部 62 个 `W_CALL` 窗做 8 B `0x81000` 字节模式、4 B `0x00081000` 模式、指令立即数/字面量 `0x81000` 及 `ADRP #0x80000`（需再 `+0x1000` 才拼成 `0x81000`）扫描；对 55 个 `W_FUNC` 窗做 8 B 模式扫描；另复核四个静态表各 `0x40 B` 字节。

## §3 逐条结果（61 处未闭合 `BL→0x46228`）

`E`/`W_FUNC` 为 `—` 表示 ≤`0x400 B` 窗内入口锚点未定位或不可达；所有行的 `W_CALL` 8 B/4 B `0x81000` 与 `ADRP #0x80000` 均为 0 命中。

| # | BL @VA | 原始字节 | `W_CALL` SHA256 | 入口锚点 `E` | `W_FUNC` SHA256 | 分级 |
|---:|---|---|---|---|---|---|
| 1 | `0x40238` | `fc170094` | `0110b86fea32a063b42bf2d250851b9cf5a4ca80e0359d157915ed851d5a50e3` | — | — | UNTESTED（入口窗内未定位/不可达；`W_CALL` 有界0命中 VERIFIED） |
| 2 | `0x40444` | `79170094` | `a7ee6b046f50e48e29640fcf3c450c2cf475fad0755a7d9a6310962bd1bc15f2` | `0x403ac` | `[0x40380..0x40480) 0x100` `d355bbebf3be2e1020a1957d9937717e0b7ec863012fc5f095c8e449ddcc7739` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 3 | `0x406fc` | `cb160094` | `ff7406e726fc387a48f05cd89cf481beef89498fd9750a6012ff01553ac1a2d8` | `0x406a4` | `[0x40680..0x40700) 0x80` `24c8a2ebe298cce0d50bce1167cac66a35152f478a5935396ef6d6d61a107340` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 4 | `0x40970` | `2e160094` | `c59122aa9176adf783c0f56423da86f7c5440e77942faa7222ba893fb4180925` | `0x408b4` | `[0x40880..0x40980) 0x100` `fc506669e3a05234590ec2a60176b81829a24fa82c8bf33d46d4979cd3a5030a` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 5 | `0x40b28` | `c0150094` | `0a1155f45465353aa0d983162f4d49266d5c05c0c72935a8856abfc72876cd2e` | `0x40a90` | `[0x40a80..0x40b40) 0xc0` `6292e4d3c2782cb39ee21e53b3dc2287e2128c2a4486e2fb8bcd1efb6d489bbf` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 6 | `0x41084` | `69140094` | `0cb9c5b86e21fc8c71ee7e5c149045fecc0090acf7ce861a3751e6b596fbc46b` | — | — | UNTESTED（入口窗内未定位/不可达；`W_CALL` 有界0命中 VERIFIED） |
| 7 | `0x4121c` | `03140094` | `e3273d1f91f2cc12b2922e3739cd2bcd2130bebb9b69e859768a9770a27c3fa8` | `0x4115c` | `[0x41140..0x41240) 0x100` `efcc41fe1741df815c40df705c3184719956d07a98acf518abe5abe8830b455f` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 8 | `0x41388` | `a8130094` | `d3cef3ba8ac19d45a7fb3f073a2c5034df2316b450c6a4de25ebb061ebdf26ce` | `0x412f0` | `[0x412c0..0x413c0) 0x100` `63ecd6fd5c9d148223e595933da51ea5d1c145ad8e7a02ebd23e4efe5c257268` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 9 | `0x41778` | `ac120094` | `8933945928e0c467b3b70bb4b1629612b5d67c55bbd0997a7382e47460b7f1c8` | `0x41638` | `[0x41600..0x41780) 0x180` `c8f46763b4db2933dc12175ae12feaf066c5040f938ad5b776265b424f915710` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 10 | `0x418e8` | `50120094` | `42081c970c269c52f55e3ffb047eadee2549c4ea7a2368966557da88ca9ea631` | `0x41638` | `[0x41600..0x41900) 0x300` `effab75a7b8ed97a6ad93207ba05bb2f93fd9134bef4fa1b425dac47948ce36c` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 11 | `0x41bdc` | `93110094` | `fd923d039abab67f781341454bd35d917736d01e0e70c44574c3aedbfb36b385` | — | — | UNTESTED（入口窗内未定位/不可达；`W_CALL` 有界0命中 VERIFIED） |
| 12 | `0x41e08` | `08110094` | `f2d5a9baa0ce46dd403bc515f0d6a1044faeb82fc1d83c219115d4a2a7603194` | — | — | UNTESTED（入口窗内未定位/不可达；`W_CALL` 有界0命中 VERIFIED） |
| 13 | `0x424fc` | `4b0f0094` | `861d7510183ce187cb5299ab7739845a89f4e81773b36fdcb26b77f2abf584f5` | `0x42384` | `[0x42380..0x42500) 0x180` `c7b4112b207be1d45ba996d0834ca10b1a2c4c1847b2fe125bae8d3687593a19` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 14 | `0x4277c` | `ab0e0094` | `216a16ce83d92d68caa67f4d86404c64301e029755bd2a1d88b61735c1e11287` | `0x42678` | `[0x42640..0x42780) 0x140` `21b05ceae253c1333145f10fe90f6a9ddc611cda3bb930c0d295c620af857305` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 15 | `0x42ad4` | `d50d0094` | `f4b8302c8489ca7aacf2f0e3309c0cdee24af193baf011fb30810a635e6a3de5` | `0x42a0c` | `[0x42a00..0x42b00) 0x100` `6c2df9d3d32cef6912e35a59ba827faf6ac34bed9bbb36b8f586f309fecd7ea1` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 16 | `0x42c80` | `6a0d0094` | `9cf2c8b427aecc638eda06f65c4b6826283286e3045a9a4a4aad63090e7afd38` | `0x42be8` | `[0x42bc0..0x42cc0) 0x100` `507bfaec393f3c16bb51d3acd8e72288022dd685388a951c129144f2552eeaeb` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 17 | `0x42d8c` | `270d0094` | `e12ab9ed61dbd5974904ee39a755b12299689f7547db3c985d23dba56204f210` | `0x42cf0` | `[0x42cc0..0x42dc0) 0x100` `6835d64379ce8091a2a264c5adac4d5a5ba4db7ba75156cb7a1d53958815c3e9` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 18 | `0x42f10` | `c60c0094` | `442157674ec8f068f7d878ded1c1f8895a2ba72f3c31f650d49bad3d56e650e3` | `0x42dd8` | `[0x42dc0..0x42f40) 0x180` `7d90c2f79ce52b572783edd0e32060e9b137223a080fbf0f145fb5236e81e90f` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 19 | `0x43408` | `880b0094` | `cfcf74f89ed5e5448a14b1e26d50624a57809060fb1b0bf3facc61f5d472625b` | `0x43240` | `[0x43240..0x43440) 0x200` `1764e256d5ac9218424643acc802e59fd9cd716f598903f6b72fd661a8e66adc` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 20 | `0x43480` | `6a0b0094` | `3563f775003acec960f5e28eae9ff3de1dd1d67e0692c1d7e1ac88b273cb55de` | `0x43240` | `[0x43240..0x434c0) 0x280` `77e86838d640ef15fea678cd9f9e58f2f20e7244357e1fd8d4a4d6ccd4013d8f` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 21 | `0x436e8` | `d00a0094` | `34f92056d63e876f17416c32eca22645ad9487d91526a6027682792a54580f8f` | `0x435b4` | `[0x43580..0x43700) 0x180` `7e0aded1cfadd18d63a0972c202921b3a8730baa87f796a6c20dd05469b414d5` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 22 | `0x438e8` | `500a0094` | `028608b17d00887a11e18805c4617c2f4eb580892f01066f871c918c7223393b` | `0x43850` | `[0x43840..0x43900) 0xc0` `9ee47683f497a6b26306647496aa01e0572c057d876f7a55a0636fdda1b2b391` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 23 | `0x439ec` | `0f0a0094` | `a5e40eaaba8a89d0dc933b5a56f4ed746b267c4a7f0776e29d8704f279accd4f` | `0x43930` | `[0x43900..0x43a00) 0x100` `ddea80c6b53261fd439f8fb9e7efc823a57c04ccdd866bd3bd3894fb93d5874b` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 24 | `0x43b60` | `b2090094` | `0cbf8e6b8abee040456f2366a3dc39f44db56261cdc948d4b1bb9cca98950dda` | `0x43ac8` | `[0x43ac0..0x43b80) 0xc0` `51c941a89fd608e615b7eda0759b90e74fe777f8162063d1d4f41675ac213739` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 25 | `0x43f0c` | `c7080094` | `8ff2bed19408461fb34b9fc21a0714a847cf6f774f129262c38d731ea11886d4` | `0x43eb8` | `[0x43e80..0x43f40) 0xc0` `125493e582ed1a53e1ce90f9cffdefa521f867d06a0d9f1185501d6ced481fa2` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 26 | `0x44430` | `7e070094` | `7ddc6832ae64e6cc5275871c0bded2740a38d7e6372e1270c9bbb9fa4d55d391` | — | — | UNTESTED（入口窗内未定位/不可达；`W_CALL` 有界0命中 VERIFIED） |
| 27 | `0x44c44` | `79050094` | `877d3e021fac9f7686730a22f44eabf00c519f8456e80cb00f09cb224ae1400f` | `0x44a60` | `[0x44a40..0x44c80) 0x240` `d838bb3a3dd40787ea55fc164577e76a54da1b63003fdcd15ea2bcd0b434a8ce` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 28 | `0x45148` | `38040094` | `ce542eed6668bb8c3dfa1386781b469a8fab8aff3f3da1ca0ad6472587b2ec3f` | `0x450dc` | `[0x450c0..0x45180) 0xc0` `347b38ce01a89e57aed38f85f9e972c54f14217ddc54c0bd7608311324540ff8` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 29 | `0x475fc` | `0bfbff97` | `9f576ee3341f060b9e8b1bd3ca4b9b56ea912114b7e3896db49674f7cc459d41` | `0x47588` | `[0x47580..0x47600) 0x80` `5b53c462a9b9e761988689c7d0153d0eec6fab4ccde5eb51f480a9da154e43ba` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 30 | `0x476e8` | `d0faff97` | `43976e5eed9359c064f78ef7f626726c4de5585e321d110334a7e156dc74c390` | `0x47614` | `[0x47600..0x47700) 0x100` `1157969c8718cb6cf169d3a6ecb578eb0eb82075e5f9cff0d4279e483baa41db` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 31 | `0x4d4f8` | `4ce3ff97` | `c1d3a202a30f8ec746d4cc896a5ae07b6dc2b7a77755142775d762cde1227a33` | `0x4d3b8` | `[0x4d380..0x4d500) 0x180` `23c9e382d737b67116da8e322c7a6af8b5650a5aa26f192a96e67c5e8bddfb3a` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 32 | `0x4d5b4` | `1de3ff97` | `656a1393d87f69bc868628e4b265c4e4b29eb46a56d45ae176d7a86188a35f3b` | `0x4d3b8` | `[0x4d380..0x4d5c0) 0x240` `3b52234bba778c3352e72177812f006e153352f7f4790ca8a9beddf15a732d8a` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 33 | `0x4d7b4` | `9de2ff97` | `787bc956c05157b6442d0956a5936610d93ddcae91a422e6e027d86ed7fd2d55` | `0x4d674` | `[0x4d640..0x4d7c0) 0x180` `a579f11960a8d7782fd36dab0690a5defb40d481fb6a342899c2e325ef1d70fe` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 34 | `0x4d994` | `25e2ff97` | `4dc569f2bc0f95caf3604553ea6f16e4d7e18398c61c67a3087466970a562f07` | `0x4d854` | `[0x4d840..0x4d9c0) 0x180` `db0f891073b2a80d44f2a18e3fd5bea7cc46becc0336525af375176aa1eeb264` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 35 | `0x4da50` | `f6e1ff97` | `52aba8c0957774c32dd74e4507b72ee2688638e6b49c2aaac5a10932b17a28e5` | `0x4d854` | `[0x4d840..0x4da80) 0x240` `9571a5a924ea0b2c5a0d4cb66406fdd2e3a632624e1f628f39390e15b026c56a` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 36 | `0x4dc50` | `76e1ff97` | `67b9ce37355839d40ecb1fbb29a099c358f7e972c73f77b8bc69ac225e25b1f6` | `0x4db10` | `[0x4db00..0x4dc80) 0x180` `e230b11b1307f3963d622995dc4a8656d889a1b0a6ca763e169a8c5557b9c79e` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 37 | `0x4de3c` | `fbe0ff97` | `ed3ae0b585039a688283c2397754a8c8d20dd76f48c59d50d32d4fada75e9bc5` | `0x4dcf0` | `[0x4dcc0..0x4de40) 0x180` `e8ef9947f5c33f3af5a9d978d17881d86b4c69b5c06e262eb0775e9161d7003d` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 38 | `0x4e03c` | `7be0ff97` | `67614010ada606616195af521d1faeeef3a34c7b061c621a63f27a6eeeea9087` | `0x4def0` | `[0x4dec0..0x4e040) 0x180` `641121669b41c6edbcce62b56e4892217f232bb06101d1671fbb9f74af1dbb49` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 39 | `0x4e2b4` | `dddfff97` | `0c96bc60a2c5d7bcd8528e2259920e88ae622721cbee3e393fb6dab2e982faf2` | `0x4e0f0` | `[0x4e0c0..0x4e2c0) 0x200` `4a3d8bed49e23fd8b59dadaf3d867b0840707cb8273689fcb1f946d47b0a9415` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 40 | `0x4e494` | `65dfff97` | `f81d3ef889d1bc38c373f0bef3135b76b3b45e1dd67cedb70f2c483b1c597ebc` | `0x4e354` | `[0x4e340..0x4e4c0) 0x180` `d5136e31e14a6c900d6819f1c9aeb73bebbd604bb6b03b5168a6af61597c1e5f` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 41 | `0x4e550` | `36dfff97` | `ebca940018e40213d5ab6f7c30404bc92c1ecd6721e654c4a6bfeb985342bb28` | `0x4e354` | `[0x4e340..0x4e580) 0x240` `f075915db94d5700771172ac61b02a7c8008deec29477d842f81879e6c514820` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 42 | `0x4e73c` | `bbdeff97` | `a113215bd5b6120d4ce90c34567f573cf2ca727919d7a80eb6340c736915f006` | `0x4e5fc` | `[0x4e5c0..0x4e740) 0x180` `2020fcac11d9a9112093a3ac9f836f9b3b37ac7388eeac6f62ea6fc21b0bc308` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 43 | `0x4ee3c` | `fbdcff97` | `e8c86f76b3c78402f84ba41ff144e7ad0a9d0b906320faba15b845dcbb84a789` | `0x4ed38` | `[0x4ed00..0x4ee40) 0x140` `b4727b1cbe4517d0d5a5ce751ce4823c69657d22ed9abafbad2e674f96210f97` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 44 | `0x4f168` | `30dcff97` | `c1d8a29d24eaf5bfab8abf78c2b236ec74e1aa00edef9bafffa64466d6974927` | `0x4ef64` | `[0x4ef40..0x4f180) 0x240` `6a13953f4b1a798419319efd27fb46799bb63465fb97f5ca166cce2be1014816` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 45 | `0x4fa48` | `f8d9ff97` | `db0c0fda6a99613a54a45ebc4c37af1c12ad0c57ebb09bb5ad0a124f0a570284` | `0x4f918` | `[0x4f900..0x4fa80) 0x180` `f5e9604877fbfbb7747a9e62f20ad8d1e8018790f7aec259000f5740f8e72fc0` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 46 | `0x4fd94` | `25d9ff97` | `30cb6cd4a2913da732370018bdfd97b686cb8d5d072dd8ec21148c7492ae1241` | `0x4fc78` | `[0x4fc40..0x4fdc0) 0x180` `a85c5010b45f1e7121f1cce0916c9853434a2384c793808683a06e20fb796add` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 47 | `0x51798` | `a4d2ff97` | `9ffefaff1fdc05e0e951151c58dab1d9e8ef20091107a914af01439e7f776615` | `0x51640` | `[0x51640..0x517c0) 0x180` `3b7670a5d2e7d33beaf559ad33f46538ac32d1cb7742ad4f646dc89d3016da9c` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 48 | `0x519c8` | `18d2ff97` | `382e5e8d02ff532f24288734fe9797dd9b874d00ad57642ddff486fa589e7e95` | `0x517ec` | `[0x517c0..0x51a00) 0x240` `ac70327581526900a2411cc0b8616eabef8ace3c602e370ece557365d48f4bd4` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 49 | `0x51bb4` | `9dd1ff97` | `e5f5c8a85dfe0b8230f20cf1d19188e5e4c44857e3b47deaa3f08e52d5f2bdf4` | `0x51a8c` | `[0x51a80..0x51bc0) 0x140` `f81ce9db10731e3cdb3672b70095935fa37b2d60639cf03f3f17418f1d08a5db` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 50 | `0x51ddc` | `13d1ff97` | `28ddfc0cadc8d00ca8ec0fe2b3ea1a7602905aa4be06f862500c4fdc3bf4fa1a` | `0x51c88` | `[0x51c80..0x51e00) 0x180` `c49035924e4c83113eb893a1fe76d4887ff1131f3c58fc550557eeddb6d8af96` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 51 | `0x52178` | `2cd0ff97` | `bab68ab6b922f8a8be380b52f07ee7a4532c4c42e4feea97bc63e79fc157b581` | — | — | UNTESTED（入口窗内未定位/不可达；`W_CALL` 有界0命中 VERIFIED） |
| 52 | `0x523e4` | `91cfff97` | `a346efd6f2e51d217493ae88e1ca6a821ed23105557de2a30de20a36f5208b68` | `0x522f8` | `[0x522c0..0x52400) 0x140` `910bd396b629fc35af8ff3b952d796b848a2fb3f2c7319af1db697094052ba38` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 53 | `0x52884` | `69ceff97` | `9f950d79b3dbb82b66cdc5d9126db98628aa838022c56c489ca304032b122d00` | `0x52764` | `[0x52740..0x528c0) 0x180` `f4ef4d96871483f3ce0839dc2471bbc3f18d91af11cfad1780ab93f43b3e67c3` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 54 | `0x5371c` | `c3caff97` | `4eb7fda6e98aab8235fe8739f247de7ddbc8b079c733e657b939681f6e5afde4` | `0x53488` | `[0x53480..0x53740) 0x2c0` `26956600c5221d80deb068e18d128a9224992c3ae2707cedf9dc01730b83dabe` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 55 | `0x54460` | `72c7ff97` | `d5069f32eb7c89abea9d80c7f921b65a19c6330fa0c45e32f2ef4b4d19f664bd` | `0x54354` | `[0x54340..0x54480) 0x140` `b81418bbe7c58cf07d369b6da148e3b39af6ccf8d30885cd4a678a6505632645` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 56 | `0x54998` | `24c6ff97` | `08aff2b5ef14d3746eba168e5e936ae3e4273d5cd8009ea24bb3242156cf71ab` | `0x546c8` | `[0x546c0..0x549c0) 0x300` `8c7204813b9207e10a66ed5263d01ff1537f5c1316f4f2cfb647a271d644a136` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 57 | `0x54fe0` | `92c4ff97` | `3f19b2a25883408213e81774b9fab0b6c4f04e4a68054eea19c0a709a2196d48` | `0x54ed4` | `[0x54ec0..0x55000) 0x140` `41eeb31eec30d19a3ecf7b020331065f4561ba915cb49343e56fbfe42571e9d4` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 58 | `0x55380` | `aac3ff97` | `b1639907a0d085b48499a7303c287f37104a03d9ff14c13f37abc94aea176cc9` | `0x55248` | `[0x55240..0x553c0) 0x180` `ca6e41499d14dd31d05ef76e0ef5221224aec4df1223b4d5402c5b4726b8a79e` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 59 | `0x55de8` | `10c1ff97` | `77604c76d866f6fba618df957fc9f6bcad95c5d917336ad3b426c0cf6156c075` | `0x55ce8` | `[0x55cc0..0x55e00) 0x140` `00a50f2baeb43c1f155e9ef7a7c9c84b4ccaa70498ce8dcfd2165f77f490065e` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 60 | `0x56298` | `e4bfff97` | `09d1715cbfc0e94529ec15789afcf78906b0aee9b21c7a830d90b338b6065935` | `0x56120` | `[0x56100..0x562c0) 0x1c0` `88ff6bd1e082b144021b54e11f86ecf1e695e1b12a9ec81c877b2051564d0e50` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |
| 61 | `0x56a64` | `f1bdff97` | `7d32a74ca6bf31cad7d20ef509bd6669b3ef0928d07a3ea05b10918990ac3b97` | `0x56950` | `[0x56940..0x56a80) 0x140` `58cb702a3f4791d0b050ff508d5d6e14fefd1a5251c1b4d86a2e333787346d6f` | VERIFIED（入口层有界0命中）/ UNTESTED（`x0` 运行期值） |

已闭合参照（不计入上表 61 处）：`0x47acc` `d7f9ff97` `bl #0x46228`，`W_CALL [0x47a80..0x47b80) 0x100` SHA256 `7ecfa7751cadf7064e3100f3e48bd0021684af593f08ca7eb5d9ed41709566c2`，`0x47ac4 c0000090 adrp x0,#0x5f000` + `0x47ac8 00601891 add x0,x0,#0x618` ⇒ `x0=0x5f618`（非 `0x81000`，VERIFIED；复核同 `docs/336` S8）。

## §4 关键指令逐条证据与形态分布

| @VA | 原始字节 | 反汇编 | ≤`0x400 B` 窗 SHA256 | 分级 |
|---|---|---|---|---|
| `0x46228` | `fd7bb8a9` | `stp x29, x30, [sp, #-0x80]!` | `489f3d10868913c8c4186b247e828095fd850b40efe4a9f0a8c75a9a43869b7d`（`[0x46200..0x46400)`） | VERIFIED（被调函数入口，复核同 `docs/336` S4） |
| `0x46238` | `f30300aa` | `mov x19, x0` | 同上 | VERIFIED（`x19` 来自调用方 `x0`） |
| `0x41bd8` | `e00313aa` | `mov x0, x19`（`none` 调用点前序） | `fd923d039abab67f781341454bd35d917736d01e0e70c44574c3aedbfb36b385`（`W_CALL [0x419c0..0x41dc0)`） | VERIFIED（前序运行期寄存器；入口层 UNTESTED） |
| `0x41bdc` | `93110094` | `bl #0x46228`（`none` 调用点） | 同上 | VERIFIED（有界0命中）/ UNTESTED（`x0` 运行期值） |
| `0x5212c` / `0x52134` | `60000090` / `60000090` | `adrp x0, #0x5e000`（与 `0x52178` 间有 `0x52160 ret` 分隔） | `bab68ab6b922f8a8be380b52f07ee7a4532c4c42e4feea97bc63e79fc157b581`（`W_CALL [0x51f40..0x52340)`） | VERIFIED（`0x81000` 0 命中）/ CONFLICT（非 `0x52178` 可达前序） |
| `0x52178` | `2cd0ff97` | `bl #0x46228`（唯一 `adrp #0x5e000` 调用点） | 同上 | VERIFIED（有界0命中）/ UNTESTED（`x0` 运行期值，入口窗内未定位） |
| `0x41080` | `e00319aa` | `mov x0, x25`（`E=0x40f80` 窗内 `BL` 不可达，入口层 UNTESTED） | `0cb9c5b86e21fc8c71ee7e5c149045fecc0090acf7ce861a3751e6b596fbc46b`（`W_CALL [0x40e80..0x41280)`） | VERIFIED（`W_CALL` 有界0命中）/ UNTESTED（入口层） |
| `0x41084` | `69140094` | `bl #0x46228` | 同上 | VERIFIED（有界0命中）/ UNTESTED（`x0` 运行期值） |
| `0x418e4` | `e00317aa` | `mov x0, x23`（路径不敏感常量候选 `0x0` 的来源，非静态闭合） | `42081c970c269c52f55e3ffb047eadee2549c4ea7a2368966557da88ca9ea631`（`W_CALL [0x416c0..0x41ac0)`） | VERIFIED（有界0命中）/ UNTESTED（路径合流值） |
| `0x418e8` | `50120094` | `bl #0x46228` | 同上；`W_FUNC [0x41600..0x41900) 0x300` `effab75a7b8ed97a6ad93207ba05bb2f93fd9134bef4fa1b425dac47948ce36c` | VERIFIED（有界0命中）/ UNTESTED（`x0` 运行期值） |
| `0x40238` | `fc170094` | `bl #0x46228`（窗内无可达入口锚点） | `0110b86fea32a063b42bf2d250851b9cf5a4ca80e0359d157915ed851d5a50e3`（`W_CALL [0x40000..0x40400)`） | VERIFIED（有界0命中）/ UNTESTED（入口层） |
| `0x44430` | `7e070094` | `bl #0x46228`（窗内无可达入口锚点） | `7ddc6832ae64e6cc5275871c0bded2740a38d7e6372e1270c9bbb9fa4d55d391`（`W_CALL [0x44200..0x44600)`） | VERIFIED（有界0命中）/ UNTESTED（入口层） |

55 处可达入口锚点 `E→BL` 的 `x0` 形态分布（路径不敏感线性追踪，均非 `0x81000`）：栈帧 `ldp x0,…,[sp,#0x10]` 恢复 15 处；运行期内存加载 `[x0/x1/x2/x19/x20 + 0x18/0x28/0x30/0x40/0xd0]` 29 处；`BL` 返回值（`0x45c70` 9 处、`0x53420` 1 处）10 处；路径不敏感常量候选 `0x0` 1 处（实为分支合流伪闭合，UNTESTED）。另 6 处入口锚点窗内未定位/不可达（UNTESTED；**补注（docs/341）：`docs/338` 单起点线性反汇编方法受限，6 处入口锚点已由 `docs/341` 在 ≤`0x400 B` 扩窗内全部定位，0 命中；`0x52178` 可达路径经 `0x52118→0x52184→0x5218c→0x5216c`，不经 `0x5212c/0x52134`，其间 `0x52160 ret` 分隔**）。

静态表复核（`s2_verify.out.txt`）：`0x5e3a0`、`0x5f458`、`0x5f478`、`0x5f498` 各 `0x40 B` 全 0，SHA256 均 `f5a5fd42d16a20302798ef6ed309979b43003d2320d9f0e8ea9831a92759fb4b`，无 `0x81000`；`[0x81000..0x81040)` 同为全 0（同 SHA，仅静态字节，不命名业务语义）。

## §5 结论、门禁与唯一下一步

- **60 处未闭合入口是否有静态引入 `0x81000`：无（0 处）**（**计数定义勘误（docs/338 §1 R11-1 / docs/341）：`docs/336` §5/§6 的「29+30+1=60」漏 1 处 `none` `0x41bdc`，未闭合实为 61 = 60 核心 + 1 `none`；`0x5212c/0x52134` 与 `0x52178` 间有 `0x52160 ret` 分隔，非可达前序；docs/341 已定位 6 处入口锚点，均 0 命中**）。连同额外收口的 1 处 `none`（共 61）+ 1 处已闭合 `0x5f618`（共 62），全部 `W_CALL` 窗 8 B/4 B `0x81000` 字面量 0 命中、`ADRP #0x80000` 0 命中、指令立即数/字面量 `0x81000` 0 命中；55 处可达 `W_FUNC` 窗与 `E→BL` 计算常量 0 命中。结论限于同等 `STATIC ONLY` / ≤`0x400 B` 口径：**VERIFIED 未见静态引入 `0x81000` 的写链**；运行期入口对象身份与 6 处未定位入口层维持 **UNTESTED**，不可据此排除运行期取 `0x81000`。
- **`0x81000` 总判定不变**：结合 `docs/333` 已 VERIFIED 的 `0x4ce88 x20=0x740490+(w0-1)*0x230` 对任意整数 `w0` 不可能等于 `0x81000`，`0x81000` 仍**不可静态闭合**；不命名业务语义、不强行闭合。
- **222/1 与 G4 门禁无变化**：**222 排他 / 1 有界未证达（`0x1803ba0`）**；`0x1fdd3/0x1fdd4` 运行时写入 **NOT VERIFIED**、持久化/菜单归属 **NOT VERIFIED**、业务命名 **INFERENCE**、**G4 BLOCKED**；`0x1800f80` 运行期 `x0` 绑定 **UNTESTED**；真机 **NOT TESTED**。
- **唯一下一步**：在同等 `STATIC ONLY` / ≤`0x400 B` 口径下，对 61 处未闭合调用点中 6 处入口锚点窗内未定位/不可达者（`0x40238`、`0x41084`、`0x41bdc`、`0x41e08`、`0x44430`、`0x52178`）扩大有界入口锚点定位（仍限于 ≤`0x400 B` 窗，逐窗给 SHA256），确认其一层入口是否同样不引入 `0x81000`；在此之前维持 **222 排他 / 1 有界未证达** 与 **G4 BLOCKED**。
- **有界范围与负结果边界**：本轮仅覆盖 `[0x40000..0x5c000)` 内 `BL→0x46228` 目标枚举、62 个 `W_CALL` ≤`0x400 B` 窗、61 处的 ≤`0x100 B` `x0` 前序追踪与 ≤`0x400 B` 局部入口锚点/可达性/符号传播、55 个 `W_FUNC` ≤`0x400 B` 窗、四个静态表各 `0x40 B` 字节；未做全镜像无界 CFG、跨函数无界数据流、运行期内存或真机取证。所有 0 命中与「不可引入」结论限于有界口径，**不等价于运行期不存在**。
