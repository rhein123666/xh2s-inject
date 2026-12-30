# 289 · 动态风景源 + 波形随画面变化：源码核实、宿主预览与官方运行方案（2026-12-30）

> 证据等级：**源码 VERIFIED（静态只读）** + **HOST ALGORITHM PREVIEW（离线复现）**；**EMULATOR UNTESTED / 真机 NOT TESTED**。
> 边界：STATIC/HOST PREVIEW ONLY，X-H2S v7.30 参考；本轮未启动 `fujimod-emulator.exe`，未补丁 v5 core，未改 patch TOML/camera JSON/模拟器二进制，未写 SD/原件，未触真机/刷写路径，未提交或推送 GitHub，未改 `116` 或状态文件；低 CPU。

## 1. 源码核实表（只读快照 `E:/AIWorkspace/2026-12-15-14-25-59/emu-src`）

| # | 核实项 | 源码路径:行号 | 结论 | 等级 |
|---|---|---|---|---|
| 1 | `picture` 解析分发 | `crates/emulator-imaging/src/frame.rs:257-283,327-348` | `""`/`none`→Flat、`bars`→Bars、`video:`/`fifo:`→Live、其余→24/32-bit 未压缩 BMP 路径；live 启动失败退化为彩条 | VERIFIED（静态） |
| 2 | `video:` 语法与格式 | `crates/emulator-imaging/src/frame/live.rs:6-23,66-115,133-185` | `video:avf:N[@WxH[@FPS]]`、`video:lavfi:GRAPH[@WxH[@FPS]]`、`video:PATH_OR_URL[@WxH[@FPS]]`；默认 1080×720@30；`avf:` 仅 macOS AVFoundation | VERIFIED（静态） |
| 3 | `video:` 帧推送方式 | `crates/emulator-imaging/src/frame/live.rs:164-170,200-226,262-305,354-380` | 子进程 `ffmpeg`（`XT5_FFMPEG` 优先，否则 PATH/Homebrew）：`-nostdin -hide_banner -loglevel error -re [-stream_loop -1] -i <in> -an -vf scale=W:H:force_original_aspect_ratio=increase,crop=W:H,setsar=1 -pix_fmt rgb24 -f rawvideo -`；文件循环、URL 不循环；后台读线程只留最新完整帧，模拟器不等待 | VERIFIED（静态） |
| 4 | `fifo:` 语法与帧推送 | `crates/emulator-imaging/src/frame/live.rs:13-17,117-130,204-207,262-305,335-352` | `fifo:PATH@WxH`（尺寸必填，FPS 可选默认 30）；每帧严格 `W*H*3` B 原始 `rgb24`、顶行在前；Unix FIFO 以读写方式打开以支持生产者重启，非 Unix（含 Windows）只读打开普通文件；普通文件到 EOF 后从头重读；逐帧完整 `read_exact`，半帧丢弃 | VERIFIED（静态） |
| 5 | picture 全局链路 | `crates/emulator-cli/src/bin/fujimod-emulator.rs:21-47,160-165,331-333,564,682-706`；`crates/catalog-run-inputs/src/camera.rs:71-91` | `--picture SPEC` / `--picture-ev STOPS` / `--picture-focus N\|N%` 覆盖 camera 描述；actions 支持 `picture`/`picture_ev`/`picture_focus`；`--picture-ev` 限 ±30 stops | VERIFIED（静态） |
| 6 | `overlay_waveform` 入口与采样顺序 | `crates/emulator-xp5-display/src/display.rs:1372-1403,1450-1512,1852-1863` | `FUJIMOD_WAVEFORM=1`（严格 `"1"`）才在 `scanout()` 合成 guest RGBA 后、tally 前调用；`wave_config()` 用 `OnceLock` 一次性读 env（进程内不热变更）；采样在半透明面板底色绘制**之前**，避免面板自身污染波形；`signal_band` 跳过变形黑边 | VERIFIED（静态） |
| 7 | 波形算法细节 | `crates/emulator-xp5-display/src/display.rs:54-95,269-289,724-729,742-850,1309-1317,1577-1620` | 默认 `WaveMode::Luma`、BT.601 `(77R+150G+29B)>>8`；`sample_wave_grid` 把 `w` 列映射到 `ow` 列（`px=x*ow/w`），累加 `ow×256` 直方图（v2 用 `column_weight_q8`+Q8 相邻 bin 插值）；画点 `wy=ire_row(oy,oh,l,255)=oy+oh-1-l*(oh-1)/255`；alpha legacy `min(cnt,24)*10`（cap 250），v2 `(cnt*10/256)`+envelope 边缘 230；绿点 `[70,245,130]`；面板底色 `src*55/100+(51,50,61)*45/100`，边框 `(150,130,70)`，Rec.709 琥珀 EV 线 `(232,181,58)`；layout4 面板 `(w*76/100,h*70/100,w*22/100,h*18/100)` | VERIFIED（静态） |
| 8 | 与 v5 patch 的先后/冲突 | `display.rs:1834-1868`；`docs/88:9`、`docs/252:18-24` | 无直接冲突，属**不同层**：v5 core 在 guest 画布 `0x6100000` 上画固定底图波形；host overlay 在 scanout 读取合成后的 RGBA 再叠加。若同时启用会双重叠加；本轮官方路径**不使用 v5 patch**，仅 host `FUJIMOD_WAVEFORM=1` + 动态 `picture` | VERIFIED（静态链路）；同时启用实跑 UNTESTED |
| 9 | docs/84:31 行号订正 | `display.rs:1861-1863` vs `docs/84:31` | 当前快照 `scanout()` 已扩至 ~3663 行，`overlay_waveform` 定义 `display.rs:1372`、调用 `display.rs:1861-1863`，docs/84 的 `:1038-1141`/`:1108-1110` 为旧快照行号 | VERIFIED（静态） |
| 10 | 官方动态 `picture` 实跑与真机 | — | 本轮未启动模拟器、未跑 `video:`/`fifo:`、未触真机 | **UNTESTED / 真机 NOT TESTED** |

## 2. 动态风景源与宿主预览产物

- 生成脚本：`E:/AIWorkspace/cache/tmp/wave_gui_v5/dynamic/generate_landscape.py`（Python 3.12.14 + Pillow 12.3.0 + numpy 2.3.5，离线可复现）。
- 帧目录：`E:/AIWorkspace/cache/tmp/wave_gui_v5/dynamic/frames/`，**24 帧** `landscape_00.bmp`…`landscape_23.bmp`，1062×281 未压缩 24-bit BMP；清单 `frames_manifest.json` 含逐帧 SHA256 前缀与亮度统计。
- 画面内容：昼夜曝光包络（0.42–1.00）、天空渐变/暖色温、移动太阳与光晕、漂移云带、三层视差山峦、水面波纹与太阳波光；逐帧源亮度均值 **26.41 → 117.09**，波形亮度重心 **26.41 → 117.09**，占用亮度 bin **6921 → 17687**，足以让波形明显起伏。
- FIFO 原始流：`E:/AIWorkspace/cache/tmp/wave_gui_v5/dynamic/landscape_rgb24_1062x281.rgb`（21,486,384 B = 24×1062×281×3，顶行在前，可直接喂 `fifo:PATH@1062x281`）。
- 预览生成器：`E:/AIWorkspace/cache/tmp/wave_gui_v5/dynamic/render_waveform_preview.py`；产物 `E:/AIWorkspace/cache/tmp/wave_gui_v5/dynamic/dynamic.html`（2,643,535 B，91 行，纯内联 CSS/JS，无 CDN），并排显示动态风景帧循环、波形叠加合成帧、layout4 面板 4× 放大，含播放/暂停、上/下一帧、帧滑块、速率与波形开关，明确标签 `HOST ALGORITHM PREVIEW（按官方 overlay_waveform 算法离线复现；非模拟器实跑、非真机）`。

## 3. 官方运行方案（仅文本示例，本轮未执行）

前置门槛（docs/106:124、docs/269:7）：`Win32_Processor.LoadPercentage` **连续 3 次 ≤40%**；`fujimod-emulator.exe` 进程数 = 0；宿主空闲提交内存 **≥10 GiB**；无并行模拟器/构建。当前宿主 CPU 高、可用物理内存约 3.8 GiB，**不满足 boot 前置**。

```sh
# 方案 A（直接复用本轮生成的 rgb24 流；普通文件到 EOF 从头重读，但无 -re 定速）
FUJIMOD_WAVEFORM=1 FUJIMOD_WAVEFORM_LAYOUT=4 FUJIMOD_WAVEFORM_MODE=luma \
  fujimod-emulator.exe boot --camera <X-H2S_7.30_camera.json> \
  --picture "fifo:E:/AIWorkspace/cache/tmp/wave_gui_v5/dynamic/landscape_rgb24_1062x281.rgb@1062x281" \
  --seconds 3 --wall-seconds 240 --output E:/AIWorkspace/cache/tmp/wave_gui_v5/dynamic/run_fifo_wave

# 方案 B（定速循环视频；需先用 ffmpeg 把 24 帧 BMP 编成 landscape.mp4，本轮未生成）
FUJIMOD_WAVEFORM=1 FUJIMOD_WAVEFORM_LAYOUT=4 FUJIMOD_WAVEFORM_MODE=luma \
  fujimod-emulator.exe boot --camera <X-H2S_7.30_camera.json> \
  --picture "video:E:/AIWorkspace/cache/tmp/wave_gui_v5/dynamic/landscape.mp4@1062x281@6" \
  --seconds 3 --wall-seconds 240 --output E:/AIWorkspace/cache/tmp/wave_gui_v5/dynamic/run_video_wave
```

`video:` 其他已核实形式：`video:lavfi:testsrc2=size=640x480:rate=30@1062x281@6`、`video:avf:N@1080x720@30`（仅 macOS）；`fifo:` 在 Windows 上需普通文件生产者或另配命名管道生产端（非 Unix 只读打开，`live.rs:344-351`）。

## 4. 与 v5 固定底图补丁的区别与边界

| 维度 | 官方动态路径（本文） | 本项目 v5 固定底图补丁 |
|---|---|---|
| 风景来源 | `picture` 的 `video:`/`fifo:` 动态帧（host 场景） | 静态底图/固定快照（docs/251、252） |
| 波形绘制 | host `FUJIMOD_WAVEFORM=1` 在 `scanout()` 合成后叠加，逐帧随源帧变化 | guest AArch64 `wave_core v5` 在 `0x6100000` 画布上渲染，快照 46,600 B 保证幂等 |
| 是否改二进制/patch | 否 | 需 core+桥绑定与 `--patch` |

- **HOST ALGORITHM PREVIEW / STATIC+HOST PREVIEW ONLY**：`dynamic.html` 是离线整数算法复现，不是模拟器帧；**EMULATOR UNTESTED**：`video:`/`fifo:` 与 `FUJIMOD_WAVEFORM=1` 的实跑未验证；**真机 NOT TESTED**：波形为 host overlay，不证明 X-H2S 7.30 真机显示波形（docs/88、docs/85）。
- **唯一下一步**：待宿主 CPU 连续 3 次 ≤40%、`fujimod-emulator.exe=0`、空闲提交 ≥10 GiB 后，在隔离窗口按 §3 方案 A 或 B 仅跑一次官方动态 `picture` + `FUJIMOD_WAVEFORM=1` 冒烟，核对 `--output` 帧中波形是否随风景变化；未满足门槛前不启动模拟器、不盲跑、不宣称 G3 PASS 或真机可用。
