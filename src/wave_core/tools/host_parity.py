#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HOST STATIC TEST HARNESS (not compiled, not run, not real hardware).

Pure-Python 1:1 host reference of `wave_core_v4/src/lib.rs` (`wave_render_rgba`).
No Rust toolchain, no ELF, no emulator, no real hardware, no network, no file
writes. Used to produce the deterministic v4 reference RGBA canvas and to
perform byte-for-byte parity checks against a compiled AArch64 dump.

Scope / evidence: L4 CODE (host overlay) / STATIC SOURCE (not compiled, not run,
not real hardware). L1 VERIFIED-DEVICE = 0, L2 VERIFIED-RUN = 0. Real device
control word, RGBA/OSD consumption, channel order and visible waveform are all
L7 UNTESTED / 真机 X-H2S; this harness NEVER proves device visibility.

ABI (unchanged from v3):
    x0=RGBA ptr, x1=width, x2=height, x3=hist_scratch,
    x4=hist_scratch_len (u32 words), x5=config
v4 target: config=0x400069, frame=1062x281, stride=4248 B,
    panel=(723,182,233,50), label=(723,182,96,12), scratch=3*233*256+233
    = 179,177 u32 = 716,708 B (< bridge reserved 3,266,712 B).
format=1 VG_sRGBA_8888 straight R,G,B,A; format 2/3 explicitly refused.
"""

import argparse
import hashlib
import sys

# ---------------------------------------------------------------------------
# Constants transcribed from src/lib.rs (v4)
# ---------------------------------------------------------------------------
W_DEFAULT = 1062
H_DEFAULT = 281
CANVAS_BYTES_DEFAULT = W_DEFAULT * H_DEFAULT * 4          # 1,193,688
CONFIG_V4 = 0x400069
CELLS_V4 = 233
SCRATCH_WORDS_V4 = 3 * CELLS_V4 * 256 + CELLS_V4          # 179,177
SCRATCH_BYTES_V4 = SCRATCH_WORDS_V4 * 4                   # 716,708
BRIDGE_SCRATCH_WORDS = 816_678                            # 3,266,712 B
VG_STRIDE_BYTES = 4248
U32_MAX = 0xFFFFFFFF

BACKDROP_KEEP_Q100 = 55
BORDER_COLOR = (150, 130, 70)
WAVE_LUMA_COLOR = (46, 255, 90)                           # #2EFF5A
LABEL_KEEP_Q100 = 40
LABEL_TEXT_COLOR = (255, 170, 60)
LABEL_W = 96
LABEL_H = 12
LABEL_INSET_X = 3
LABEL_INSET_Y = 2
LABEL_CHARS = 7
LABEL_FONT_W = 5
LABEL_FONT_H = 7
LABEL_FONT_STRIDE = 6

# src/lib.rs:564-572 -- actual source table is 49 B (7 chars x 7 rows),
# while docs/136/137/140 call it "35 B"; see HOST_PARITY_SPEC.md §6.
LABEL_FONT_5X7 = (
    31, 16, 16, 30, 16, 16, 16,  # 'F'
     0,  0,  0, 31,  0,  0,  0,  # '-'
    16, 16, 16, 16, 16, 16, 31,  # 'L'
     0,  0, 14, 17, 17, 17, 14,  # 'o'
     0, 14, 17, 17, 15,  1, 14,  # 'g'
    14, 17,  1,  2,  4,  8, 31,  # '2'
    14, 17, 16, 16, 16, 17, 14,  # 'C'
)

COLOR_MATRIX_COEFFS = (
    (77, 150, 29),  # Rec601
    (54, 183, 19),  # Rec709
    (62, 130, 24),  # Bt2020
)

VECTOR_TARGETS_601_Q12 = ((-692, 2048), (1356, 1716), (2048, -332),
                          (692, -2048), (-1356, -1716), (-2048, 332))
VECTOR_TARGETS_709_Q12 = ((-469, 2048), (1579, 1860), (2048, -188),
                          (469, -2048), (-1579, -1860), (-2048, 188))
VECTOR_TARGETS_2020_Q12 = ((-572, 2048), (1476, 1883), (2048, -165),
                           (572, -2048), (-1476, -1883), (-2048, 188))
VECTOR_TARGETS_Q12 = (VECTOR_TARGETS_601_Q12,
                      VECTOR_TARGETS_709_Q12,
                      VECTOR_TARGETS_2020_Q12)

SIGNAL_TRACE_WEIGHT_Q8 = 128
MAX_TRACE_STEPS = 8


class UnsupportedFormatError(Exception):
    """Raised on OSD format 2/3 (and unconfirmed format 0) pixel-write refusal."""


def build_vector_alpha_lut():
    lut = [0] * 256
    decay = 256
    for i in range(1, 256):
        step = decay // 64
        decay = decay - (step if step > 1 else 1)
        if decay < 0:
            decay = 0
        a = 230 * (256 - decay) // 256
        lut[i] = min(a, 230)
    return tuple(lut)


VECTOR_ALPHA_LUT = build_vector_alpha_lut()

# ---------------------------------------------------------------------------
# Explicitly bounded accessors (mirror src/lib.rs:25-83)
# ---------------------------------------------------------------------------
def get_u8(buf, i):
    return buf[i] if i < len(buf) else 0


def set_u8(buf, i, v):
    if i < len(buf):
        buf[i] = v & 0xFF


def get_u32(buf, i):
    return buf[i] if i < len(buf) else 0


def add_u32(buf, i, v):
    if i < len(buf):
        buf[i] = min(buf[i] + v, U32_MAX)


def get_edge(buf, i):
    return buf[i] if i < len(buf) else (255, 0)


def set_edge(buf, i, v):
    if i < len(buf):
        buf[i] = v


# ---------------------------------------------------------------------------
# Config and pure helpers (mirror src/lib.rs:85-340, 430-486)
# ---------------------------------------------------------------------------
class Config:
    __slots__ = ("mode", "matrix", "log_profile", "layout",
                 "scope_v2", "envelope", "broadcast_ire")

    def __init__(self, mode, matrix, log_profile, layout,
                 scope_v2, envelope, broadcast_ire):
        self.mode = mode
        self.matrix = matrix
        self.log_profile = log_profile
        self.layout = layout
        self.scope_v2 = scope_v2
        self.envelope = envelope
        self.broadcast_ire = broadcast_ire

    @staticmethod
    def from_bits(bits):
        mode = (bits & 0x7)
        if mode not in (0, 2, 3, 4, 5):
            mode = 1  # Luma
        matrix = ((bits >> 3) & 0x3)
        if matrix > 2:
            matrix = 0
        lp = (bits >> 16) & 0x7
        return Config(
            mode=mode,
            matrix=matrix,
            log_profile=lp if lp <= 4 else 0,
            layout=(bits >> 20) & 0xF,
            scope_v2=(bits & (1 << 5)) != 0,
            envelope=(bits & (1 << 6)) != 0,
            broadcast_ire=(bits & (1 << 7)) != 0,
        )

    def __repr__(self):
        return ("Config(mode=%d, matrix=%d, log_profile=%d, layout=%d, "
                "scope_v2=%s, envelope=%s, broadcast_ire=%s)" % (
                    self.mode, self.matrix, self.log_profile, self.layout,
                    self.scope_v2, self.envelope, self.broadcast_ire))


def wave_luma(matrix, r, g, b):
    cr, cg, cb = COLOR_MATRIX_COEFFS[matrix]
    v = (cr * r + cg * g + cb * b) >> 8
    return min(v, 255)


def wave_luma_q8(matrix, r, g, b):
    cr, cg, cb = COLOR_MATRIX_COEFFS[matrix]
    return min(cr * r + cg * g + cb * b, 255 * 256)


def parade_seg(panel_width):
    v = panel_width // 3
    return v if v != 0 else 1


def native_panel_extent(x, y):
    w = 0 if x > 0x27F else ((0x280 - x) & ~1)
    h = 0 if y > 0x1DF else ((0x1E0 - y) >> 1)
    return (w, h)


def waveform_panel_rect(layout, w, h):
    if layout == 1:
        return (w * 15 // 100, h // 2, w * 83 // 100, h - h // 2)
    if layout == 2:
        return (w * 58 // 100, h * 7 // 100, w * 40 // 100, h * 40 // 100)
    if layout == 3:
        return (w * 15 // 100, h * 7 // 100, w * 30 // 100, h * 40 // 100)
    if layout == 4:
        ow = w * 22 // 100
        oh = h * 18 // 100
        return (w - w * 10 // 100 - ow, h * 65 // 100, ow, oh)
    return (w * 15 // 100, h * 7 // 100, w * 83 // 100, h * 75 // 100)


def ire_row(panel_top, panel_h, value, scale_max):
    span = max(panel_h - 1, 0)
    scale = scale_max if scale_max != 0 else 1
    v = value if value < scale else scale
    return panel_top + span - v * span // scale


def column_weight_q8(src_w, out_w):
    if src_w == 0 or out_w == 0:
        return 0
    w = (256 * out_w) // src_w
    return w if w != 0 else 1


def accum_interp_q8(hist, cell, v_q8, weight):
    l0 = v_q8 >> 8
    frac = v_q8 & 0xFF
    high = weight * frac // 256
    low = weight - high
    add_u32(hist, cell + l0, low)
    l1 = min(l0 + 1, 255)
    add_u32(hist, cell + l1, high)


def wave_alpha_q8(cnt_q8, cap, edge, v2):
    if not v2:
        a = min(cnt_q8 // 256, 24) * 10
        return min(a, 250)
    a = min((cnt_q8 * 10) // 256, cap)
    boosted = max(a, 230) if edge else a
    return min(boosted, 230)


def vector_alpha(cnt):
    return VECTOR_ALPHA_LUT[min(cnt, 255)]


def chroma_uv(matrix, r, g, b):
    y = wave_luma(matrix, r, g, b)
    cb_den, cr_den = ((1000, 1000), (1856, 1575), (1962, 1674))[matrix]
    cb_num = 565 if matrix == 0 else 1000
    cr_num = 713 if matrix == 0 else 1000
    u = max(0, min(255, 128 + (b - y) * cb_num // cb_den))
    v = max(0, min(255, 128 + (r - y) * cr_num // cr_den))
    return (u, v)


# ---------------------------------------------------------------------------
# Composition (mirror src/lib.rs:528-642)
# ---------------------------------------------------------------------------
def blend_pixel(rgba, w, x, y, color, a):
    if a == 0 or x >= w:
        return
    i = (y * w + x) * 4
    if i + 3 >= len(rgba):
        return
    set_u8(rgba, i, ((255 - a) * get_u8(rgba, i) + a * color[0]) // 255)
    set_u8(rgba, i + 1, ((255 - a) * get_u8(rgba, i + 1) + a * color[1]) // 255)
    set_u8(rgba, i + 2, ((255 - a) * get_u8(rgba, i + 2) + a * color[2]) // 255)


def dim_backdrop(rgba, w, ox, oy, ow, oh):
    for y in range(oy, oy + oh):
        for x in range(ox, ox + ow):
            i = (y * w + x) * 4
            set_u8(rgba, i, get_u8(rgba, i) * BACKDROP_KEEP_Q100 // 100)
            set_u8(rgba, i + 1, get_u8(rgba, i + 1) * BACKDROP_KEEP_Q100 // 100)
            set_u8(rgba, i + 2, get_u8(rgba, i + 2) * BACKDROP_KEEP_Q100 // 100)


def draw_label(rgba, w, ox, oy, ow, oh):
    lw = min(LABEL_W, ow)
    lh = min(LABEL_H, oh)
    if w == 0 or lw == 0 or lh == 0 or ox >= w or ox + lw > w or len(rgba) < w * (oy + lh) * 4:
        return
    for y in range(oy, oy + lh):
        for x in range(ox, ox + lw):
            i = (y * w + x) * 4
            set_u8(rgba, i, get_u8(rgba, i) * LABEL_KEEP_Q100 // 100)
            set_u8(rgba, i + 1, get_u8(rgba, i + 1) * LABEL_KEEP_Q100 // 100)
            set_u8(rgba, i + 2, get_u8(rgba, i + 2) * LABEL_KEEP_Q100 // 100)
    gx = ox + LABEL_INSET_X
    gy = oy + LABEL_INSET_Y
    glyph_w = LABEL_CHARS * LABEL_FONT_STRIDE - 1  # 41 px
    if gx + glyph_w > ox + lw or gy + LABEL_FONT_H > oy + lh:
        return
    for ci in range(LABEL_CHARS):
        for r in range(LABEL_FONT_H):
            bits = get_u8(LABEL_FONT_5X7, ci * LABEL_FONT_H + r)
            for c in range(LABEL_FONT_W):
                if ((bits >> (LABEL_FONT_W - 1 - c)) & 1) != 0:
                    blend_pixel(rgba, w, gx + ci * LABEL_FONT_STRIDE + c,
                                gy + r, LABEL_TEXT_COLOR, 255)


# ---------------------------------------------------------------------------
# Sampling and render (mirror src/lib.rs:344-428, 647-894)
# ---------------------------------------------------------------------------
def sample_wave_grid(rgba, w, sy0, sy1, ow, parade, matrix, v2, scratch):
    hist, rhist, bhist, edges = scratch
    seg = parade_seg(ow)
    cells = seg if parade else ow
    if (w == 0 or ow == 0 or len(hist) < cells * 256
            or (parade and (len(rhist) < seg * 256 or len(bhist) < seg * 256))
            or len(edges) < cells):
        return
    for i in range(cells * 256):
        hist[i] = 0
    if parade:
        for i in range(seg * 256):
            rhist[i] = 0
            bhist[i] = 0
    for i in range(cells):
        edges[i] = (255, 0)
    weight = column_weight_q8(w, ow) if v2 else 1
    y_limit = min(sy1, len(rgba) // 4 // w)
    y = sy0
    while y < y_limit:
        row = y * w
        x = 0
        while x < w:
            i = (row + x) * 4
            r = get_u8(rgba, i)
            g = get_u8(rgba, i + 1)
            b = get_u8(rgba, i + 2)
            l = wave_luma(matrix, r, g, b)
            px = x * ow // w
            if parade:
                px3 = px // 3
                if px3 >= seg:
                    x += 1
                    continue
                src_x = px3
                cell = px3 * 256
            else:
                src_x = px
                cell = px * 256
            if v2:
                accum_interp_q8(hist, cell, wave_luma_q8(matrix, r, g, b), weight)
                if parade:
                    accum_interp_q8(rhist, cell, g << 8, weight)
                    accum_interp_q8(bhist, cell, b << 8, weight)
            else:
                add_u32(hist, cell + l, weight)
                if parade:
                    add_u32(rhist, cell + g, weight)
                    add_u32(bhist, cell + b, weight)
            e = get_edge(edges, src_x)
            set_edge(edges, src_x, (l if l < e[0] else e[0],
                                    l if l > e[1] else e[1]))
            x += 1
        y += 1


def render_wave_core(rgba, w, h, signal_band, cfg, scratch):
    hist, rhist, bhist, edges = scratch
    if w == 0 or h < 8 or len(rgba) < w * h * 4:
        return 1
    if cfg.mode == 0:  # Off
        return 0
    ox, oy, ow, oh = waveform_panel_rect(cfg.layout, w, h)
    if ow == 0 or oh < 8 or oy + oh > h or ox + ow > w:
        return 2
    seg = parade_seg(ow)
    parade = cfg.mode in (2, 3)
    cells = seg if parade else ow
    if (len(hist) < cells * 256 or len(edges) < cells
            or (parade and (len(rhist) < seg * 256 or len(bhist) < seg * 256))):
        return 3

    sy0, sy1 = signal_band
    if cfg.mode == 4:  # Vector
        if len(hist) < ow * oh:
            return 3
        vhist = hist[:ow * oh]
        for i in range(ow * oh):
            vhist[i] = 0
        limit = min(sy1, len(rgba) // 4 // w)
        for y in range(sy0, limit):
            row = y * w
            for x in range(w):
                i = (row + x) * 4
                u, v = chroma_uv(cfg.matrix, get_u8(rgba, i),
                                 get_u8(rgba, i + 1), get_u8(rgba, i + 2))
                vx = u * ow // 256
                vy = oh - 1 - v * (oh - 1) // 255
                add_u32(vhist, vy * ow + vx, 1)
        dim_backdrop(rgba, w, ox, oy, ow, oh)
        for index, cnt in enumerate(vhist):
            if cnt != 0:
                a = vector_alpha(cnt) if cfg.scope_v2 else min(cnt, 20) * 12
                color = (255, 190, 70) if cfg.layout % 2 == 1 else (80, 230, 180)
                blend_pixel(rgba, w, ox + index % ow, oy + index // ow, color, a)
        draw_label(rgba, w, ox, oy, ow, oh)
        return 0

    if cfg.mode == 5:  # Histogram
        hr, hg, hb = [0] * 256, [0] * 256, [0] * 256
        limit = min(sy1, len(rgba) // 4 // w)
        for y in range(sy0, limit):
            row = y * w
            for x in range(w):
                i = (row + x) * 4
                hr[get_u8(rgba, i)] += 1
                hg[get_u8(rgba, i + 1)] += 1
                hb[get_u8(rgba, i + 2)] += 1
        dim_backdrop(rgba, w, ox, oy, ow, oh)
        peak = 1
        for bin_idx in range(256):
            peak = max(peak, hr[bin_idx], hg[bin_idx], hb[bin_idx])
        bar_w = max((ow + 255) // 256, 1)
        channels = ((255, 70, 70), (70, 230, 110), (80, 140, 255))
        values_list = (hr, hg, hb)
        for ch in range(3):
            values = values_list[ch]
            for bin_idx in range(256):
                bh = values[bin_idx] * (oh - 2) // peak
                bx = ox + bin_idx * ow // 256
                top = oy + oh - 1 - bh
                for y in range(top, oy + oh - 1):
                    for x in range(bx, min(bx + bar_w, ox + ow)):
                        blend_pixel(rgba, w, x, y, channels[ch], 190)
        draw_label(rgba, w, ox, oy, ow, oh)
        return 0

    sample_wave_grid(rgba, w, sy0, sy1, ow, parade, cfg.matrix, cfg.scope_v2, scratch)
    hists = (hist, rhist, bhist)

    dim_backdrop(rgba, w, ox, oy, ow, oh)
    for x in range(ox, ox + ow):
        blend_pixel(rgba, w, x, oy, BORDER_COLOR, 255)
        blend_pixel(rgba, w, x, oy + oh - 1, BORDER_COLOR, 255)
    for y in range(oy, oy + oh):
        blend_pixel(rgba, w, ox, y, BORDER_COLOR, 255)
        blend_pixel(rgba, w, ox + ow - 1, y, BORDER_COLOR, 255)

    for x in range(ow):
        if parade:
            seg_idx = min(x // seg, 2)
            if cfg.mode == 2:  # ParadeWhite
                col = (235, 235, 235)
            else:
                col = ((255, 70, 70), (70, 230, 110), (80, 140, 255))[seg_idx]
            src_x = x % seg
            colh = hists[seg_idx]
        else:
            col = WAVE_LUMA_COLOR
            src_x = x
            colh = hist
        edge = get_edge(edges, src_x)
        for l in range(256):
            cnt = get_u32(colh, src_x * 256 + l)
            if cnt != 0:
                wy = ire_row(oy, oh, l, 255)
                cnt_q8 = cnt if cfg.scope_v2 else min(cnt * 256, U32_MAX)
                is_edge = cfg.envelope and (l == edge[0] or l == edge[1])
                cap = 210 if cfg.scope_v2 else 250
                a = wave_alpha_q8(cnt_q8, cap, is_edge, cfg.scope_v2)
                blend_pixel(rgba, w, ox + x, wy, col, a)
    draw_label(rgba, w, ox, oy, ow, oh)
    return 0


def alloc_scratch(cells):
    words = cells * 256
    return ([0] * words, [0] * words, [0] * words, [(255, 0)] * cells)


def wave_render_rgba(rgba, w, h, scratch, config, scratch_len=None):
    """Mirror C ABI; returns (rc, scratch_words_u32).

    `scratch` is (hist, rhist, bhist, edges); `scratch_len` is u32 words as in
    x4 (default len(hist)*3 + len(edges)). On rc != 0 the scratch words are
    still returned in the AArch64 little-endian layout for parity checking.
    """
    if rgba is None or scratch is None or w == 0 or h < 8:
        return 1, None
    cfg = Config.from_bits(config)
    ox, oy, ow, oh = waveform_panel_rect(cfg.layout, w, h)
    if ow == 0 or oh < 8:
        return 2, None
    parade = cfg.mode in (2, 3)
    cells = parade_seg(ow) if parade else ow
    words = cells * 256
    need = words * 3 + cells
    nwords = len(scratch[0]) * 3 + len(scratch[3]) if scratch_len is None else scratch_len
    if nwords < need:
        return 3, None
    rc = render_wave_core(rgba, w, h, (0, h), cfg, scratch)
    packed = (scratch[0][:words] + scratch[1][:words] + scratch[2][:words]
              + [lo | (hi << 8) for (lo, hi) in scratch[3][:cells]])
    return rc, packed


# ---------------------------------------------------------------------------
# Deterministic test frames (mirror src/lib.rs:956-968 / :1143-1147)
# ---------------------------------------------------------------------------
def synthetic_rgba(w, h):
    rgba = bytearray(w * h * 4)
    for y in range(h):
        for x in range(w):
            i = (y * w + x) * 4
            rgba[i] = (x * 37 + y * 11) % 256
            rgba[i + 1] = (x * 13 + y * 29) % 256
            rgba[i + 2] = (x * 7 + y * 53) % 256
            rgba[i + 3] = 255
    return rgba


def uniform_rgba(w, h, r, g, b, a=255):
    rgba = bytearray(w * h * 4)
    for i in range(0, len(rgba), 4):
        rgba[i] = r
        rgba[i + 1] = g
        rgba[i + 2] = b
        rgba[i + 3] = a
    return rgba


def px3(rgba, w, x, y):
    i = (y * w + x) * 4
    return (rgba[i], rgba[i + 1], rgba[i + 2])


def px4(rgba, w, x, y):
    i = (y * w + x) * 4
    return (rgba[i], rgba[i + 1], rgba[i + 2], rgba[i + 3])


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def render_reference(input_rgba, w, h, config=CONFIG_V4):
    rgba = bytearray(input_rgba)
    if len(rgba) != w * h * 4:
        raise ValueError("input frame length %d != %d" % (len(rgba), w * h * 4))
    cfg = Config.from_bits(config)
    cells = parade_seg(waveform_panel_rect(cfg.layout, w, h)[2]) if cfg.mode in (2, 3) \
        else waveform_panel_rect(cfg.layout, w, h)[2]
    scratch = alloc_scratch(cells)
    rc, words = wave_render_rgba(rgba, w, h, scratch, config)
    return rc, rgba, words


# ---------------------------------------------------------------------------
# Selftest
# ---------------------------------------------------------------------------
def selftest():
    w, h = W_DEFAULT, H_DEFAULT
    checks = []

    def check(name, cond, detail=""):
        checks.append((name, bool(cond), detail))
        if not cond:
            raise AssertionError("SELFTEST FAIL: %s -- %s" % (name, detail))

    # --- A. v4 config / layout / scratch arithmetic ---
    cfg = Config.from_bits(CONFIG_V4)
    rect = waveform_panel_rect(4, w, h)
    check("panel_rect_layout4", rect == (723, 182, 233, 50), str(rect))
    check("right_margin_106", w - (rect[0] + rect[2]) == 106)
    check("bottom_margin_49", h - (rect[1] + rect[3]) == 49)
    check("config_0x400069", (cfg.mode == 1 and cfg.matrix == 1 and cfg.scope_v2
                              and cfg.envelope and not cfg.broadcast_ire
                              and cfg.layout == 4 and cfg.log_profile == 0), repr(cfg))
    check("scratch_cells_233", CELLS_V4 * 256 * 3 + CELLS_V4 == SCRATCH_WORDS_V4)
    check("scratch_716708B_lt_3266712B",
          SCRATCH_BYTES_V4 == 716_708 and SCRATCH_BYTES_V4 < BRIDGE_SCRATCH_WORDS * 4)
    check("canvas_1193688B", CANVAS_BYTES_DEFAULT == 1_193_688 and VG_STRIDE_BYTES == w * 4)
    check("font_table_49B", len(LABEL_FONT_5X7) == 49 and LABEL_FONT_5X7[0] == 31)
    check("cloud_color_2EFF5A", WAVE_LUMA_COLOR == (46, 255, 90))
    check("border_color", BORDER_COLOR == (150, 130, 70))
    check("label_ink_color", LABEL_TEXT_COLOR == (255, 170, 60))

    # --- B. Uniform frame: exact key-pixel assertions (src/lib.rs:1139-1170) ---
    uni_in = uniform_rgba(w, h, 200, 100, 50, 255)
    rc, uni, uni_words = render_reference(uni_in, w, h, CONFIG_V4)
    check("uniform_render_rc0", rc == 0, "rc=%d" % rc)
    check("uniform_scratch_words", len(uni_words) == SCRATCH_WORDS_V4)
    check("border_top_outside_label", px3(uni, w, 723 + LABEL_W, 182) == (150, 130, 70),
          str(px3(uni, w, 723 + LABEL_W, 182)))
    check("border_bottom_outside_label", px3(uni, w, 723 + LABEL_W, 231) == (150, 130, 70))
    check("border_left", px3(uni, w, 723, 200) == (150, 130, 70))
    check("border_right", px3(uni, w, 955, 200) == (150, 130, 70))
    check("label_first_pixel_726_184", px3(uni, w, 726, 184) == (255, 170, 60),
          str(px3(uni, w, 726, 184)))
    check("label_base_src40_of_55", px3(uni, w, 724, 183) == (44, 22, 10),
          str(px3(uni, w, 724, 183)))
    check("backdrop_src55_of_100", px3(uni, w, 723 + LABEL_W + 1, 183) == (110, 55, 27),
          str(px3(uni, w, 723 + LABEL_W + 1, 183)))
    check("backdrop_alpha_inherited", px4(uni, w, 723 + LABEL_W + 1, 183)[3] == 255)
    # Uniform Rec709 (200,100,50) -> Q8=30050, l0=117, frac=98, weight=56;
    # 4 src columns/cell -> hist[117]=39340, hist[118]=23604, edges=(117,117).
    # Both bins map to wy=209 and blend #2EFF5A sequentially with a=230 (l=117
    # envelope edge) then a=210 (l=118 body cap) over backdrop [110,55,27].
    cloud_probe = bytearray((110, 55, 27, 255))
    blend_pixel(cloud_probe, 1, 0, 0, WAVE_LUMA_COLOR, 230)
    blend_pixel(cloud_probe, 1, 0, 0, WAVE_LUMA_COLOR, 210)
    expect_cloud = tuple(cloud_probe[:3])
    check("cloud_2EFF5A_alpha230_210_blend",
          px3(uni, w, 723 + LABEL_W + 1, 209) == expect_cloud,
          "expected=%s" % (expect_cloud,))
    probe = bytearray((110, 55, 27, 255))
    blend_pixel(probe, 1, 0, 0, WAVE_LUMA_COLOR, 255)
    check("blend_pixel_cloud_a255_is_2EFF5A", tuple(probe[:3]) == (46, 255, 90))
    check("outside_panel_unchanged", px3(uni, w, 722, 183) == (200, 100, 50),
          str(px3(uni, w, 722, 183)))

    # --- C. Deterministic synthetic frame: v4 reference canvas sha256 ---
    syn_in = synthetic_rgba(w, h)
    rc, syn, syn_words = render_reference(syn_in, w, h, CONFIG_V4)
    check("synthetic_render_rc0", rc == 0, "rc=%d" % rc)
    check("synthetic_scratch_words", len(syn_words) == SCRATCH_WORDS_V4)
    outside_diff = 0
    ox, oy, ow, oh = rect
    for y in range(h):
        row = y * w * 4
        if y < oy or y >= oy + oh:
            if syn[row:row + w * 4] != syn_in[row:row + w * 4]:
                outside_diff += 1
        else:
            if syn[row:row + ox * 4] != syn_in[row:row + ox * 4]:
                outside_diff += 1
            right = (ox + ow) * 4
            if syn[row + right:row + w * 4] != syn_in[row + right:row + w * 4]:
                outside_diff += 1
    check("synthetic_outside_panel_byte_identical", outside_diff == 0,
          "outside_rows_ differed=%d" % outside_diff)
    # A deterministic backdrop pixel with src*55/100 and alpha unchanged:
    # pick y=183 (near panel top), find first column outside label with no cloud.
    bd_ok = False
    for x in range(ox + LABEL_W + 1, ox + ow):
        exp = tuple(syn_in[(183 * w + x) * 4 + c] * 55 // 100 for c in range(3))
        got = px3(syn, w, x, 183)
        if got == exp:
            bd_ok = True
            break
    check("synthetic_backdrop_src55_present", bd_ok)
    syn_sha = sha256_hex(syn)
    uni_sha = sha256_hex(uni)
    syn_scratch_sha = sha256_hex(b"".join(v.to_bytes(4, "little") for v in syn_words))

    print("HOST STATIC TEST HARNESS (not compiled, not run, not real hardware)")
    print("config=0x%X frame=%dx%d panel=(%d,%d,%d,%d) label=(%d,%d,%d,%d)" % (
        CONFIG_V4, w, h, ox, oy, ow, oh, ox, oy, LABEL_W, LABEL_H))
    print("canvas_bytes=%d scratch_words=%d scratch_bytes=%d" % (
        len(syn), len(syn_words), len(syn_words) * 4))
    for name, ok, detail in checks:
        print("PASS %-40s %s" % (name, detail))
    print("reference_canvas_sha256=%s" % syn_sha)
    print("uniform_canvas_sha256=%s" % uni_sha)
    print("synthetic_scratch_sha256=%s" % syn_scratch_sha)
    print("SELFTEST PASS: %d/%d assertions" % (len(checks), len(checks)))
    return 0


# ---------------------------------------------------------------------------
# Compare mode
# ---------------------------------------------------------------------------
def check_format(fmt, osd_ctrl):
    if osd_ctrl is not None:
        fmt = (osd_ctrl >> 16) & 3
    if fmt in (2, 3):
        raise UnsupportedFormatError(
            "REFUSED: OSD format %d (from %s) is forbidden for RGBA pixel writes; "
            "gate requires format 2/3 rejection before any dump/compare." % (
                fmt, "ctrl=0x%X" % osd_ctrl if osd_ctrl is not None else "--format"))
    if fmt == 0:
        raise UnsupportedFormatError(
            "REFUSED: OSD format 0 has 3 mutually exclusive byte-order hypotheses "
            "(yuv422/argb8888_premul/bgra8888_straight); no device control word "
            "verified (L7 UNTESTED). Use --format 1 for VG_sRGBA_8888 reference.")
    if fmt != 1:
        raise UnsupportedFormatError("REFUSED: unsupported format %d" % fmt)
    return fmt


def compare_dump(path, input_path, w, h, config, fmt, osd_ctrl):
    try:
        check_format(fmt, osd_ctrl)
    except UnsupportedFormatError as exc:
        print("HOST STATIC TEST HARNESS (not compiled, not run, not real hardware)")
        print("FORMAT GATE REJECT")
        print(str(exc))
        return 3

    expected_len = w * h * 4
    with open(path, "rb") as f:
        dump = f.read()
    if len(dump) != expected_len:
        print("HOST STATIC TEST HARNESS (not compiled, not run, not real hardware)")
        print("LENGTH FAIL: dump=%s bytes=%d expected=%d (%dx%d RGBA)" % (
            path, len(dump), expected_len, w, h))
        return 2

    if input_path is None:
        cfg = Config.from_bits(config)
        if (w, h, cfg.layout, config) == (W_DEFAULT, H_DEFAULT, 4, CONFIG_V4):
            src = synthetic_rgba(w, h)
            src_desc = "synthetic_rgba(1062,281) [src/lib.rs:956-968]"
        else:
            src = bytearray(expected_len)
            src_desc = "zero frame (%d bytes)" % expected_len
    else:
        with open(input_path, "rb") as f:
            src = bytearray(f.read())
        if len(src) != expected_len:
            print("INPUT LENGTH FAIL: %s bytes=%d expected=%d" % (
                input_path, len(src), expected_len))
            return 2
        src_desc = input_path

    rc, ref, ref_words = render_reference(src, w, h, config)
    if rc != 0:
        print("REFERENCE RENDER FAIL: rc=%d" % rc)
        return 2

    print("HOST STATIC TEST HARNESS (not compiled, not run, not real hardware)")
    print("compare=%s input=%s format=1(VG_sRGBA_8888) config=0x%X frame=%dx%d" % (
        path, src_desc, config, w, h))
    print("reference_sha256=%s" % sha256_hex(ref))
    print("dump_sha256=%s" % sha256_hex(dump))

    if dump == ref:
        print("PARITY PASS: 0/%d bytes differ (0 pixels), scratch_words=%d" % (
            expected_len, len(ref_words)))
        return 0

    first = next(i for i in range(expected_len) if dump[i] != ref[i])
    px_idx = first // 4
    ch = first % 4
    fx, fy = px_idx % w, px_idx // w
    ox, oy, ow, oh = waveform_panel_rect(Config.from_bits(config).layout, w, h)
    diff_bytes = sum(1 for a, b in zip(dump, ref) if a != b)
    diff_pixels = 0
    inside_pixels = 0
    outside_pixels = 0
    for y in range(h):
        base = y * w * 4
        for x in range(w):
            i = base + x * 4
            if dump[i:i + 4] != ref[i:i + 4]:
                diff_pixels += 1
                if ox <= x < ox + ow and oy <= y < oy + oh:
                    inside_pixels += 1
                else:
                    outside_pixels += 1

    print("PARITY FAIL: first_diff_offset=%d (0x%X) pixel=(%d,%d) channel=%s" % (
        first, first, fx, fy, "RGBA"[ch]))
    print("  expected_pixel_rgba=%s actual_pixel_rgba=%s" % (
        tuple(ref[px_idx * 4:px_idx * 4 + 4]),
        tuple(dump[px_idx * 4:px_idx * 4 + 4])))
    print("  expected_byte=%d actual_byte=%d" % (ref[first], dump[first]))
    print("  diff_bytes=%d/%d diff_pixels=%d panel_inside_diff_pixels=%d panel_outside_diff_pixels=%d" % (
        diff_bytes, expected_len, diff_pixels, inside_pixels, outside_pixels))
    print("  panel_rect=(%d,%d,%d,%d)" % (ox, oy, ow, oh))
    return 1


def main(argv=None):
    p = argparse.ArgumentParser(
        description="HOST STATIC TEST HARNESS (not compiled, not run, not real hardware)")
    p.add_argument("--selftest", action="store_true",
                   help="run deterministic v4 key-pixel assertions and print canvas sha256")
    p.add_argument("--compare", metavar="DUMP_RGBA_BIN",
                   help="byte-compare a real/simulated RGBA dump against the host reference")
    p.add_argument("--input", metavar="PRE_FRAME_RGBA_BIN",
                   help="pre-render RGBA input frame for --compare (default: synthetic_rgba)")
    p.add_argument("--format", type=int, choices=(0, 1, 2, 3), default=1,
                   help="pixel format gate; 1=VG_sRGBA_8888 (default), 2/3 refused, 0 unconfirmed")
    p.add_argument("--osd-ctrl", metavar="CTRL_U32",
                   help="OSD control word; format=(ctrl>>16)&3 overrides --format, rejects 2/3")
    p.add_argument("--config", default="0x400069",
                   help="config scalar (default 0x400069)")
    p.add_argument("--frame", default="1062x281",
                   help="frame WxH (default 1062x281)")
    args = p.parse_args(argv)

    try:
        config = int(args.config, 0)
    except ValueError:
        p.error("--config must be an integer, got %r" % args.config)
    try:
        w_s, h_s = args.frame.lower().split("x")
        w, h = int(w_s), int(h_s)
        if w <= 0 or h < 8:
            raise ValueError
    except ValueError:
        p.error("--frame must be WxH with W>0 H>=8, got %r" % args.frame)
    osd_ctrl = None
    if args.osd_ctrl is not None:
        try:
            osd_ctrl = int(args.osd_ctrl, 0)
        except ValueError:
            p.error("--osd-ctrl must be an integer, got %r" % args.osd_ctrl)

    if args.selftest and args.compare:
        p.error("choose either --selftest or --compare")
    if args.selftest:
        if (w, h, config) != (W_DEFAULT, H_DEFAULT, CONFIG_V4):
            p.error("--selftest is fixed to config=0x400069 frame=1062x281")
        return selftest()
    if args.compare:
        return compare_dump(args.compare, args.input, w, h, config,
                            args.format, osd_ctrl)

    # No action: emit reference metadata only (no file writes).
    rc, ref, words = render_reference(synthetic_rgba(w, h), w, h, config)
    cfg = Config.from_bits(config)
    ox, oy, ow, oh = waveform_panel_rect(cfg.layout, w, h)
    print("HOST STATIC TEST HARNESS (not compiled, not run, not real hardware)")
    print("config=0x%X frame=%dx%d panel=(%d,%d,%d,%d) rc=%d" % (
        config, w, h, ox, oy, ow, oh, rc))
    print("canvas_bytes=%d scratch_words=%d canvas_sha256=%s" % (
        len(ref), len(words), sha256_hex(ref)))
    print("hint: use --selftest for assertions or --compare <dump_rgba.bin>")
    return 0 if rc == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
