#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Local interactive Web viewer for the v5 waveform-core injection.

SCOPE: EMULATOR ONLY / HOST OVERLAY PREVIEW. Real X-H2S NOT TESTED.
Never touches a real camera, real SD card, firmware/DAT originals, or flashing
paths. Only reads verified inputs and writes inside
E:/AIWorkspace/cache/tmp/wave_gui_v5/.

Python stdlib + Pillow only. Default: http://127.0.0.1:49773
"""
import argparse
import collections
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path("E:/AIWorkspace/cache/tmp/wave_gui_v5").resolve()
ASSETS = ROOT / "assets"
RUNS = ROOT / "runs"

EMU = "E:/AIWorkspace/wave_ascii/emu-wave/fujimod-emulator.exe"
CAM = "E:/AIWorkspace/cache/tmp/wave_bridge/step4_smoke/camera_vg_smoke.json"
PATCH = "E:/AIWorkspace/cache/tmp/wave_core_v5/patch_v51_combo_v5core_g3.toml"
GOLDEN = "E:/AIWorkspace/cache/tmp/wave_core_v5/tools/golden_v5_c_pass1.rgba"
EXPECT_PATCH_SHA = "69052f042c978624ae310549608571a11acdbe31083a827080d21021b2bae732"
DUMP = (
    "0x6100000:1193688;0x6300000:716708;0x63aefa4:46616;"
    "0x1b000100:24;0x1b000120:32;0x1b000180:36;0x1b000240:48;"
    "0x6800000:16;0x4fb6990:8"
)
W, H = 1062, 281
OX, OY, OW, OH, ZOOM = 723, 182, 233, 50, 4

ALLOWED_ASSETS = {
    "seed.png", "v5_golden.png", "v5_panel_zoom.png", "snapshot_backdrop.png",
    "emulator_g3_canvas.png", "emulator_panel_zoom.png", "diff_seed_v5.png",
    "manifest.json",
}
RUN_ID_RE = re.compile(r"^run_\d{8}_\d{6}_[0-9a-f]{4}$")
ALLOWED_RUN_FILES = {
    "emulator_g3_canvas.png", "emulator_panel_zoom.png", "snapshot_backdrop.png",
    "diff_emu_vs_golden.png", "stdout.log", "meta.json",
}
RUN_LOCK = threading.RLock()

# Minimal static whitelist of the 35 official X-H2S physical control IDs from
# catalog/bodies/xh2s/controls.json (fujimod source snapshot). Read-only metadata
# for the WEB MOCKUP shell; no emulator command line reads this table.
CONTROLS_XH2S = {
    "ael_button": "AEL 曝光锁定按钮",
    "af_on_button": "AFON 自动对焦启动按钮",
    "aperture_ring": "镜头光圈环",
    "battery_chamber_cover_latch": "电池仓盖锁扣",
    "battery_latch": "电池锁扣",
    "bluetooth_button": "蓝牙按钮",
    "dial_lock_release": "拨盘锁定释放钮",
    "diopter_adjustment_control": "屈光度调节旋钮",
    "disp_back_button": "DISP/BACK 显示/返回按钮",
    "drive_delete_button": "DRIVE/删除按钮",
    "eye_sensor": "取景器眼传感器",
    "fn1_button": "Fn1 功能按钮（顶部）",
    "fn2_button": "Fn2 功能按钮（正面）",
    "fn3_button": "Fn3 功能按钮（正面）",
    "focus_stick": "对焦摇杆（Focus Stick）",
    "front_command_dial": "前指令拨盘",
    "iso_button": "ISO 感光度按钮",
    "lcd_touchscreen": "LCD 液晶屏 / 触摸屏",
    "lens_release_button": "镜头释放按钮",
    "memory_card_slot_cover_latch": "存储卡插槽盖锁扣",
    "menu_ok_button": "MENU/OK 菜单/确认按钮",
    "mode_dial": "模式拨盘",
    "movie_recording_button": "视频录制按钮",
    "playback_button": "回放按钮",
    "power_switch": "ON/OFF 电源开关",
    "quick_menu_button": "Q 快捷菜单按钮",
    "rear_command_dial": "后指令拨盘",
    "secondary_monitor_backlight_button": "副屏背光按钮",
    "selector_down_button": "选择器下按钮",
    "selector_left_button": "选择器左按钮",
    "selector_right_button": "选择器右按钮",
    "selector_up_button": "选择器上按钮",
    "shutter_button": "快门按钮",
    "view_mode_button": "VIEW MODE 取景模式按钮",
    "wb_button": "WB 白平衡按钮",
}


BUNDLED_PY = Path(
    "E:/AIWorkspace/.dsh/dsh-runtimes/dsh-next-primary-runtime/dependencies/python/python.exe"
)


def ensure_pillow():
    try:
        from PIL import Image
        return Image
    except ImportError:
        # System Python may lack Pillow while bundled DSH Python 3.12 has Pillow 12.3.0.
        # Re-exec once under the bundled interpreter so `python server.py` just works.
        if os.environ.get("_WAVE_GUI_V5_PY_REEXEC") != "1" and BUNDLED_PY.is_file():
            env = dict(os.environ)
            env["_WAVE_GUI_V5_PY_REEXEC"] = "1"
            os.execve(str(BUNDLED_PY), [str(BUNDLED_PY), str(Path(__file__).resolve())] + sys.argv[1:], env)
        raise


Image = ensure_pillow()

STATE = {
    "running": False,
    "pid": None,
    "run_id": None,
    "guest_seconds": 8,
    "wall_seconds": 720,
    "start": None,
    "end": None,
    "exit": None,
    "error": None,
    "outputs": [],
    "stats": {},
}
TAILLINES = collections.deque(maxlen=400)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def snapshot_state() -> dict:
    with RUN_LOCK:
        s = dict(STATE)
        s["outputs"] = list(STATE["outputs"])
        s["stats"] = dict(STATE["stats"])
        s["stdout_tail"] = "".join(TAILLINES)[-5000:]
        s["elapsed_s"] = round(
            (time.time() - s["start"] if s["running"] and s["start"]
             else (s["end"] - s["start"] if s["start"] and s["end"] else 0)), 1
        )
    return s


def is_emulator_running() -> bool:
    try:
        p = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq fujimod-emulator.exe", "/NH", "/FO", "CSV"],
            capture_output=True, text=True, timeout=10, encoding="utf-8", errors="replace",
        )
        return "fujimod-emulator.exe" in (p.stdout or "").lower()
    except Exception:
        return False


def kill_tree(pid: int) -> None:
    try:
        subprocess.run(["taskkill", "/pid", str(pid), "/T", "/F"],
                       capture_output=True, timeout=15)
    except Exception:
        pass


def rgba(path: Path, width: int, height: int) -> bytes:
    data = path.read_bytes()
    if len(data) != width * height * 4:
        raise ValueError(f"{path.name}: expected {width * height * 4} B, got {len(data)}")
    return data


def panel_crop(data: bytes) -> bytes:
    return b"".join(
        data[((OY + y) * W + OX) * 4:((OY + y) * W + OX + OW) * 4]
        for y in range(OH)
    )


def zoom(data: bytes, width: int, height: int) -> bytes:
    return Image.frombytes("RGBA", (width, height), data).resize(
        (width * ZOOM, height * ZOOM), Image.Resampling.NEAREST
    ).tobytes()


def diff_bytes(a: bytes, b: bytes) -> tuple[bytes, dict]:
    assert len(a) == len(b)
    out = bytearray(len(a))
    changed = 0
    max_delta = 0
    for i in range(0, len(a), 4):
        d = max(abs(a[i + k] - b[i + k]) for k in range(4))
        if d == 0:
            out[i:i + 4] = bytes((a[i] // 5, a[i + 1] // 5, a[i + 2] // 5, 255))
        else:
            changed += 1
            max_delta = max(max_delta, d)
            out[i:i + 4] = bytes((min(255, 60 + 2 * d), min(255, d), 30, 255))
    return bytes(out), {"changed_pixels": changed, "total_pixels": W * H, "max_delta": max_delta}


def to_png(data: bytes, width: int, height: int, path: Path) -> None:
    Image.frombytes("RGBA", (width, height), data).save(path, format="PNG")


def convert_outputs(run_dir: Path, run_id: str) -> tuple[list[str], dict]:
    outputs: list[str] = []
    stats: dict = {}
    canvas = run_dir / "dump-6100000.bin"
    snap = run_dir / "dump-63aefa4.bin"
    if canvas.is_file():
        try:
            data = rgba(canvas, W, H)
            stats["canvas_sha256"] = sha256(data)
            to_png(data, W, H, run_dir / "emulator_g3_canvas.png")
            to_png(zoom(panel_crop(data), OW, OH), OW * ZOOM, OH * ZOOM,
                   run_dir / "emulator_panel_zoom.png")
            outputs += [
                f"/runs/{run_id}/emulator_g3_canvas.png",
                f"/runs/{run_id}/emulator_panel_zoom.png",
            ]
            golden = rgba(Path(GOLDEN), W, H)
            d, ds = diff_bytes(golden, data)
            to_png(d, W, H, run_dir / "diff_emu_vs_golden.png")
            outputs.append(f"/runs/{run_id}/diff_emu_vs_golden.png")
            stats["diff_emu_vs_golden"] = ds
            stats["equals_v5_golden"] = data == golden
        except Exception as exc:
            stats["canvas_error"] = str(exc)
    if snap.is_file():
        try:
            raw = snap.read_bytes()
            if len(raw) >= 16 + OW * OH * 4:
                payload = raw[16:16 + OW * OH * 4]
                stats["snapshot_header"] = [
                    hex(int.from_bytes(raw[i:i + 4], "little")) for i in range(0, 16, 4)
                ]
                stats["snapshot_payload_sha256"] = sha256(payload)
                to_png(zoom(payload, OW, OH), OW * ZOOM, OH * ZOOM,
                       run_dir / "snapshot_backdrop.png")
                outputs.append(f"/runs/{run_id}/snapshot_backdrop.png")
        except Exception as exc:
            stats["snapshot_error"] = str(exc)
    if (run_dir / "stdout.log").is_file():
        outputs.append(f"/runs/{run_id}/stdout.log")
    return outputs, stats


def worker(proc: subprocess.Popen, run_dir: Path, run_id: str) -> None:
    log_path = run_dir / "stdout.log"
    with log_path.open("w", encoding="utf-8", errors="replace") as log:
        assert proc.stdout is not None
        for line in proc.stdout:
            text = line.decode("utf-8", errors="replace") if isinstance(line, bytes) else line
            TAILLINES.append(text)
            log.write(text)
            log.flush()
    try:
        rc = proc.wait(timeout=30)
    except subprocess.TimeoutExpired:
        kill_tree(proc.pid)
        rc = -9
    outs, stats = convert_outputs(run_dir, run_id)
    meta = {
        "scope": "EMULATOR ONLY / HOST OVERLAY PREVIEW. Real X-H2S NOT TESTED.",
        "run_id": run_id, "exit": rc, "pid": proc.pid,
        "outputs": outs, "stats": stats,
    }
    (run_dir / "meta.json").write_text(
        json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    outs.append(f"/runs/{run_id}/meta.json")
    with RUN_LOCK:
        STATE["running"] = False
        STATE["pid"] = proc.pid
        STATE["end"] = time.time()
        STATE["exit"] = rc
        STATE["outputs"] = outs
        STATE["stats"] = stats


def start_run(guest: int, wall: int) -> tuple[int, dict]:
    with RUN_LOCK:
        if STATE["running"]:
            return 409, {"error": "A viewer emulator run is already in progress."}
        if is_emulator_running():
            return 409, {"error": "Another fujimod-emulator.exe process is already running."}
        for p in (EMU, CAM, PATCH, GOLDEN):
            if not Path(p).is_file():
                return 500, {"error": f"Required allowlisted file missing: {p}"}
        if sha256(Path(PATCH).read_bytes()) != EXPECT_PATCH_SHA:
            return 500, {"error": "Patch SHA256 mismatch; refusing to launch."}
        RUNS.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d_%H%M%S")
        suffix = hashlib.sha256(f"{time.time_ns()}".encode()).hexdigest()[:4]
        run_id = f"run_{stamp}_{suffix}"
        run_dir = RUNS / run_id
        while run_dir.exists():
            suffix = hashlib.sha256(f"{time.time_ns()}".encode()).hexdigest()[:4]
            run_id = f"run_{stamp}_{suffix}"
            run_dir = RUNS / run_id
        run_dir.mkdir(parents=False, exist_ok=False)
        TAILLINES.clear()
        TAILLINES.append("EMULATOR ONLY / 非真机 / 不可用于刷写\n")
        TAILLINES.append(f"run_id={run_id} guest_seconds={guest} wall_seconds={wall}\n")
        cmd = (
            'export PATH="/e/AIWorkspace/cache/tmp/aarch64_payload/sdcard:'
            '/e/AIWorkspace/wave_ascii/emu-wave:$PATH"; '
            'export FUJIMOD_SMAPH_CPU=1 FUJIMOD_DMP_CPU=1; '
            f'timeout 780 "{EMU}" boot --camera "{CAM}" --patch "{PATCH}" '
            f'--seconds {guest} --wall-seconds {wall} --dump "{DUMP}" '
            f'--output "{str(run_dir).replace(chr(92), "/")}"'
        )
        bash = shutil.which("bash") or "bash"
        try:
            proc = subprocess.Popen(
                [bash, "-lc", cmd],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
            )
        except Exception as exc:
            return 500, {"error": f"Launch failed: {exc}"}
        STATE.update({
            "running": True, "pid": proc.pid, "run_id": run_id,
            "guest_seconds": guest, "wall_seconds": wall,
            "start": time.time(), "end": None, "exit": None,
            "error": None, "outputs": [], "stats": {},
        })
        threading.Thread(target=worker, args=(proc, run_dir, run_id), daemon=True).start()
        return 202, snapshot_state()


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        sys.stderr.write("[viewer] " + (fmt % args) + "\n")

    def _send(self, code: int, body: bytes, ctype: str = "application/octet-stream"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code: int, obj: dict):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"),
                   "application/json; charset=utf-8")

    def do_GET(self):
        path = urlsplit(self.path).path
        if path in ("/", "/index.html", "/fuji"):
            self._send(200, (ROOT / "fuji_shell.html").read_bytes(),
                       "text/html; charset=utf-8")
            return
        if path == "/classic":
            self._send(200, (ROOT / "index.html").read_bytes(),
                       "text/html; charset=utf-8")
            return
        if path == "/dynamic":
            target = (ROOT / "dynamic" / "dynamic.html").resolve()
            if target.is_file() and target.parent == (ROOT / "dynamic").resolve():
                self._send(200, target.read_bytes(), "text/html; charset=utf-8")
            else:
                self._json(404, {"error": "dynamic preview not generated"})
            return
        if path == "/api/status":
            self._json(200, snapshot_state())
            return
        if path == "/api/manifest":
            self._send(200, (ASSETS / "manifest.json").read_bytes(),
                       "application/json; charset=utf-8")
            return
        if path == "/api/actions-controls":
            self._json(200, {
                "scope": "WEB MOCKUP / 仅查看器外壳 · 非官方 fujimod GUI · 非真实相机菜单/UI · EMULATOR ONLY / 真机 NOT TESTED · 不可用于刷写",
                "source": "catalog/bodies/xh2s/controls.json (official fujimod source snapshot)",
                "count": len(CONTROLS_XH2S),
                "controls": CONTROLS_XH2S,
            })
            return
        if path.startswith("/assets/"):
            name = path[len("/assets/"):]
            if name in ALLOWED_ASSETS:
                target = (ASSETS / name).resolve()
                if target.parent == ASSETS and target.is_file():
                    ctype = "application/json; charset=utf-8" if name.endswith(".json") else "image/png"
                    self._send(200, target.read_bytes(), ctype)
                    return
        m = re.fullmatch(r"/runs/([^/]+)/([^/]+)", path)
        if m:
            run_id, name = m.group(1), m.group(2)
            if RUN_ID_RE.fullmatch(run_id) and name in ALLOWED_RUN_FILES:
                run_dir = (RUNS / run_id).resolve()
                if run_dir.parent == RUNS and run_dir.is_dir():
                    target = (run_dir / name).resolve()
                    if target.parent == run_dir and target.is_file():
                        ctype = ("text/plain; charset=utf-8" if name.endswith(".log")
                                 else "application/json; charset=utf-8" if name.endswith(".json")
                                 else "image/png")
                        self._send(200, target.read_bytes(), ctype)
                        return
        self._json(404, {"error": "not found"})

    def do_POST(self):
        path = urlsplit(self.path).path
        if path != "/api/run":
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._json(400, {"error": "bad content-length"})
            return
        if length < 0 or length > 4096:
            self._json(413, {"error": "body too large"})
            return
        raw = self.rfile.read(length) if length else b"{}"
        try:
            req = json.loads(raw.decode("utf-8"))
            if not isinstance(req, dict):
                raise ValueError("body must be object")
            guest = int(req.get("guest_seconds", 8))
            wall = int(req.get("wall_seconds", 720))
            if isinstance(req.get("guest_seconds"), bool) or isinstance(req.get("wall_seconds"), bool):
                raise ValueError("booleans not allowed")
            if not (1 <= guest <= 60 and 10 <= wall <= 780):
                raise ValueError("guest_seconds 1..60, wall_seconds 10..780")
        except Exception as exc:
            self._json(400, {"error": f"invalid parameters: {exc}"})
            return
        code, obj = start_run(guest, wall)
        self._json(code, obj)


def main():
    ap = argparse.ArgumentParser(description="Local v5 waveform-core emulator viewer")
    ap.add_argument("--port", type=int, default=49773)
    args = ap.parse_args()
    if not (1 <= args.port <= 65535):
        ap.error("port out of range")
    for required in (ROOT / "index.html", ROOT / "fuji_shell.html", ASSETS / "manifest.json"):
        if not required.is_file():
            raise SystemExit(f"missing required file: {required}")
    srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    srv.daemon_threads = True
    print(f"EMULATOR ONLY viewer: http://127.0.0.1:{args.port}", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
