#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic read-only offline checker for v5 G3 emulator run directories.

Evidence basis: docs/268 section 3.4, docs/266 section 6.1, docs/256/258/264,
tools/analyze_v5_g3.py and existing run_g3_v5core_c/d/RESULT.md + stdout.log.

Reads only: RESULT.md, stdout.log (final JSON), timing.txt, optional host_parity /
diagnostic text files, and dump-*.bin inside the given run directory. No writes,
no emulator invocation, no camera / SD card / firmware DAT / flashing access.

Scope: EMULATOR ONLY; a PASS here is not real-device (G4) evidence.
"""
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

# docs/268 section 3.4 / docs/266 section 6.1 exact gate values
GOLDEN_CANVAS_SHA = "1758d7ab14952d5a7820f651acb32b3b40346ab9fd10c19d712a4a812c6dc694"
SNAP_HDR_EXPECT = (0x57415635, 1062, 281, 0x400069)
SNAP_LEN_EXPECT = 46616
SNAP_PAYLOAD_LEN = 46600
SNAP_PAYLOAD_SHA = "137b6d09cd17b47a53c0e2b428a4fbce4743106b0f1c3c7c911234750b0f8129"

W, H, CFG, OW, OH = 1062, 281, 0x400069, 233, 50
NEED = OW * 256 * 3 + OW            # 179177
EDGE_OFF = (NEED - OW) * 4          # offset of edges region in dump-6300000.bin
EDGE_ACTIVE_LEN = OW * 2            # 466 B min/max pairs; trailing 466 B are zero
HIST_WORDS = OW * 256
HIST_FULL_SUM = 16711632
SCRATCH_FULL_SHA = "fa11233269373220586fc97e2bc574de1cb2e1178fb53df26502ceefafcda4ea"
EDGES_ACTIVE_SHA = "a89eeceb35dfdb9592352ea747079b97be7b62632f17b74c406ae3af013b8bfc"

# G3.5 six side dumps == v4 combo G3 (docs/258 section 2.2; verified against
# E:/AIWorkspace/cache/tmp/wave_bridge/combo/run_g3_combo/)
SIDE_EXPECT = {
    "dump-1b000100.bin": "392d85dcfb766b34f8c90b681330a45b410439a853c04e5496067eaf34124bd6",
    "dump-1b000120.bin": "66687aadf862bd776c8fc18b8e9f8e20089714856ee233b3902a591d0d5f2925",
    "dump-1b000180.bin": "6db65fd59fd356f6729140571b5bcd6bb3b83492a16e1bf0a3884442fc3c8a0e",
    "dump-1b000240.bin": "731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904",
    "dump-6800000.bin": "374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb",
    "dump-4fb6990.bin": "af5570f5a1810b7af78caf4bc70a660f0df51e42baf91d4de5b2328de0e83dfc",
}
V4_BASELINE = Path("E:/AIWorkspace/cache/tmp/wave_bridge/combo/run_g3_combo")

# docs/264 section 2 / docs/266 section 6.1: run_report wall_seconds/guest_seconds
THROUGHPUT_REF = 101.0
THROUGHPUT_REL_TOL = 0.01           # "~101" band: <= 102.01 host s/guest s
GUEST_TARGET_S = 8.0

V5_TOOLS = Path("E:/AIWorkspace/cache/tmp/wave_core_v5/tools")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def short(s):
    return s if s is None else str(s)


def read_final_json(path):
    """Parse the trailing emulator final-state JSON from stdout.log."""
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8", errors="replace")
    marker = text.rfind("\n{\n")
    candidates = []
    if marker >= 0:
        candidates.append(text[marker + 1:])
    for line in reversed(text.splitlines()[-40:]):
        if line.startswith("{"):
            candidates.append(line)
    for cand in candidates:
        try:
            obj = json.loads(cand)
            if isinstance(obj, dict):
                return obj
        except (ValueError, TypeError):
            continue
    return None


def read_timing(path):
    if not path.is_file():
        return {}
    out = {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def aux_texts(run_dir):
    """Read RESULT.md and any host_parity/diag/verify text outputs (not .py)."""
    texts = []
    for p in sorted(run_dir.iterdir()):
        if not p.is_file():
            continue
        name = p.name
        if name == "RESULT.md" or (
            name.lower().endswith((".txt", ".out", ".md", ".log"))
            and name != "stdout.log"
            and any(tok in name.lower() for tok in ("host_parity", "diag", "verify", "result"))
        ):
            try:
                texts.append((name, p.read_text(encoding="utf-8", errors="replace")))
            except OSError:
                pass
    return texts


def extract_aux_value(texts, kind):
    """Fallback extraction of hist_sum / edges SHA from analysis text only."""
    for name, text in texts:
        if kind == "hist_sum":
            m = re.search(r"\bhist_sum\s*[=:]\s*(\d+)", text)
            if m:
                return int(m.group(1)), name
        elif kind == "edges_sha":
            m = re.search(r"\bedges[^\n]{0,120}?\b([0-9a-fA-F]{64})\b", text)
            if m:
                return m.group(1).lower(), name
    return None, None


class Table:
    def __init__(self):
        self.rows = []

    def add(self, status, item, measured, expect, note=""):
        assert status in ("PASS", "FAIL", "NOT_FOUND")
        self.rows.append((status, item, measured, expect, note))

    def print_all(self):
        w = max(len(r[1]) for r in self.rows)
        for status, item, measured, expect, note in self.rows:
            line = f"{status:<9} | {item:<{w}} | 实测={measured} | 判据={expect}"
            if note:
                line += f" | {note}"
            print(line)
        counts = {s: sum(1 for r in self.rows if r[0] == s) for s in ("PASS", "FAIL", "NOT_FOUND")}
        print("-" * 100)
        print(f"COUNTS: PASS={counts['PASS']} FAIL={counts['FAIL']} NOT_FOUND={counts['NOT_FOUND']}")
        overall = "PASS" if counts["FAIL"] == 0 and counts["NOT_FOUND"] == 0 else "FAIL"
        print(f"OVERALL={overall}")
        print("SHA_COMPLETENESS: all expected SHAs are full 64-hex values (待确认完整 SHA: 无)")
        print("SCOPE: EMULATOR ONLY; read-only offline checker; real X-H2S NOT TESTED")
        return overall


def check(run_dir):
    print(f"G3 PASS CHECKER | run_dir={run_dir}")
    texts = aux_texts(run_dir)
    final = read_final_json(run_dir / "stdout.log")
    timing = read_timing(run_dir / "timing.txt")
    rr = (final or {}).get("run_report") or {}
    t = Table()

    # 1. stop_reason
    stop = (final or {}).get("stop_reason")
    if stop is None:
        t.add("NOT_FOUND", "stop_reason", "missing", "guest-time-limit",
              "stdout.log 终态 JSON 未找到 stop_reason")
    elif stop == "guest-time-limit":
        t.add("PASS", "stop_reason", stop, "guest-time-limit", "guest 预算正常收尾")
    elif stop == "wall-clock-limit":
        t.add("FAIL", "stop_reason", stop, "guest-time-limit",
              "宿主墙钟预算先耗尽，网格未收尾；不得把外层 elapsed_s 当 guest 速率")
    else:
        t.add("FAIL", "stop_reason", stop, "guest-time-limit", "非预期终止原因")

    # 2. guest progress (>=8 s or full grid)
    guest = rr.get("guest_seconds")
    if guest is None:
        now = (final or {}).get("now")
        if now is not None:
            guest = float(now) / 1e9
    if guest is None:
        t.add("NOT_FOUND", "guest 推进", "missing", ">= 8 s 或全网格 298422 px",
              "run_report.guest_seconds / now 均缺失")
    else:
        full_grid_seen = False
        raw = run_dir / "dump-6300000.bin"
        if raw.is_file():
            data = raw.read_bytes()
            if len(data) >= HIST_WORDS * 4:
                hist_sum = sum(struct.unpack_from("<%dI" % HIST_WORDS, data, 0))
                full_grid_seen = (hist_sum == HIST_FULL_SUM)
        ok = float(guest) >= GUEST_TARGET_S or full_grid_seen
        t.add("PASS" if ok else "FAIL", "guest 推进", f"{guest:.6f} s",
              ">= 8 s 或 hist_sum=16711632",
              "全网格已覆盖" if full_grid_seen else
              f"距 8 s 差 {GUEST_TARGET_S - float(guest):.6f} s")

    # 3. throughput from run_report only (docs/264 section 1/2)
    wall = rr.get("wall_seconds")
    rpr = rr.get("wall_seconds_per_guest_second")
    if wall is None or guest is None:
        t.add("NOT_FOUND", "吞吐 wall_seconds/guest_seconds", "missing",
              f"<=~{THROUGHPUT_REF:.0f} host s/guest s", "run_report 缺少 wall_seconds 或 guest_seconds")
    else:
        measured = float(wall) / float(guest)
        ratio = measured / THROUGHPUT_REF
        limit = THROUGHPUT_REF * (1.0 + THROUGHPUT_REL_TOL)
        ok = measured <= limit
        cross = ""
        if rpr is not None and abs(float(rpr) - measured) > 1e-6 * max(1.0, measured):
            cross = f"; run_report 自报={rpr}"
        note = (f"ratio_to_101={ratio:.6f}x; wall={wall}, guest={guest}; "
                f"~101 容差上限={limit:.2f}{cross}; "
                f"timing.elapsed_s={timing.get('elapsed_s', 'N/A')} 不计入速率")
        t.add("PASS" if ok else "FAIL", "吞吐 wall_seconds/guest_seconds",
              f"{measured:.10f} host s/guest s", f"<=~{THROUGHPUT_REF:.0f}", note)

    # 4. G3.1 canvas
    canvas_p = run_dir / "dump-6100000.bin"
    if not canvas_p.is_file():
        t.add("NOT_FOUND", "G3.1 canvas SHA", "missing", GOLDEN_CANVAS_SHA)
    else:
        cv = canvas_p.read_bytes()
        got = sha256(cv)
        ok = got == GOLDEN_CANVAS_SHA and len(cv) == 1193688
        note = f"len={len(cv)} B (期望 1193688 B)"
        golden_p = V5_TOOLS / "golden_v5_c_pass1.rgba"
        if not ok and golden_p.is_file():
            g = golden_p.read_bytes()
            fd = next((i for i, (a, b) in enumerate(zip(cv, g)) if a != b), None)
            note += f"; first_diff_vs_golden={fd}"
        t.add("PASS" if ok else "FAIL", "G3.1 canvas SHA", got, GOLDEN_CANVAS_SHA, note)

    # 5-8. G3.2/3/4 snapshot
    snap_p = run_dir / "dump-63aefa4.bin"
    if not snap_p.is_file():
        for tag, exp in (("G3.2 snapshot header", "[0x57415635, 1062, 281, 0x400069] @0x63aefa4"),
                         ("G3.3 payload SHA", SNAP_PAYLOAD_SHA),
                         ("G3.4 snapshot size", "46616 B (16 + 46600)")):
            t.add("NOT_FOUND", tag, "missing", exp)
    else:
        snap = snap_p.read_bytes()
        if len(snap) < 16:
            t.add("FAIL", "G3.2 snapshot header", f"len={len(snap)} B",
                  "[0x57415635, 1062, 281, 0x400069] @0x63aefa4", "头部不足 16 B")
        else:
            hdr = struct.unpack_from("<IIII", snap, 0)
            hdr_ok = hdr == SNAP_HDR_EXPECT
            t.add("PASS" if hdr_ok else "FAIL", "G3.2 snapshot header",
                  "[" + ", ".join(hex(x) for x in hdr) + "]",
                  "[0x57415635, 1062, 281, 0x400069] @0x63aefa4")
        payload = snap[16:16 + SNAP_PAYLOAD_LEN]
        got = sha256(payload)
        t.add("PASS" if got == SNAP_PAYLOAD_SHA else "FAIL", "G3.3 payload SHA",
              got, SNAP_PAYLOAD_SHA, f"payload_len={len(payload)} B")
        size_ok = len(snap) == SNAP_LEN_EXPECT
        t.add("PASS" if size_ok else "FAIL", "G3.4 snapshot size",
              f"{len(snap)} B", f"{SNAP_LEN_EXPECT} B (16 + {SNAP_PAYLOAD_LEN})")

    # 9. G3.5 six side dumps
    passed_side = 0
    for name, expected in SIDE_EXPECT.items():
        p = run_dir / name
        if not p.is_file():
            t.add("NOT_FOUND", f"G3.5 {name}", "missing", expected)
            continue
        got = sha256(p.read_bytes())
        base = V4_BASELINE / name
        if base.is_file():
            eq = p.read_bytes() == base.read_bytes()
            note = f"v4_combo_G3_byte_equal={eq}; len={p.stat().st_size} B"
            ok = got == expected and eq
        else:
            note = "v4 基线目录不可读，仅按 docs/268 完整 SHA 比对"
            ok = got == expected
        if ok:
            passed_side += 1
        t.add("PASS" if ok else "FAIL", f"G3.5 {name}", got, expected, note)
    t.add("PASS" if passed_side == 6 else "FAIL", "G3.5 合计",
          f"{passed_side}/6 PASS", "6/6 PASS",
          "含 dump-1b000240.bin == 731423093939db34ff95164c7f62b5e75ad05df035e3b060a44bf0e3263da904")

    # 10-11. scratch hist_sum / edges SHA (computed from dump; text fallback only)
    scratch_p = run_dir / "dump-6300000.bin"
    hist_sum, edges_sha = None, None
    scratch_src = "dump-6300000.bin"
    if scratch_p.is_file():
        raw = scratch_p.read_bytes()
        if len(raw) >= HIST_WORDS * 4:
            hist_sum = sum(struct.unpack_from("<%dI" % HIST_WORDS, raw, 0))
        if len(raw) >= EDGE_OFF + EDGE_ACTIVE_LEN:
            edges_sha = sha256(raw[EDGE_OFF:EDGE_OFF + EDGE_ACTIVE_LEN])
    else:
        hist_sum, src_h = extract_aux_value(texts, "hist_sum")
        edges_sha, src_e = extract_aux_value(texts, "edges_sha")
        scratch_src = f"analysis text ({src_h or '-'} / {src_e or '-'})"

    if hist_sum is None:
        t.add("NOT_FOUND", "scratch hist_sum", "missing", str(HIST_FULL_SUM),
              f"无 dump-6300000.bin 且分析文本未给出 ({scratch_src})")
    else:
        pct = 100.0 * hist_sum / HIST_FULL_SUM
        t.add("PASS" if hist_sum == HIST_FULL_SUM else "FAIL", "scratch hist_sum",
              str(hist_sum), str(HIST_FULL_SUM),
              f"{pct:.2f}% of full grid; 差={HIST_FULL_SUM - hist_sum}; 源={scratch_src}")
    if scratch_p.is_file():
        got_scratch_sha = sha256(scratch_p.read_bytes())
        t.add("PASS" if got_scratch_sha == SCRATCH_FULL_SHA else "FAIL",
              "scratch 全量 SHA", got_scratch_sha, SCRATCH_FULL_SHA,
              "dump-6300000.bin 全量")
    if edges_sha is None:
        t.add("NOT_FOUND", "edges SHA", "missing", EDGES_ACTIVE_SHA, scratch_src)
    else:
        t.add("PASS" if edges_sha == EDGES_ACTIVE_SHA else "FAIL", "edges SHA",
              edges_sha, EDGES_ACTIVE_SHA,
              f"dump-6300000.bin 有效 {EDGE_ACTIVE_LEN} B min/max 对 (docs/268 称 edges 全量 SHA); 源={scratch_src}")

    # 12. rc words (docs/268 section 3.4)
    for name, addr in (("dump-1b000100.bin", "0x1b00104"), ("dump-1b000120.bin", "0x1b00124")):
        p = run_dir / name
        if not p.is_file() or p.stat().st_size < 8:
            t.add("NOT_FOUND", f"rc {addr}", "missing", "0")
        else:
            val = struct.unpack_from("<I", p.read_bytes(), 4)[0]
            t.add("PASS" if val == 0 else "FAIL", f"rc {addr}", hex(val), "0x0")

    # 13. RESULT.md self-reported conclusion (informational consistency check)
    result_md = next((txt for name, txt in texts if name == "RESULT.md"), None)
    if result_md is None:
        t.add("NOT_FOUND", "RESULT.md 自报结论", "missing", "RESULT: PASS/FAIL (若存在)", "该 run 无 RESULT.md")
    else:
        m = re.search(r"RESULT:\s*(PASS|FAIL)", result_md)
        reported = m.group(1) if m else None
        computed = "PASS" if all(r[0] == "PASS" for r in t.rows) else "FAIL"
        if reported is None:
            t.add("NOT_FOUND", "RESULT.md 自报结论", "missing", computed, "未找到 RESULT: PASS/FAIL")
        else:
            t.add("PASS" if reported == computed else "FAIL", "RESULT.md 自报结论",
                  reported, computed, "与本地逐项判定一致性")
    return t.print_all()


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print("usage: python check_g3_pass.py <run_dir>")
        return 2
    run_dir = Path(argv[1])
    if not run_dir.is_dir():
        print(f"ERROR: run directory not found: {run_dir}")
        return 2
    return 0 if check(run_dir) == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
