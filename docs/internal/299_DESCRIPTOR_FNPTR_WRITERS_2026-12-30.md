# 299 — APP `0x3adaf18` 描述符链节点 `+0x8` 函数指针四流有界写者取证（STATIC ONLY / X-H2S v7.30 / 真机 NOT TESTED）

- 日期：2026-12-30；承接：`docs/297_OS_INDIRECT_CALLS_BOUND_2026-12-30.md` §4 唯一下一步第③项（后续编号口径）；参考 `docs/292_T3_LAZY_OS_BOUNDARY_2026-12-30.md`、`docs/295_OS_BSS_REGISTRY_CLOSURE_2026-12-30.md`、`docs/286_T3_DIRECTORY_TABLE_INTERSECTION_2026-12-30.md`、`docs/295_INDIRECT_REGISTRY_1803B64_2026-12-30.md`。
- 约束：低 CPU、禁止全镜像无界 CFG；只读切片字节 + Capstone 5.0.7 线性反汇编；不跑模拟器、不补丁/打包/写 SD/触真机或原件、不提交或推送 GitHub、不追加 116、不改状态文件/旧文档；**不给出补丁地址或真机动作**。
- 工具链：`C:/Users/Administrator/AppData/Local/Programs/Python/Python313/python.exe` + Capstone 5.0.7；脚本/输出：`E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r26_desc_writers/`。
- 判定标签：`VERIFIED` / `CONFLICT` / `UNTESTED`；所有切片 ≤0x400 B；**有界 0 命中 ≠ 不存在**，BSS 运行期值 **UNTESTED**。
- 目标定义：15 节点 ×0x18 B 静态链 `[0x3adaf18,0x3adb080)`（SHA256 `bc37caee57ff34398409db218ffb20dcf2ee24a870fc1fa3d56efd4fd0e44c8d`，与 docs/297 一致）；节点 `+0x8` 函数指针 VA = `0x3adaf20 + i*0x18`（`i=0..14`，末项 `0x3adb070`）。精确页仅 `0x3ada000` / `0x3adb000`，**排除 mod-2MiB 别名**（`page & 0x1fffff ∈ {0xda000,0xdb000}` 但页基不同者单列剔除）。

## §1 四流精确页引用与 8 B qword 字面量总览（VERIFIED）

| 流 | base / 字节数 | SHA256 | 精确 ADRP 页命中 | 排除 mod-2MiB 别名 | 精确链址 ADR | 链址/页基 8 B qword 命中 | 节点 `+0x8` 写者命中 |
|---|---|---|---:|---:|---:|---:|---:|
| OS | `0x1421000` / 12015376 | `a32a90b7efefaebcf3b9c3f076cb23f82c1f4dda45bf828a024487fc0fb06c16` | 0 | 140 | 0 | 0 | **0** |
| APP | `0x2cca000` / 14843904 | `86c8c9f01ae6840f791bffea050e8442ff9e967b6b7cbbb7f9d8141dd41d764f` | 63 | 100 | 1 | 14 | **0** |
| LAZY | `0x4ff7000` / 14823424 | `835c88113270f440d1b3cc628930eb37169fb17f1b0070c6cb65633337909575` | 0 | 217 | 0 | 0 | **0** |
| PARAM | `0x580000` / 7307744 | `a109cbfecb5e1601678df8e6c1b9724bf21a7da22d010006548767d11b1d39cb` | 0 | 9 | 0 | 0 | **0** |

说明：OS `0x1421000`、APP `0x2cca000`、LAZY `0x4ff7000`、PARAM `0x580000` 四流 SHA256 与 `docs/295_INDIRECT_REGISTRY_1803B64_2026-12-30.md` §2 一致；精确页 ADRP 命中 **仅 APP 63 条**，其余三流均 0。

### §1.1 `ADRP+ADD` 物化与直接 disp 访问的分类结论（VERIFIED）

- 精确 `ADRP` 页 + 同窗 `ADD` 物化**链址**仅 3 条 ADRP 入口（`0x33f7c08`、`0x33f7c24`、`0x33f7c64`）共享同一条 `0x33f7c68 00603c91 add x0,x0,#0xf18` → `0x3adaf18`（`NODE+0x0 node[0]`），随后 `0x33f7c6c bl #0x185d974` 只读登记调用；**0 条物化任何节点 `+0x8` VA**。
- 对 63 条 APP 精确页 ADRP 逐条做 `[pc,pc+0x400)` 前向定值传播（寄存器覆盖/BL 破坏均保守失效），链内 `[0x3adaf18,0x3adb080)` 的直接 disp 读/写事件 **0 条**；全四流 store 驱动反向核查（枚举所有 unsigned-imm LDR/STR/LDP/STP，筛 disp 落入链偏移且回看 ≤0x400 B 精确页 ADRP 基址相同）链内 MEM 命中亦 **0 条**。
- `docs/297` §1.2 的 `0x17b5164 000440f9 ldr x0,[x0,#8]` 与 `0x17b516c 00003fd6 blr x0` 属 OS 经登记表 `+0x10` 解引用后的**间接读/调用**，其指针寄存器无精确页 `0x3ada000/0x3adb000` ADRP 或 qword 字面量来源，故不在本轮直接 disp 命中集合内（读点 VERIFIED，写者 UNTESTED）。
- 8 B qword 命中 14 条**全部**是 APP 链自身 `+0x10` 下一节点链接（值 `0x3adaf30..0x3adb068`，即 `NODE+0x0 node[1..14]`）；指向任一 `+0x8` 函数指针 VA、链首 `0x3adaf18` 或页基的 8 B qword 字面量 **0 条**。
- 精确 `ADR` 命中 1 条：`0x3a730b4 00f83350`（`adr x0,#0x3adafb6`，落 `node[6]+0xe` 非 `+0x8` 对齐节点字段；所在 `[0x3a73090,0x3a730d0)` 含 `stur`/`ldrsw` 等数据样字节，属数据区嵌入字而非可执行代码，**UNTESTED**，不构成写者）。

### §1.2 逐条 APP 精确页 ADRP 命中（VA / 原始字节 / ≤0x400 B 切片 SHA256 / 判定）

切片统一 `[va, va+0x400)`（0x400 B）；`ADRP` 原始字节为 4 B；判定 `VERIFIED` = 精确页命中且窗内无链 `+0x8` 写者，`UNTESTED` = 数据/不可执行区或跨窗间接情形。

| # | ADRP VA | 4 B 原始字节 | Rd | 页 | ≤0x400 B 切片 SHA256 | 窗内链内 MEM | 判定 |
|---:|---|---|---|---|---|---|---|
| 1 | `0x33a59d4` | `a03900b0` | x0 | `0x3ada000` | `79b0345145fb83e6c67565e4e2644ffc0e29fbcb3e6990eefa45d98cfa5fd0ee` | 0 | VERIFIED（无 +0x8 写者） |
| 2 | `0x33a5bdc` | `a13900b0` | x1 | `0x3ada000` | `e0248f5e894f733c57b225f4788ffb19820a56931a4666563792a0c81e044d77` | 0 | VERIFIED（无 +0x8 写者） |
| 3 | `0x33a5c58` | `a03900b0` | x0 | `0x3ada000` | `abcf93c90d19583257197482da5b575e72858e44fc21d0f69a05acb063de6ad1` | 0 | VERIFIED（无 +0x8 写者） |
| 4 | `0x33a5fc8` | `a03900b0` | x0 | `0x3ada000` | `9daab85a277906f77083b67d213bb90d45094e8bb481a06da235740dc0dfcd7a` | 0 | VERIFIED（无 +0x8 写者） |
| 5 | `0x33a6070` | `a0390090` | x0 | `0x3ada000` | `61a99b68d3e1bf628412bd6ba605df2b2a006a0231650ad7f16c21f4a27e6c88` | 0 | VERIFIED（无 +0x8 写者） |
| 6 | `0x33a60bc` | `a0390090` | x0 | `0x3ada000` | `0b251e7428507579d914f3881f545ac9ff13c53f17aab1a7dc068118b1db0389` | 0 | VERIFIED（无 +0x8 写者） |
| 7 | `0x33a610c` | `a1390090` | x1 | `0x3ada000` | `23b240335de0b4b63d77df0684aec197e6fde58b52e6f74a4f77700279052c6f` | 0 | VERIFIED（无 +0x8 写者） |
| 8 | `0x33a616c` | `a1390090` | x1 | `0x3ada000` | `59898a7d005c0c63845920c295792cd089cc56ebf0909de8b2ef22d9d51fd28b` | 0 | VERIFIED（无 +0x8 写者） |
| 9 | `0x33a61c8` | `a0390090` | x0 | `0x3ada000` | `85cd9cde1f37e551c8fffa9e52226e9d33cb8c22270d1c93ac8a2c709f69ba7e` | 0 | VERIFIED（无 +0x8 写者） |
| 10 | `0x33a623c` | `b4390090` | x20 | `0x3ada000` | `f9ebceff3693052792a0f65a0e6fdde3a2abc62494db9c620f0330ce7d8ade36` | 0 | VERIFIED（无 +0x8 写者） |
| 11 | `0x33a62b0` | `b4390090` | x20 | `0x3ada000` | `dcf290dc3e47d8745a778e67a29932d0cb45a1f8317f24508d83f820e22ac7c2` | 0 | VERIFIED（无 +0x8 写者） |
| 12 | `0x33a64a8` | `a0390090` | x0 | `0x3ada000` | `5795bae618bd04bfcc7257802898859de560df85d8ee46778b3b8a2b9b42b9fd` | 0 | VERIFIED（无 +0x8 写者） |
| 13 | `0x33b206c` | `4e390090` | x14 | `0x3ada000` | `ba707fff1a99a8e9e7bc8109ee615ef8a0b00bb29b59cf92298b13bdb0c83565` | 0 | VERIFIED（无 +0x8 写者） |
| 14 | `0x33b207c` | `4f390090` | x15 | `0x3ada000` | `ca0e8b824f5e83bcc56dc7b0c5aa6aa2e517b6d822eeda8ff8f8b2171e4b4286` | 0 | VERIFIED（无 +0x8 写者） |
| 15 | `0x33b7b58` | `143900f0` | x20 | `0x3ada000` | `5c522065bbbf7d1b56f247af4efcf1a33fdf31a31fd53d36eaaadc5d883a9a13` | 0 | VERIFIED（无 +0x8 写者） |
| 16 | `0x33bca80` | `e03800d0` | x0 | `0x3ada000` | `a6c56787eb296b740fc3a350227ca94617ec5444a8062cc5b31137bf1a19a85d` | 0 | VERIFIED（无 +0x8 写者） |
| 17 | `0x33bdd6c` | `e03800b0` | x0 | `0x3ada000` | `9c70ef9275fc727f18964741000da28011a0b3a76977758ce5557c91543e024e` | 0 | VERIFIED（无 +0x8 写者） |
| 18 | `0x33bf434` | `c03800f0` | x0 | `0x3ada000` | `c5b76fbb1f663ae62756d8266c6be508d6617d701fe95d2f7ea5ad85bd529274` | 0 | VERIFIED（无 +0x8 写者） |
| 19 | `0x33c2d28` | `c0380090` | x0 | `0x3ada000` | `52ceb00461eb4bd4427c3c2becb43c38027174766a9e28acfc6a0278dd9184ed` | 0 | VERIFIED（无 +0x8 写者） |
| 20 | `0x33c3c18` | `a03800f0` | x0 | `0x3ada000` | `2e6cedb43d6b92a164e4def2c00843ebc5d0817c25018f6c99546b3aa0bc1b6c` | 0 | VERIFIED（无 +0x8 写者） |
| 21 | `0x33c57e0` | `a03800b0` | x0 | `0x3ada000` | `0e13027e6edf9d3b35489b2d8c83934dfd64f7b76911795f6cb133b255ea1ed6` | 0 | VERIFIED（无 +0x8 写者） |
| 22 | `0x33cc42c` | `603800d0` | x0 | `0x3ada000` | `5c55a6c0e4328e276c6f829b02729540f13ad383f3b809026bfb53d13a9b24dc` | 0 | VERIFIED（无 +0x8 写者） |
| 23 | `0x33d0a08` | `403800d0` | x0 | `0x3ada000` | `122dc7d6b3940626f6c146e7423d1efe5f7f1fa35d7ce39085a75a6b48a97720` | 0 | VERIFIED（无 +0x8 写者） |
| 24 | `0x33de2d0` | `e0370090` | x0 | `0x3ada000` | `b80b581232c0531d8e64e483568aa4ee1acd200c6b4f62570a5cfe203fdc5538` | 0 | VERIFIED（无 +0x8 写者） |
| 25 | `0x33de2dc` | `e0370090` | x0 | `0x3ada000` | `47895652cf49d17fb22d09e17812ad23011f4862315875ffe88a4446cdd71d5a` | 0 | VERIFIED（无 +0x8 写者） |
| 26 | `0x33de2f8` | `e0370090` | x0 | `0x3ada000` | `162bf19a1dd993b1af7842d93d91ba8f13c8b2a30253d2f46936ca5a103c27de` | 0 | VERIFIED（无 +0x8 写者） |
| 27 | `0x33de310` | `e0370090` | x0 | `0x3ada000` | `d8ab5a542b5fde62c1f7aaebde430443f4854d60a483bca764312efda58873d2` | 0 | VERIFIED（无 +0x8 写者） |
| 28 | `0x33de38c` | `e1370090` | x1 | `0x3ada000` | `68b13acabf5525ba2cae26e739293bd01813bbf7125f206201776367ca8166e8` | 0 | VERIFIED（无 +0x8 写者） |
| 29 | `0x33df59c` | `c03700f0` | x0 | `0x3ada000` | `9ca9380137d4382484e507ceb8ad4a13830d9d615138d5dbe03dab1de67daeb4` | 0 | VERIFIED（无 +0x8 写者） |
| 30 | `0x33e246c` | `c0370090` | x0 | `0x3ada000` | `86c852db09b722a6d7dd6968b128787f9d1b07ecb0bd56675611b2a8b7ecadca` | 0 | VERIFIED（无 +0x8 写者） |
| 31 | `0x33e3e48` | `a03700f0` | x0 | `0x3ada000` | `112d86b9ff35621dbadca3294677a0e13ca01a7d4a2681885236a87e8dc2edd0` | 0 | VERIFIED（无 +0x8 写者） |
| 32 | `0x33e56f8` | `a13700b0` | x1 | `0x3ada000` | `1c828ef45b5c34faf17c0a6950503dbb51d9f7ad99bc4de126e855c1ef0e8e13` | 0 | VERIFIED（无 +0x8 写者） |
| 33 | `0x33e5710` | `a13700b0` | x1 | `0x3ada000` | `271ea98f65323e4047b3823b2f3f201eb3f764bc0f0185db835e0bdbd46ad28c` | 0 | VERIFIED（无 +0x8 写者） |
| 34 | `0x33e573c` | `a13700b0` | x1 | `0x3ada000` | `31ac87745279e935a389ed32cbf142502e10b457915226fa4554ebf26056af86` | 0 | VERIFIED（无 +0x8 写者） |
| 35 | `0x33e7f00` | `803700f0` | x0 | `0x3ada000` | `c50a319f5655477ebece10cda200dc30145202f5f147bda59bb5dd25a7ba80e2` | 0 | VERIFIED（无 +0x8 写者） |
| 36 | `0x33e826c` | `803700d0` | x0 | `0x3ada000` | `8191159a25af0e5cd1c750d72a884102295b542d8e011125c8d7447488ddbd20` | 0 | VERIFIED（无 +0x8 写者） |
| 37 | `0x33e8284` | `813700d0` | x1 | `0x3ada000` | `ec440b4a909e65fb8d41e2b0880f79f67698c2341f332a3fa017bf61b6174d63` | 0 | VERIFIED（无 +0x8 写者） |
| 38 | `0x33e828c` | `803700d0` | x0 | `0x3ada000` | `f80d3118414a365ca7997e822a74f6dd2ae40c9f77efbf11395571ef5798c10a` | 0 | VERIFIED（无 +0x8 写者） |
| 39 | `0x33e8394` | `803700d0` | x0 | `0x3ada000` | `6b811a4e46570322fe593f9369d79a3059d8e4c925b9d75574bada0a8439d2b3` | 0 | VERIFIED（无 +0x8 写者） |
| 40 | `0x33e98ac` | `803700b0` | x0 | `0x3ada000` | `f1d363020988bec7832d847ead70a899b173826d9931c5e4d4a0379e3d83e344` | 0 | VERIFIED（无 +0x8 写者） |
| 41 | `0x33f46d4` | `203700d0` | x0 | `0x3ada000` | `4470d19832e85327d0caf6e20f37ae99a26f326ae4fab275b68387762c8e2969` | 0 | VERIFIED（无 +0x8 写者） |
| 42 | `0x33f4bdc` | `353700d0` | x21 | `0x3ada000` | `cd1b53edc91598fa1d7f45da529f3a285933d9c5020d9df8a5c43ba522363b09` | 0 | VERIFIED（无 +0x8 写者） |
| 43 | `0x33f6f3c` | `20370090` | x0 | `0x3ada000` | `79b58080659a2a2bf5cbf6b3d47415ecc4848819e64db4ab026a3647b30583ae` | 0 | VERIFIED（无 +0x8 写者） |
| 44 | `0x33f7c08` | `20370090` | x0 | `0x3adb000` | `df4c64f52db3278827212d2d479f61121cff1fc12fdced22e4220abe6f6e4509` | 0 | VERIFIED（无 +0x8 写者） |
| 45 | `0x33f7c24` | `20370090` | x0 | `0x3adb000` | `d18996ccf85118be927754f79aeec5202756516af204ef4c5028973e1797053a` | 0 | VERIFIED（无 +0x8 写者） |
| 46 | `0x33f7c64` | `003700f0` | x0 | `0x3ada000` | `93f48bce462a5d9f423c7416dd9715c55cfd2f7a08ed415f79f63704312ab52b` | 0 | VERIFIED（无 +0x8 写者） |
| 47 | `0x3402dc4` | `c03600b0` | x0 | `0x3adb000` | `de3fe7cd4e09adcd669ee253328a89c6c20e4316a27565e8f03f1ba1a21b4fb8` | 0 | VERIFIED（无 +0x8 写者） |
| 48 | `0x3407054` | `a0360090` | x0 | `0x3adb000` | `d9bc34a6e2adb0737537fb4a26db63b1f4aa9c04c0119dfbfb2d588e3a176717` | 0 | VERIFIED（无 +0x8 写者） |
| 49 | `0x340706c` | `a0360090` | x0 | `0x3adb000` | `b7627c9bc2a5fa28fdfb0669d959955dc62da9cf12ec171aba5c51184670acba` | 0 | VERIFIED（无 +0x8 写者） |
| 50 | `0x3407084` | `a0360090` | x0 | `0x3adb000` | `9bb74ee279ebe3321b6a23dbe764b026d129d4d5e6c8bb221fa39ac1bacb5161` | 0 | VERIFIED（无 +0x8 写者） |
| 51 | `0x340709c` | `a0360090` | x0 | `0x3adb000` | `5d0b9ddc6964b8548bb0b1a98dddcbe2b1c8b66b80665db6176f50114d69bcb5` | 0 | VERIFIED（无 +0x8 写者） |
| 52 | `0x34071d8` | `a0360090` | x0 | `0x3adb000` | `8cef22b44602bf6ba35e62399949ef3d21a387b95f7f78a2d8c3ab157e711984` | 0 | VERIFIED（无 +0x8 写者） |
| 53 | `0x34071f0` | `a0360090` | x0 | `0x3adb000` | `2c3bd521238353b8895bbf8c42ed0fa97aa5644c073fb903797df096bbe32a3d` | 0 | VERIFIED（无 +0x8 写者） |
| 54 | `0x3407208` | `a0360090` | x0 | `0x3adb000` | `70762f0caf3b384eaec24e9a4f625c1104061dcdfedaaf7c63418d7130b95cc8` | 0 | VERIFIED（无 +0x8 写者） |
| 55 | `0x3407220` | `a0360090` | x0 | `0x3adb000` | `29153badffd90f6410f74fbf317941ed588e6f702f1f04501cc3811cc7c78944` | 0 | VERIFIED（无 +0x8 写者） |
| 56 | `0x340e628` | `603600b0` | x0 | `0x3adb000` | `fb7fd15bc07db7f2feaf3089fc54c5a6539055f243638d4edb1dd8ceeffed8c1` | 0 | VERIFIED（无 +0x8 写者） |
| 57 | `0x340e6b8` | `603600b0` | x0 | `0x3adb000` | `f56ae09bad98c9f22961474ffade69bfdbb2e391947aa6fec41b435e369d6db8` | 0 | VERIFIED（无 +0x8 写者） |
| 58 | `0x3ad9860` | `030000b0` | x3 | `0x3ada000` | `5ff40020860f8d0af09d355fcd038d90d527170bb70c1409b6e00825b548cf93` | 0 | VERIFIED（无 +0x8 写者） |
| 59 | `0x3ad9878` | `030000b0` | x3 | `0x3ada000` | `02ec64ec5726d5da5168c1345a41a66f296a04f5b7a063d3118439256aa81cf4` | 0 | VERIFIED（无 +0x8 写者） |
| 60 | `0x3ad9890` | `030000b0` | x3 | `0x3ada000` | `9769e4704da04eec5b4a1fd28b9c3db1b1cff5a44999a62cef1b0fbe259c4770` | 0 | VERIFIED（无 +0x8 写者） |
| 61 | `0x3ad98a8` | `030000b0` | x3 | `0x3ada000` | `4fa75a41a7d3d2a0ff2fd635ce9245c9972fe9447bbcfb979673863203069f66` | 0 | VERIFIED（无 +0x8 写者） |
| 62 | `0x3ad98c0` | `030000b0` | x3 | `0x3ada000` | `90f7d421bdf36cd1934088f5914fd7768f98a1aa1c04c532fd3c0e8ee59d8c8c` | 0 | VERIFIED（无 +0x8 写者） |
| 63 | `0x3ad98d8` | `030000b0` | x3 | `0x3ada000` | `e1776896d7a78b0468c6e500ad46f18ed9de92160a826fef1da6488a703e8d92` | 0 | VERIFIED（无 +0x8 写者） |

### §1.3 逐条 8 B qword 字面量命中（APP，14 条）

切片统一 `[va-0x100, va+0x300)`（0x400 B）；原始字节为 8 B 字面量。

| # | VA | 8 B 原始字节 | 值 / 类别 | ≤0x400 B 切片 SHA256 | 判定 |
|---:|---|---|---|---|---|
| 1 | `0x3adaf28` | `30afad0300000000` | `0x3adaf30` / NODE+0x0 node[1] | `df103d8d5f347243ef3005fbe1e0f7bb10c7acac48cbbaf206f41ef1722a913b` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 2 | `0x3adaf40` | `48afad0300000000` | `0x3adaf48` / NODE+0x0 node[2] | `725431025f9eb27a355fc63c3a9783b6596d8fd15b5f204a361ad1dfecc218e4` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 3 | `0x3adaf58` | `60afad0300000000` | `0x3adaf60` / NODE+0x0 node[3] | `aa63cd1f1b5d22b1ef8dfd5f1ff1b000ac3fba11cf8c881663f13adfd48598f8` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 4 | `0x3adaf70` | `78afad0300000000` | `0x3adaf78` / NODE+0x0 node[4] | `68f96e9752ba0fb969a87106758dffa1883a2b088d380ee78c208f6f84f24533` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 5 | `0x3adaf88` | `90afad0300000000` | `0x3adaf90` / NODE+0x0 node[5] | `10491e7352aa93b2b2c4bbbf60ea381072ed2edbed242e6d3108293a0a8f97d8` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 6 | `0x3adafa0` | `a8afad0300000000` | `0x3adafa8` / NODE+0x0 node[6] | `f3ebd8976109b0180697c48fe7dffdd5ebec85d71a7f69f7156df466d07155de` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 7 | `0x3adafb8` | `c0afad0300000000` | `0x3adafc0` / NODE+0x0 node[7] | `09af665ef9e908d07579cb775d13fe57aba9b2a6025c97b89171c5015554d86c` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 8 | `0x3adafd0` | `d8afad0300000000` | `0x3adafd8` / NODE+0x0 node[8] | `e611a3802b6f1e10a46a21132f52c4da0138af4ec50e06b99869a0be0edf10c7` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 9 | `0x3adafe8` | `f0afad0300000000` | `0x3adaff0` / NODE+0x0 node[9] | `36bde72c60219b912481d0c3e807cb1f813ef3cb5caef06d6700eb114d2abddf` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 10 | `0x3adb000` | `08b0ad0300000000` | `0x3adb008` / NODE+0x0 node[10] | `1687436b047b9ddb07fe2c00fe9a7da43d258660809397c2490d12dd5b23d039` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 11 | `0x3adb018` | `20b0ad0300000000` | `0x3adb020` / NODE+0x0 node[11] | `27bcfaa801522c584f92f9cd08fbd07712f202cf93b5915b183418c4d93becc4` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 12 | `0x3adb030` | `38b0ad0300000000` | `0x3adb038` / NODE+0x0 node[12] | `81306d513b988ec195fd0f3fae1e3abd3cf523280f4df1b9e1ba72208cd08840` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 13 | `0x3adb048` | `50b0ad0300000000` | `0x3adb050` / NODE+0x0 node[13] | `ad628a09ccac1d9a4a4e8003583ad53de21c9b6a260cfd07cb54c420cfa04af0` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |
| 14 | `0x3adb060` | `68b0ad0300000000` | `0x3adb068` / NODE+0x0 node[14] | `4dd2f4bb840443984a142b97e790ec9db5139253ae77282a5b9facd1a66302cd` | VERIFIED（链自身 `+0x10` 链接，非 `+0x8` 写者） |

### §1.4 排除假阳性的定点复核（VERIFIED）

| 初筛疑似点 | 原始证据（VA / 字节 / ≤0x400 B 或定点切片 SHA256） | 复核结论 |
|---|---|---|
| `0x33a5fc0 add x0,x0,#0xf98`（初筛误报 `0x3adaf98`） | `0x33a5fbc 80bb00d0 adrp x0,#0x4b17000`；切片 `[0x33a5f90,0x33a5fe0)` 80 B SHA `64a2442fc4f3e7340c40332e484e8937d65fad3a13fbfcce5b200c4bd9c59746` | 基页为 `0x4b17000` ⇒ EA `0x4b17f98`，非链 |
| `0x33e56fc add x1,x1,#0x748` 与 `0x33e5740`（初筛误报 `0x3adaf20`） | `0x33e56f8/0x33e5710/0x33e573c a13700b0 adrp x1,#0x3ada000`；切片 `[0x33e56e0,0x33e5760)` 128 B SHA `e442b33ff53069f642616bb73d6e10801140b8212292b87a17eeeee0924c4c92` | `0x3ada000+0x748=0x3ada748`，非链；`0x33e574c ldr w1,[x0,#8]` 读的是 `0x3ada748` 邻域 |
| `0x33e8288 strb w0,[x1,#0xe50]`（初筛误报链读） | `0x33e8284 813700d0 adrp x1,#0x3ada000`；切片 `[0x33e8280,0x33e82c0)` 64 B SHA `ec7f7508a953ca7292a748c175ee34c7a94eaa5e3578eee47689d3d075a6f6eb` | EA `0x3adAe50`，非链 |
| `0x340e56c strb w1,[x0,#0x78]`（初筛误报 `0x3adb078`） | `0x340e564 60c300b0 adrp x0,#0x4c7b000`；切片 `[0x340e540,0x340e580)` 64 B SHA `0f06f037984daca2677abff0265ae629accb71a2c39948647ab98d591d52a4f6` | EA `0x4c7b078`，非链 |
| `0x33f7328 strb w0,[x1,#0xf70]`（初筛误报 `0x3adaf70`） | `0x33f7308 e19f00d0 adrp x1,#0x47f5000` + `0x33f730c 21401391 add x1,x1,#0x4d0` + `0x33f7318 21c84491 add x1,x1,#0x132,lsl #12`；切片 `[0x33f72e0,0x33f7340)` 96 B SHA `16d6d7913e9b313091b08083a917b9a36b9c9143abc4ab77452c7ca5d66c742c` | EA `0x492a440`，非链 |
| `0x33de390 str w0,[x1,#0x710]`（初筛误报 `0x3adafc4`） | `0x33de38c e1370090 adrp x1,#0x3ada000`；切片 `[0x33de38c,0x33de78c)` 0x400 B SHA `68b13acabf5525ba2cae26e739293bd01813bbf7125f206201776367ca8166e8` | EA `0x3ada710`，非链 |
| `0x3a730b4 adr x0,#0x3adafb6` | `[0x3a73090,0x3a730d0)` 64 B SHA `30494c37e06fab9b0790e93f551b35a33e145a7d676a274318f89f36d2846ab1` | 数据样字节，非 `+0x8` 写者；**UNTESTED** |

## §2 静态写者判定：能否覆盖 `+0x8` 函数指针（VERIFIED = 有界 0 命中）

1. **节点 `+0x8` 直接写者命中数 = 0**（四流合计；OS 0 / APP 0 / LAZY 0 / PARAM 0）。§1.1–§1.3 的精确页 ADRP+ADD/disp、store 驱动反向核查、8 B qword 字面量三类检索均无一条 `str`/`stp`/`strb`/`strh` 以 `0x3adaf20 + i*0x18` 为目标地址。
2. **是否可覆盖为 `0x1803b64` 或其他值**：在有界静态范围内 **否（VERIFIED = 有界 0 命中）**。除写者 0 命中外，`docs/295_INDIRECT_REGISTRY_1803B64_2026-12-30.md` §3 已证四流 8 B qword `0x1803b64`、精确 ADRP 页 `0x1803b000`、精确 ADR 均 0；本轮未发现任何把 `0x1803b64` 或他值载入再存至 `+0x8` 的静态路径。**BSS 运行期值仍 UNTESTED；有界 0 命中 ≠ 不存在**。
3. **是否与 `0x32a0b70`（路 2，`0x4c90d08`）/ `0x33f4e14`（路 1，`0x4a5cce8`）的 `w1` 路径相连**：**否（VERIFIED = 有界 0 命中）**。两个 `w1` 槽位于 APP BSS、落盘无字节；精确页 `0x3ada000/0x3adb000` 的链内直接 MEM 命中 0，链 `+0x8` 的 15 个落盘值均为 APP 代码指针（`0x33f7a48/0x33f7af4/0x33f7bb0/0x33f7a10/0x33f79d8/0x33f77fc/0x33f79bc/0x33f794c/0x33f7a64/0x33f79f4/0x33f7a80/0x33f79a0/0x33f7984/0x33f7968/0x33f7848`），与 `w1` 目录索引域无静态连接。
4. **OS 侧读取保持**：`docs/297` §1.2 的 `0x17b5164 ldr x0,[x0,#8]` → `0x17b516c blr x0` 静态读出上述落盘函数指针（首个 `w0==0` 可达 `0x33f7bb0`）；本轮未发现任何在读出前改写这 15 个槽的静态写者。

## §3 对 docs/286 与 P=P2 的明确回答

- **docs/286「两派发器共享任一表/键 = NO」是否仍成立**：**仍成立（VERIFIED，有界静态口径；CONFLICT = 无）**。本轮确认 APP `0x3adaf18` 链 `+0x8` 静态函数指针与 `0x32a0b70`/`0x33f4e14` 的 `w1` 路径之间无静态写者桥接，未新增共享表/键或 `+0x8` 覆写证据。
- **P=P2 升级 / AF 归属**：仍为 **INFERENCE**，本轮未升级；不给出补丁地址或真机动作；在得到直接证据前继续冻结 `P=P2` 升级、补丁与真机动作。

## §4 唯一下一步（冻结态）

若后续获授权开展下一轮有界静态跟进，仅考察：① `0x17b5540` 经函数指针/跨分区（LAZY/PARAM/APP）的间接调用方及其 `x1` 输出槽来源；② 与 APP `0x3adaf18` 节点 `+0x8` 读点 `0x17b5164` 相邻的非精确页/寄存器传递写者（含 OS BSS 运行期写入路径的静态候选），以及 `0x32a0b70`/`0x33f4e14` 两路 `w1` 的 BSS 写者闭包（≤0x400 B 窗口）。在得到直接证据前继续冻结 `P=P2` 升级、补丁与真机动作。本轮不执行上述动作。

## §5 脚本与输出清单（均在 `E:/AIWorkspace/cache/tmp/af_p169a0_static_20261229/r26_desc_writers/`）

- `s1_scan.py` → `s1_scan.json` / `s1_scan.out.txt` / `s1_console.txt`：四流精确页 ADRP、ADR、8 B qword 字面量全扫描，切片 SHA256。
- `s2_precise.py` → `s2_precise.json` / `s2_precise.out.txt` / `s2_console.txt`：63 条精确页 ADRP 的 `[pc,pc+0x400)` 前向寄存器定值传播与链内 MEM 事件。
- `s3_store_driven.py` → `s3_store_driven.json` / `s3_store_driven.out.txt` / `s3_console.txt`：四流 unsigned-imm LDR/STR/LDP/STP 反向 ≤0x400 B 精确页 ADRP 交叉核查。
- `s4_spot.py` / `s4_spot.json` / `s4_console.txt`：7 处定点窗口反汇编与 SHA256 复核。
- `s5_verify_mat.py` / `s5_verify.json` / `s5_console.txt`：精确 `ADRP+ADD` 链址物化与 `0x33f7328`/`0x3a730b4` 定点复核。
- `make_doc.py`：本文件生成器。
- 产物 UTF-8 无 BOM / LF；全程未跑模拟器、未补丁/打包/写 SD/触真机或原件、未提交或推送 GitHub、未追加 116、未改状态文件/旧文档。
