//! STATIC SOURCE (not compiled, not run, not real hardware).
//! `wave_core` v4: pure-integer waveform core for `aarch64-unknown-none` bare metal.
//! #![no_std], no alloc, no external crates, no floating point, no SIMD intrinsics.
//!
//! Derived from the `wave_core_nostd` v3 baseline (docs/93) with the deterministic
//! visual tuning of docs/136: layout 4 panel `(723,182,233,50)` at 1062x281,
//! `src*55/100` dim backdrop, `#2EFF5A` luma cloud, 1 px amber border,
//! broadcast IRE graticule disabled (`config=0x400069`, bit7=0), and a built-in
//! 35 B `F-Log2C` 5x7 bitmap label with zero external font resources.
//!
//! ABI is unchanged from v3: `x0=RGBA, x1=width, x2=height, x3=hist_scratch,
//! x4=len, x5=config`; scratch formula `3*cells*256 + cells` u32 unchanged.
//!
//! All slice/array accesses are explicitly range-checked before unsafe unchecked
//! access so that `libcore`'s panic-formatting machinery (which contains NEON
//! code on this toolchain) is never referenced from the bare-metal object.

#![no_std]
#![deny(unsafe_op_in_unsafe_fn)]

#[cfg(test)]
extern crate std;

// ---- Explicitly bounded accessors: no `core::panicking` references --------
#[inline(always)]
fn prefix_ref<'a, T>(s: &'a [T], n: usize) -> &'a [T] {
    let n = n.min(s.len());
    unsafe { core::slice::from_raw_parts(s.as_ptr(), n) }
}

#[inline(always)]
fn prefix_mut<'a, T>(s: &'a mut [T], n: usize) -> &'a mut [T] {
    let n = n.min(s.len());
    unsafe { core::slice::from_raw_parts_mut(s.as_mut_ptr(), n) }
}

#[inline(always)]
fn get_u8(s: &[u8], i: usize) -> u8 {
    if i >= s.len() {
        return 0;
    }
    unsafe { *s.get_unchecked(i) }
}

#[inline(always)]
fn set_u8(s: &mut [u8], i: usize, v: u8) {
    if i < s.len() {
        unsafe { *s.get_unchecked_mut(i) = v; }
    }
}

#[inline(always)]
fn get_u32(s: &[u32], i: usize) -> u32 {
    if i >= s.len() {
        return 0;
    }
    unsafe { *s.get_unchecked(i) }
}

#[inline(always)]
fn add_u32(s: &mut [u32], i: usize, v: u32) {
    if i < s.len() {
        unsafe {
            let p = s.get_unchecked_mut(i);
            *p = p.saturating_add(v);
        }
    }
}

#[inline(always)]
fn get_edge(s: &[(u8, u8)], i: usize) -> (u8, u8) {
    if i >= s.len() {
        return (255, 0);
    }
    unsafe { *s.get_unchecked(i) }
}

#[inline(always)]
fn set_edge(s: &mut [(u8, u8)], i: usize, v: (u8, u8)) {
    if i < s.len() {
        unsafe { *s.get_unchecked_mut(i) = v; }
    }
}

/// Matrix luma coefficients, denominator 256 (Q8).
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
#[repr(u32)]
pub enum ColorMatrix {
    Rec601 = 0,
    Rec709 = 1,
    Bt2020 = 2,
}

impl ColorMatrix {
    #[must_use]
    pub const fn from_code(code: u32) -> Self {
        match code {
            1 => Self::Rec709,
            2 => Self::Bt2020,
            _ => Self::Rec601,
        }
    }

    #[must_use]
    pub const fn luma_coeffs(self) -> (u32, u32, u32) {
        match self {
            Self::Rec601 => (77, 150, 29),
            Self::Rec709 => (54, 183, 19),
            Self::Bt2020 => (62, 130, 24),
        }
    }
}

/// EV reference ladder for IRE graticule lines; pure static data.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
#[repr(u32)]
pub enum LogProfile {
    Rec709 = 0,
    SLog3 = 1,
    FLog2 = 2,
    VLog = 3,
    Formulax = 4,
}

// v4: `LogProfile` is decoded from config bits 16..18 for ABI compatibility only;
// the EV->IRE ladder tables are intentionally omitted because no v4 render path
// uses them (docs/136 §3.1).

/// Mutually exclusive waveform categories (GXUP0006 mode codes).
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
#[repr(u32)]
pub enum WaveMode {
    Off = 0,
    Luma = 1,
    ParadeWhite = 2,
    Parade = 3,
    Vector = 4,
    Histogram = 5,
}

impl WaveMode {
    #[must_use]
    pub const fn from_code(code: u32) -> Self {
        match code {
            0 => Self::Off,
            2 => Self::ParadeWhite,
            3 => Self::Parade,
            4 => Self::Vector,
            5 => Self::Histogram,
            _ => Self::Luma,
        }
    }
}

/// Explicit, env-free configuration replacing host `WaveConfig` / `OnceLock`.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Config {
    pub mode: WaveMode,
    pub matrix: ColorMatrix,
    pub log_profile: LogProfile,
    pub layout: u32,
    pub scope_v2: bool,
    pub envelope: bool,
    pub broadcast_ire: bool,
}

impl Config {
    /// Decode the scalar `config` argument of `wave_render_rgba` (non-overlapping):
    /// - bits 0..2   : mode code (`WaveMode::from_code`, 0..5)
    /// - bits 3..4   : color matrix code (`ColorMatrix::from_code`, 0..2)
    /// - bit 5       : scope_v2 (Q8 column weight + Y interp)
    /// - bit 6       : envelope edge brightening
    /// - bit 7       : broadcast IRE graticule (decoded for ABI compatibility;
    ///                 v4 has no IRE graticule draw path, so bit7 is a no-op)
    /// - bits 16..18 : log profile code (0..4, decoded but unused in rendering)
    /// - bits 20..23 : panel layout (0..4; docs/136 targets layout 4)
    ///
    /// docs/136 recommended scalar: `0x400069` =
    /// `mode=1(Luma) | matrix=1(Rec709) | scope_v2 | envelope | layout4<<20`,
    /// with bit7=0 and log_profile=0(Rec709).
    #[must_use]
    pub const fn from_bits(bits: u32) -> Self {
        Self {
            mode: WaveMode::from_code(bits & 0x7),
            matrix: ColorMatrix::from_code((bits >> 3) & 0x3),
            log_profile: match (bits >> 16) & 0x7 {
                1 => LogProfile::SLog3,
                2 => LogProfile::FLog2,
                3 => LogProfile::VLog,
                4 => LogProfile::Formulax,
                _ => LogProfile::Rec709,
            },
            layout: (bits >> 20) & 0xF,
            scope_v2: (bits & (1 << 5)) != 0,
            envelope: (bits & (1 << 6)) != 0,
            broadcast_ire: (bits & (1 << 7)) != 0,
        }
    }

    #[must_use]
    pub const fn default_v2() -> Self {
        Self {
            mode: WaveMode::Luma,
            matrix: ColorMatrix::Rec601,
            log_profile: LogProfile::Rec709,
            layout: 0,
            scope_v2: true,
            envelope: true,
            broadcast_ire: false,
        }
    }
}

/// Caller-owned scratch for zero-allocation sampling / rendering.
/// For `sample_wave_grid` with `out_w = ow`:
/// `hist.len() >= ow*256`, `rhist.len() >= seg*256`, `bhist.len() >= seg*256`,
/// `edges.len() >= cells` where `cells = if parade { seg } else { ow }`.
/// For vector rendering, `hist.len() >= ow*oh`.
pub struct Scratch<'a> {
    pub hist: &'a mut [u32],
    pub rhist: &'a mut [u32],
    pub bhist: &'a mut [u32],
    pub edges: &'a mut [(u8, u8)],
}

#[must_use]
pub fn wave_luma(matrix: ColorMatrix, r: u32, g: u32, b: u32) -> u8 {
    let (cr, cg, cb) = matrix.luma_coeffs();
    let v = (cr * r + cg * g + cb * b) >> 8;
    (if v > 255 { 255 } else { v }) as u8
}

#[must_use]
pub fn wave_luma_q8(matrix: ColorMatrix, r: u32, g: u32, b: u32) -> u32 {
    let (cr, cg, cb) = matrix.luma_coeffs();
    let v = cr * r + cg * g + cb * b;
    if v > 255 * 256 { 255 * 256 } else { v }
}

#[must_use]
pub fn parade_seg(panel_width: usize) -> usize {
    let v = panel_width / 3;
    if v == 0 { 1 } else { v }
}

#[must_use]
pub const fn native_panel_extent(x: usize, y: usize) -> (usize, usize) {
    let w = if x > 0x27f { 0 } else { (0x280 - x) & !1 };
    let h = if y > 0x1df { 0 } else { (0x1e0 - y) >> 1 };
    (w, h)
}

/// Panel rectangles. v4 replaces the layout 4 branch per docs/136 §2.1:
/// `ow=w*22/100, oh=h*18/100, ox=w-w*10/100-ow, oy=h*65/100`
/// -> `(723, 182, 233, 50)` on the 1062x281 canvas, right margin 106 px,
/// bottom margin 49 px. All other layouts are retained for ABI compatibility.
#[must_use]
pub const fn waveform_panel_rect(layout: u32, w: usize, h: usize) -> (usize, usize, usize, usize) {
    match layout {
        1 => (w * 15 / 100, h / 2, w * 83 / 100, h - h / 2),
        2 => (w * 58 / 100, h * 7 / 100, w * 40 / 100, h * 40 / 100),
        3 => (w * 15 / 100, h * 7 / 100, w * 30 / 100, h * 40 / 100),
        4 => {
            let ow = w * 22 / 100;
            let oh = h * 18 / 100;
            (w - w * 10 / 100 - ow, h * 65 / 100, ow, oh)
        }
        _ => (w * 15 / 100, h * 7 / 100, w * 83 / 100, h * 75 / 100),
    }
}

#[must_use]
pub fn ire_row(panel_top: usize, panel_h: usize, value: usize, scale_max: usize) -> usize {
    let span = panel_h.saturating_sub(1);
    let max = if scale_max == 0 { 1 } else { scale_max };
    let v = if value < max { value } else { max };
    panel_top + span - v * span / max
}

/// Q8 per-hit weight for horizontal column compression.
#[must_use]
pub fn column_weight_q8(src_w: usize, out_w: usize) -> u32 {
    if src_w == 0 || out_w == 0 {
        return 0;
    }
    let w = (256u64 * out_w as u64) / src_w as u64;
    (if w == 0 { 1 } else { w }) as u32
}

/// Split Q8 luma energy into two adjacent bins; `high + low == weight`.
pub fn accum_interp_q8(hist: &mut [u32], cell: usize, v_q8: u32, weight: u32) {
    let l0 = (v_q8 >> 8) as usize;
    let frac = v_q8 & 0xFF;
    let high = weight * frac / 256;
    let low = weight - high;
    add_u32(hist, cell + l0, low);
    let l1 = (l0 + 1).min(255);
    add_u32(hist, cell + l1, high);
}

pub const SIGNAL_TRACE_WEIGHT_Q8: u32 = 128;
pub const MAX_TRACE_STEPS: usize = 8;
pub type TraceSample = (usize, u32, u32); // (bin_l0, frac, weight_q8)

/// No-alloc replacement for `trace_interp_samples_q8` -> `Vec`: fills fixed
/// array and returns the number of valid entries.
pub fn trace_interp_samples_q8(
    a_q8: u32,
    b_q8: u32,
    steps: usize,
    out: &mut [TraceSample; MAX_TRACE_STEPS],
) -> usize {
    let steps = steps.min(MAX_TRACE_STEPS);
    if steps == 0 {
        return 0;
    }
    let n = (steps as u32) + 1;
    let per = SIGNAL_TRACE_WEIGHT_Q8 / n;
    let mut idx = 0usize;
    let mut t = 1u32;
    while t <= steps as u32 {
        let v = (a_q8 * (n - t) + b_q8 * t) / n;
        out[idx] = ((v >> 8) as usize, v & 0xFF, per);
        idx += 1;
        t += 1;
    }
    steps
}

#[must_use]
pub fn wave_hist_energy_q8(hist: &[u32], out_w: usize) -> u64 {
    if out_w == 0 {
        return 0;
    }
    let mut sum = 0u64;
    for &v in hist {
        sum += v as u64;
    }
    sum / out_w as u64
}

/// Sample RGBA into Q8 luma/R/B histograms and per-column min/max luma edges.
/// Zero allocation: all outputs live in `scratch`.
pub fn sample_wave_grid(
    rgba: &[u8],
    w: usize,
    sy0: usize,
    sy1: usize,
    ow: usize,
    parade: bool,
    matrix: ColorMatrix,
    v2: bool,
    scratch: &mut Scratch<'_>,
) {
    let seg = parade_seg(ow);
    let cells = if parade { seg } else { ow };
    if w == 0
        || ow == 0
        || scratch.hist.len() < cells * 256
        || (parade && (scratch.rhist.len() < seg * 256 || scratch.bhist.len() < seg * 256))
        || scratch.edges.len() < cells
    {
        return;
    }
    let hist = prefix_mut(scratch.hist, cells * 256);
    let rhist = prefix_mut(scratch.rhist, if parade { seg * 256 } else { 0 });
    let bhist = prefix_mut(scratch.bhist, if parade { seg * 256 } else { 0 });
    let edges = prefix_mut(scratch.edges, cells);
    for v in hist.iter_mut() {
        *v = 0;
    }
    for v in rhist.iter_mut() {
        *v = 0;
    }
    for v in bhist.iter_mut() {
        *v = 0;
    }
    for e in edges.iter_mut() {
        *e = (255, 0);
    }
    let weight = if v2 { column_weight_q8(w, ow) } else { 1 };
    let y_limit = sy1.min(rgba.len() / 4 / w);
    let mut y = sy0;
    while y < y_limit {
        let row = y * w;
        let mut x = 0usize;
        while x < w {
            let i = (row + x) * 4;
            let r = get_u8(rgba, i) as u32;
            let g = get_u8(rgba, i + 1) as u32;
            let b = get_u8(rgba, i + 2) as u32;
            let l = wave_luma(matrix, r, g, b) as usize;
            let px = x * ow / w;
            let (src_x, cell) = if parade {
                let px3 = px / 3;
                if px3 >= seg {
                    x += 1;
                    continue;
                }
                (px3, px3 * 256)
            } else {
                (px, px * 256)
            };
            if v2 {
                accum_interp_q8(hist, cell, wave_luma_q8(matrix, r, g, b), weight);
                if parade {
                    accum_interp_q8(rhist, cell, g << 8, weight);
                    accum_interp_q8(bhist, cell, b << 8, weight);
                }
            } else {
                add_u32(hist, cell + l, weight);
                if parade {
                    add_u32(rhist, cell + g as usize, weight);
                    add_u32(bhist, cell + b as usize, weight);
                }
            }
            let e = get_edge(edges, src_x);
            set_edge(
                edges,
                src_x,
                (if (l as u8) < e.0 { l as u8 } else { e.0 },
                 if (l as u8) > e.1 { l as u8 } else { e.1 }),
            );
            x += 1;
        }
        y += 1;
    }
}

/// Density -> alpha; v2 normalizes Q8 hit count and brightens envelope edges.
#[must_use]
pub fn wave_alpha_q8(cnt_q8: u32, cap: u8, edge: bool, v2: bool) -> u8 {
    if !v2 {
        let a = (cnt_q8 / 256).min(24) * 10;
        return (if a > 250 { 250 } else { a }) as u8;
    }
    let a = (cnt_q8.saturating_mul(10) / 256).min(cap as u32);
    let boosted = if edge { a.max(230) } else { a };
    (if boosted > 230 { 230 } else { boosted }) as u8
}

/// Const LUT replacing `OnceLock<[u8; 256]>` in `vector_alpha_lut()`.
/// Integer recurrence decay *= (1 - 1/64), approximating 255*(1-exp(-cnt/64)).
pub const VECTOR_ALPHA_LUT: [u8; 256] = build_vector_alpha_lut();

const fn build_vector_alpha_lut() -> [u8; 256] {
    let mut lut = [0u8; 256];
    let mut decay = 256u32;
    let mut i = 1usize;
    while i < 256 {
        let step = decay / 64;
        decay = decay.saturating_sub(if step > 1 { step } else { 1 });
        let a = 230u32 * (256 - decay) / 256;
        lut[i] = (if a > 230 { 230 } else { a }) as u8;
        i += 1;
    }
    lut
}

#[must_use]
pub fn vector_alpha(cnt: u32) -> u8 {
    let i = cnt.min(255) as usize;
    get_u8(&VECTOR_ALPHA_LUT, i)
}

/// Integer chroma U/V coordinates for vectorscope.
#[must_use]
pub fn chroma_uv(matrix: ColorMatrix, r: u32, g: u32, b: u32) -> (usize, usize) {
    let y = wave_luma(matrix, r, g, b) as i32;
    let (cb_den, cr_den) = match matrix {
        ColorMatrix::Rec601 => (1000i32, 1000i32),
        ColorMatrix::Rec709 => (1856i32, 1575i32),
        ColorMatrix::Bt2020 => (1962i32, 1674i32),
    };
    let cb_num = match matrix {
        ColorMatrix::Rec601 => 565,
        _ => 1000,
    };
    let cr_num = match matrix {
        ColorMatrix::Rec601 => 713,
        _ => 1000,
    };
    let u = (128 + (b as i32 - y) * cb_num / cb_den).clamp(0, 255) as usize;
    let v = (128 + (r as i32 - y) * cr_num / cr_den).clamp(0, 255) as usize;
    (u, v)
}

pub const VECTOR_TARGETS_601_Q12: [(i32, i32); 6] = [
    (-692, 2048),
    (1356, 1716),
    (2048, -332),
    (692, -2048),
    (-1356, -1716),
    (-2048, 332),
];
pub const VECTOR_TARGETS_709_Q12: [(i32, i32); 6] = [
    (-469, 2048),
    (1579, 1860),
    (2048, -188),
    (469, -2048),
    (-1579, -1860),
    (-2048, 188),
];
pub const VECTOR_TARGETS_2020_Q12: [(i32, i32); 6] = [
    (-572, 2048),
    (1476, 1883),
    (2048, -165),
    (572, -2048),
    (-1476, -1883),
    (-2048, 165),
];

#[must_use]
pub const fn vector_targets_q12(matrix: ColorMatrix) -> &'static [(i32, i32); 6] {
    match matrix {
        ColorMatrix::Rec601 => &VECTOR_TARGETS_601_Q12,
        ColorMatrix::Rec709 => &VECTOR_TARGETS_709_Q12,
        ColorMatrix::Bt2020 => &VECTOR_TARGETS_2020_Q12,
    }
}

#[must_use]
pub fn vector_target_alpha(level: u32, opacity: u32) -> u8 {
    let a = if level >= 100 { 165u32 } else { 80u32 };
    ((a * opacity) / 255).min(255) as u8
}

#[inline]
fn blend_pixel(rgba: &mut [u8], w: usize, x: usize, y: usize, color: [u8; 3], a: u32) {
    if a == 0 || x >= w {
        return;
    }
    let i = (y * w + x) * 4;
    if i + 3 >= rgba.len() {
        return;
    }
    set_u8(rgba, i, (((255 - a) * get_u8(rgba, i) as u32 + a * color[0] as u32) / 255) as u8);
    set_u8(rgba, i + 1, (((255 - a) * get_u8(rgba, i + 1) as u32 + a * color[1] as u32) / 255) as u8);
    set_u8(rgba, i + 2, (((255 - a) * get_u8(rgba, i + 2) as u32 + a * color[2] as u32) / 255) as u8);
}

/// v4 visual constants (docs/136 §2.2 / §2.3):
/// - backdrop: `src*55/100` == rgba(0,0,0,0.45), alpha byte inherited from source
/// - 1 px amber border: `[150,130,70]`, a=255
/// - luma cloud: `#2EFF5A` = `[46,255,90]`, cap 210 / envelope edge 230
/// - label panel `(723,182,96,12)`: `src*40/100` == rgba(0,0,0,0.6)
/// - label ink: amber `[255,170,60]`, built-in 5x7 `F-Log2C` bitmap (49 B)
pub const BACKDROP_KEEP_Q100: u32 = 55;
pub const BORDER_COLOR: [u8; 3] = [150, 130, 70];
pub const WAVE_LUMA_COLOR: [u8; 3] = [46, 255, 90];
pub const LABEL_KEEP_Q100: u32 = 40;
pub const LABEL_TEXT_COLOR: [u8; 3] = [255, 170, 60];
pub const LABEL_W: usize = 96;
pub const LABEL_H: usize = 12;
pub const LABEL_INSET_X: usize = 3;
pub const LABEL_INSET_Y: usize = 2;
pub const LABEL_CHARS: usize = 7;
pub const LABEL_FONT_W: usize = 5;
pub const LABEL_FONT_H: usize = 7;
pub const LABEL_FONT_STRIDE: usize = 6; // 5 columns + 1 px letter spacing

/// 49 B 5x7 glyph table for `F-Log2C` (docs/136 §2.3): 7 chars x 7 rows, one
/// byte per row (bit4 = leftmost column); no external font asset.
pub const LABEL_FONT_5X7: [u8; 49] = [
    31, 16, 16, 30, 16, 16, 16, // 'F'
     0,  0,  0, 31,  0,  0,  0, // '-'
    16, 16, 16, 16, 16, 16, 31, // 'L'
     0,  0, 14, 17, 17, 17, 14, // 'o'
     0, 14, 17, 17, 15,  1, 14, // 'g'
    14, 17,  1,  2,  4,  8, 31, // '2'
    14, 17, 16, 16, 16, 17, 14, // 'C'
];

#[inline]
fn dim_backdrop(rgba: &mut [u8], w: usize, ox: usize, oy: usize, ow: usize, oh: usize) {
    let mut y = oy;
    while y < oy + oh {
        let mut x = ox;
        while x < ox + ow {
            let i = (y * w + x) * 4;
            set_u8(rgba, i, (get_u8(rgba, i) as u32 * BACKDROP_KEEP_Q100 / 100) as u8);
            set_u8(rgba, i + 1, (get_u8(rgba, i + 1) as u32 * BACKDROP_KEEP_Q100 / 100) as u8);
            set_u8(rgba, i + 2, (get_u8(rgba, i + 2) as u32 * BACKDROP_KEEP_Q100 / 100) as u8);
            x += 1;
        }
        y += 1;
    }
}

/// Draw the `(ox,oy,96,12)` label panel on top of the waveform (last in paint
/// order): `src*40/100` dark base plus amber `F-Log2C` at `(ox+3,oy+2)`.
/// Pure integer indexing; reuses `blend_pixel` with a=255 for exact ink color.
/// `i+3` alpha is kept from the source frame (VG_sRGBA_8888 straight alpha).
#[inline(never)]
fn draw_label(rgba: &mut [u8], w: usize, ox: usize, oy: usize, ow: usize, oh: usize) {
    let lw = LABEL_W.min(ow);
    let lh = LABEL_H.min(oh);
    if w == 0 || lw == 0 || lh == 0 || ox >= w || ox + lw > w || rgba.len() < w * (oy + lh) * 4 {
        return;
    }
    let mut y = oy;
    while y < oy + lh {
        let mut x = ox;
        while x < ox + lw {
            let i = (y * w + x) * 4;
            set_u8(rgba, i, (get_u8(rgba, i) as u32 * LABEL_KEEP_Q100 / 100) as u8);
            set_u8(rgba, i + 1, (get_u8(rgba, i + 1) as u32 * LABEL_KEEP_Q100 / 100) as u8);
            set_u8(rgba, i + 2, (get_u8(rgba, i + 2) as u32 * LABEL_KEEP_Q100 / 100) as u8);
            x += 1;
        }
        y += 1;
    }
    let gx = ox + LABEL_INSET_X;
    let gy = oy + LABEL_INSET_Y;
    let glyph_w = LABEL_CHARS * LABEL_FONT_STRIDE - 1; // 41 px
    if gx + glyph_w > ox + lw || gy + LABEL_FONT_H > oy + lh {
        return;
    }
    let mut ci = 0usize;
    while ci < LABEL_CHARS {
        let mut r = 0usize;
        while r < LABEL_FONT_H {
            let bits = get_u8(&LABEL_FONT_5X7, ci * LABEL_FONT_H + r);
            let mut c = 0usize;
            while c < LABEL_FONT_W {
                if ((bits >> (LABEL_FONT_W - 1 - c)) & 1) != 0 {
                    blend_pixel(
                        rgba,
                        w,
                        gx + ci * LABEL_FONT_STRIDE + c,
                        gy + r,
                        LABEL_TEXT_COLOR,
                        255,
                    );
                }
                c += 1;
            }
            r += 1;
        }
        ci += 1;
    }
}

/// Composite the sampled grid into RGBA: `src*55/100` dark backdrop, 1 px amber
/// border, waveform cloud with Q8 density alpha and envelope edge brightening,
/// then the `F-Log2C` label panel last. Broadcast IRE graticule removed in v4.
pub fn render_wave_core(
    rgba: &mut [u8],
    w: usize,
    h: usize,
    signal_band: (usize, usize),
    cfg: Config,
    scratch: &mut Scratch<'_>,
) -> u32 {
    if w == 0 || h < 8 || rgba.len() < w * h * 4 {
        return 1;
    }
    if cfg.mode == WaveMode::Off {
        return 0;
    }
    let (ox, oy, ow, oh) = waveform_panel_rect(cfg.layout, w, h);
    if ow == 0 || oh < 8 || oy + oh > h || ox + ow > w {
        return 2;
    }
    let seg = parade_seg(ow);
    let parade = cfg.mode == WaveMode::Parade || cfg.mode == WaveMode::ParadeWhite;
    let cells = if parade { seg } else { ow };
    if scratch.hist.len() < cells * 256
        || scratch.edges.len() < cells
        || (parade && (scratch.rhist.len() < seg * 256 || scratch.bhist.len() < seg * 256))
    {
        return 3;
    }

    let (sy0, sy1) = signal_band;
    match cfg.mode {
        WaveMode::Vector => {
            if scratch.hist.len() < ow * oh {
                return 3;
            }
            let vhist = prefix_mut(scratch.hist, ow * oh);
            for v in vhist.iter_mut() {
                *v = 0;
            }
            let limit = sy1.min(rgba.len() / 4 / w);
            let mut y = sy0;
            while y < limit {
                let row = y * w;
                let mut x = 0usize;
                while x < w {
                    let i = (row + x) * 4;
                    let (u, v) = chroma_uv(
                        cfg.matrix,
                        get_u8(rgba, i) as u32,
                        get_u8(rgba, i + 1) as u32,
                        get_u8(rgba, i + 2) as u32,
                    );
                    let vx = u * ow / 256;
                    let vy = oh - 1 - v * (oh - 1) / 255;
                    add_u32(vhist, vy * ow + vx, 1);
                    x += 1;
                }
                y += 1;
            }
            dim_backdrop(rgba, w, ox, oy, ow, oh);
            let mut index = 0usize;
            while index < vhist.len() {
                let cnt = get_u32(vhist, index);
                if cnt != 0 {
                    let a = if cfg.scope_v2 {
                        vector_alpha(cnt) as u32
                    } else {
                        (cnt.min(20) * 12).min(240)
                    };
                    let color = if cfg.layout % 2 == 1 {
                        [255u8, 190u8, 70u8]
                    } else {
                        [80u8, 230u8, 180u8]
                    };
                    blend_pixel(rgba, w, ox + index % ow, oy + index / ow, color, a);
                }
                index += 1;
            }
            draw_label(rgba, w, ox, oy, ow, oh);
            return 0;
        }
        WaveMode::Histogram => {
            let mut hr = [0u32; 256];
            let mut hg = [0u32; 256];
            let mut hb = [0u32; 256];
            let limit = sy1.min(rgba.len() / 4 / w);
            let mut y = sy0;
            while y < limit {
                let row = y * w;
                let mut x = 0usize;
                while x < w {
                    let i = (row + x) * 4;
                    hr[get_u8(rgba, i) as usize] += 1;
                    hg[get_u8(rgba, i + 1) as usize] += 1;
                    hb[get_u8(rgba, i + 2) as usize] += 1;
                    x += 1;
                }
                y += 1;
            }
            dim_backdrop(rgba, w, ox, oy, ow, oh);
            let mut peak = 1u32;
            let mut bin = 0usize;
            while bin < 256 {
                if hr[bin] > peak { peak = hr[bin]; }
                if hg[bin] > peak { peak = hg[bin]; }
                if hb[bin] > peak { peak = hb[bin]; }
                bin += 1;
            }
            let bar_w = ((ow + 255) / 256).max(1);
            let channels: [[u8; 3]; 3] = [[255, 70, 70], [70, 230, 110], [80, 140, 255]];
            let mut ch = 0usize;
            while ch < 3 {
                let values = match ch { 0 => &hr, 1 => &hg, _ => &hb };
                let mut bin = 0usize;
                while bin < 256 {
                    let bh = values[bin] as usize * (oh - 2) / peak as usize;
                    let bx = ox + bin * ow / 256;
                    let top = oy + oh - 1 - bh;
                    let mut y = top;
                    while y < oy + oh - 1 {
                        let mut x = bx;
                        while x < (bx + bar_w).min(ox + ow) {
                            blend_pixel(rgba, w, x, y, channels[ch], 190);
                            x += 1;
                        }
                        y += 1;
                    }
                    bin += 1;
                }
                ch += 1;
            }
            draw_label(rgba, w, ox, oy, ow, oh);
            return 0;
        }
        _ => {}
    }

    sample_wave_grid(rgba, w, sy0, sy1, ow, parade, cfg.matrix, cfg.scope_v2, scratch);
    let hist = prefix_ref(scratch.hist, cells * 256);
    let rhist = prefix_ref(scratch.rhist, if parade { seg * 256 } else { 0 });
    let bhist = prefix_ref(scratch.bhist, if parade { seg * 256 } else { 0 });
    let edges = prefix_ref(scratch.edges, cells);
    let hists: [&[u32]; 3] = [hist, rhist, bhist];

    dim_backdrop(rgba, w, ox, oy, ow, oh);
    let mut x = ox;
    while x < ox + ow {
        blend_pixel(rgba, w, x, oy, [150, 130, 70], 255);
        blend_pixel(rgba, w, x, oy + oh - 1, [150, 130, 70], 255);
        x += 1;
    }
    let mut y = oy;
    while y < oy + oh {
        blend_pixel(rgba, w, ox, y, [150, 130, 70], 255);
        blend_pixel(rgba, w, ox + ow - 1, y, [150, 130, 70], 255);
        y += 1;
    }

    let mut x = 0usize;
    while x < ow {
        let (src_x, col, colh) = if parade {
            let seg_idx = (x / seg).min(2);
            let c = if cfg.mode == WaveMode::ParadeWhite {
                [235u8, 235u8, 235u8]
            } else {
                match seg_idx {
                    0 => [255u8, 70u8, 70u8],
                    1 => [70u8, 230u8, 110u8],
                    _ => [80u8, 140u8, 255u8],
                }
            };
            (x % seg, c, hists[seg_idx])
        } else {
            (x, WAVE_LUMA_COLOR, hist)
        };
        let edge = get_edge(edges, src_x);
        let mut l = 0usize;
        while l < 256 {
            let cnt = get_u32(colh, src_x * 256 + l);
            if cnt != 0 {
                let wy = ire_row(oy, oh, l, 255);
                let cnt_q8 = if cfg.scope_v2 { cnt } else { cnt.saturating_mul(256) };
                let is_edge = cfg.envelope && (l as u8 == edge.0 || l as u8 == edge.1);
                let cap = if cfg.scope_v2 { 210u8 } else { 250u8 };
                let a = wave_alpha_q8(cnt_q8, cap, is_edge, cfg.scope_v2) as u32;
                blend_pixel(rgba, w, ox + x, wy, col, a);
            }
            l += 1;
        }
        x += 1;
    }
    draw_label(rgba, w, ox, oy, ow, oh);
    0
}

/// C ABI entry point for bare-metal / SD-card payload callers.
///
/// ABI identical to v3 (docs/93): `hist_scratch` must point to at least
/// `3 * cells * 256 + cells` u32 words, where `cells = waveform_panel_rect(
/// layout, width, height).2` (or `parade_seg` for parade modes; worst case
/// layout 0 is `ow = width * 83 / 100`). Edges are packed as `(lo | hi << 8)`
/// in the last `cells` words. `config` is decoded by `Config::from_bits`;
/// docs/136 target is `0x400069` (layout 4, Luma, Rec709, v2, envelope, bit7=0).
/// With layout 4 on 1062x281: `ow=233`, `cells=233`, required scratch
/// `3*233*256+233 = 179,177 u32 = 716,708 B` (< bridge reserved 3,266,712 B).
///
/// Returns 0 on success, 1 for null/invalid frame, 2 for empty panel,
/// 3 for insufficient scratch.
#[no_mangle]
pub extern "C" fn wave_render_rgba(
    rgba: *mut u8,
    width: u32,
    height: u32,
    hist_scratch: *mut u32,
    hist_scratch_len: usize,
    config: u32,
) -> u32 {
    if rgba.is_null() || hist_scratch.is_null() || width == 0 || height < 8 {
        return 1;
    }
    let (w, h) = (width as usize, height as usize);
    let cfg = Config::from_bits(config);
    let (_ox, _oy, ow, oh) = waveform_panel_rect(cfg.layout, w, h);
    if ow == 0 || oh < 8 {
        return 2;
    }
    let parade = cfg.mode == WaveMode::Parade || cfg.mode == WaveMode::ParadeWhite;
    let cells = if parade { parade_seg(ow) } else { ow };
    let words = cells * 256;
    let need = words * 3 + cells;
    if hist_scratch_len < need {
        return 3;
    }
    let base = hist_scratch;
    let hist = unsafe { core::slice::from_raw_parts_mut(base, words) };
    let rhist = unsafe { core::slice::from_raw_parts_mut(base.add(words), words) };
    let bhist = unsafe { core::slice::from_raw_parts_mut(base.add(words * 2), words) };
    let edges = unsafe {
        core::slice::from_raw_parts_mut(base.add(words * 3) as *mut (u8, u8), cells)
    };
    let mut scratch = Scratch {
        hist,
        rhist,
        bhist,
        edges,
    };
    let rgba_slice = unsafe { core::slice::from_raw_parts_mut(rgba, w * h * 4) };
    render_wave_core(rgba_slice, w, h, (0, h), cfg, &mut scratch)
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::vec;
    use std::vec::Vec;

    // ---- 1:1 reference transcription of display.rs:791-839 (host Vec impl) ----
    // Used only for parity verification; not part of the no_std library.
    mod display_ref {
        use super::{ColorMatrix, column_weight_q8, accum_interp_q8, parade_seg, wave_luma, wave_luma_q8};
        use std::vec;
        use std::vec::Vec;

        pub fn sample_wave_grid(
            rgba: &[u8], w: usize, sy0: usize, sy1: usize, ow: usize,
            parade: bool, matrix: ColorMatrix, v2: bool,
        ) -> (Vec<u32>, Vec<u32>, Vec<u32>, Vec<(u8, u8)>) {
            let seg = parade_seg(ow);
            let mut hist = vec![0u32; ow * 256];
            let mut rhist = vec![0u32; ow * 256];
            let mut bhist = vec![0u32; ow * 256];
            let edge_len = if parade { seg } else { ow };
            let mut edges = vec![(255u8, 0u8); edge_len];
            let weight = if v2 { column_weight_q8(w, ow) } else { 1 };
            for y in sy0..sy1.min(rgba.len() / 4 / w.max(1)) {
                let row = y * w;
                for x in 0..w {
                    let i = (row + x) * 4;
                    let (r, g, b) = (rgba[i] as u32, rgba[i + 1] as u32, rgba[i + 2] as u32);
                    let l = wave_luma(matrix, r, g, b) as usize;
                    let px = x * ow / w;
                    let (src_x, cell) = if parade {
                        let px3 = px / 3;
                        if px3 >= seg { continue; }
                        (px3, px3 * 256)
                    } else {
                        (px, px * 256)
                    };
                    if v2 {
                        accum_interp_q8(&mut hist, cell, wave_luma_q8(matrix, r, g, b), weight);
                        if parade {
                            accum_interp_q8(&mut rhist, cell, g << 8, weight);
                            accum_interp_q8(&mut bhist, cell, b << 8, weight);
                        }
                    } else {
                        hist[cell + l] = hist[cell + l].saturating_add(weight);
                        if parade {
                            rhist[cell + g as usize] = rhist[cell + g as usize].saturating_add(weight);
                            bhist[cell + b as usize] = bhist[cell + b as usize].saturating_add(weight);
                        }
                    }
                    let e = &mut edges[src_x];
                    if (l as u8) < e.0 { e.0 = l as u8; }
                    if (l as u8) > e.1 { e.1 = l as u8; }
                }
            }
            (hist, rhist, bhist, edges)
        }
    }

    fn synthetic_rgba(w: usize, h: usize) -> Vec<u8> {
        let mut rgba = vec![0u8; w * h * 4];
        for y in 0..h {
            for x in 0..w {
                let i = (y * w + x) * 4;
                rgba[i] = ((x * 37 + y * 11) % 256) as u8;
                rgba[i + 1] = ((x * 13 + y * 29) % 256) as u8;
                rgba[i + 2] = ((x * 7 + y * 53) % 256) as u8;
                rgba[i + 3] = 255;
            }
        }
        rgba
    }

    #[test]
    fn wave_luma_q8_three_matrices_known_values() {
        assert_eq!(wave_luma(ColorMatrix::Rec601, 255, 0, 0), 76);
        assert_eq!(wave_luma(ColorMatrix::Rec709, 255, 0, 0), 53);
        assert_eq!(wave_luma(ColorMatrix::Bt2020, 255, 0, 0), 61);
        let q8 = wave_luma_q8(ColorMatrix::Rec601, 200, 100, 50);
        assert_eq!(q8, 77 * 200 + 150 * 100 + 29 * 50);
        assert_eq!(q8 >> 8, 124);
        assert_eq!(q8 & 0xFF, 106);
        for matrix in [ColorMatrix::Rec601, ColorMatrix::Rec709, ColorMatrix::Bt2020] {
            for &(r, g, b) in &[(200u32, 100, 50), (255, 0, 0), (33, 201, 87), (255, 255, 255)] {
                let q = wave_luma_q8(matrix, r, g, b);
                assert_eq!((q >> 8) as u8, wave_luma(matrix, r, g, b));
                assert!(q <= 255 * 256);
            }
        }
    }

    #[test]
    fn column_weight_q8_normalizes_1280_to_1024_and_281() {
        assert_eq!(column_weight_q8(1280, 1024), 204);
        assert_eq!(column_weight_q8(1280, 281), 56);
        assert_eq!(column_weight_q8(0, 100), 0);
        assert_eq!(column_weight_q8(100, 0), 0);
        assert_eq!(column_weight_q8(100_000, 1), 1);
        let rgba = synthetic_rgba(1280, 16);
        let energy = |ow: usize| {
            let mut hist = vec![0u32; ow * 256];
            let mut rhist = vec![0u32; ow * 256];
            let mut bhist = vec![0u32; ow * 256];
            let mut edges = vec![(0u8, 0u8); ow];
            let mut s = Scratch { hist: &mut hist, rhist: &mut rhist, bhist: &mut bhist, edges: &mut edges };
            sample_wave_grid(&rgba, 1280, 0, 16, ow, false, ColorMatrix::Rec601, true, &mut s);
            wave_hist_energy_q8(&hist[..ow * 256], ow)
        };
        let e1024 = energy(1024);
        let e281 = energy(281);
        let hi = e1024.max(e281);
        let lo = e1024.min(e281);
        assert!(hi * 100 / lo <= 120, "density drifted: {e1024} vs {e281}");
    }

    #[test]
    fn accum_interp_q8_conserves_energy_at_frac_zero_half_and_255() {
        let mut h = [0u32; 256];
        accum_interp_q8(&mut h, 0, 124 * 256, 256);
        assert_eq!(h[124], 256);
        assert_eq!(h[125], 0);
        let mut h = [0u32; 256];
        accum_interp_q8(&mut h, 0, 124 * 256 + 128, 256);
        assert_eq!(h[124], 128);
        assert_eq!(h[125], 128);
        let mut h = [0u32; 256];
        accum_interp_q8(&mut h, 0, 255 * 256 + 200, 100);
        assert_eq!(h[255], 100);
        let mut h = [0u32; 256];
        accum_interp_q8(&mut h, 0, 124 * 256 + 106, 256);
        assert_eq!(h[124] + h[125], 256);
        assert_eq!(h[125], 106);
    }

    #[test]
    fn vector_alpha_monotonic_and_single_hit_at_most_3() {
        assert_eq!(vector_alpha(0), 0);
        assert!(vector_alpha(1) <= 3);
        let mut prev = 0;
        for cnt in 1..=256u32 {
            let a = vector_alpha(cnt);
            assert!(a >= prev, "alpha fell at cnt={cnt}");
            assert!(a <= 230);
            prev = a;
        }
        assert!(vector_alpha(64) > vector_alpha(4));
        assert_eq!(vector_alpha(256), vector_alpha(255));
    }

    #[test]
    fn layout4_rect_matches_doc136_and_config_0x400069_decodes() {
        assert_eq!(waveform_panel_rect(4, 1062, 281), (723, 182, 233, 50));
        let (ox, oy, ow, oh) = waveform_panel_rect(4, 1062, 281);
        assert_eq!(1062 - (ox + ow), 106, "right margin");
        assert_eq!(281 - (oy + oh), 49, "bottom margin");
        let cfg = Config::from_bits(0x400069);
        assert_eq!(cfg.mode, WaveMode::Luma);
        assert_eq!(cfg.matrix, ColorMatrix::Rec709);
        assert!(cfg.scope_v2 && cfg.envelope);
        assert!(!cfg.broadcast_ire);
        assert_eq!(cfg.log_profile, LogProfile::Rec709);
        assert_eq!(cfg.layout, 4);
        assert!(Config::from_bits(0x4000E9).broadcast_ire, "bit7 decodes but is a no-op in v4");
    }

    #[test]
    fn label_font_is_49_bytes_and_f_log2c_first_row_is_solid() {
        assert_eq!(LABEL_FONT_5X7.len(), 49);
        assert_eq!(LABEL_FONT_5X7[0], 31, "'F' row 0: 5 bits set");
        assert_eq!(LABEL_FONT_5X7[7 + 3], 31, "'-' row 3: 5 bits set");
        assert_eq!(LABEL_CHARS * LABEL_FONT_STRIDE - 1, 41);
        assert_eq!(WAVE_LUMA_COLOR, [46, 255, 90]);
        assert_eq!(LABEL_TEXT_COLOR, [255, 170, 60]);
        assert_eq!(BACKDROP_KEEP_Q100, 55);
        assert_eq!(LABEL_KEEP_Q100, 40);
    }

    #[test]
    fn wave_alpha_q8_envelope_brightening() {
        let body = wave_alpha_q8(256 * 30, 210, false, true);
        let edge = wave_alpha_q8(256 * 30, 210, true, true);
        assert!(body <= 210);
        assert!(edge > body);
        assert_eq!(wave_alpha_q8(256 * 30, 250, false, false), 240);
    }

    #[test]
    fn sample_wave_grid_nostd_matches_display_rs_bin_by_bin() {
        for (w, h, ow) in [(16usize, 4usize, 8usize), (64, 8, 16), (48, 6, 15)] {
            let rgba = synthetic_rgba(w, h);
            for parade in [false, true] {
                for v2 in [false, true] {
                    for matrix in [ColorMatrix::Rec601, ColorMatrix::Rec709, ColorMatrix::Bt2020] {
                        let (rh, rr, rb, re) =
                            display_ref::sample_wave_grid(&rgba, w, 0, h, ow, parade, matrix, v2);
                        let mut hist = vec![0u32; ow * 256];
                        let mut r_hist = vec![0u32; ow * 256];
                        let mut b_hist = vec![0u32; ow * 256];
                        let cells = if parade { parade_seg(ow) } else { ow };
                        let mut edges = vec![(0u8, 0u8); cells];
                        {
                            let mut s = Scratch {
                                hist: &mut hist,
                                rhist: &mut r_hist,
                                bhist: &mut b_hist,
                                edges: &mut edges,
                            };
                            sample_wave_grid(&rgba, w, 0, h, ow, parade, matrix, v2, &mut s);
                        }
                        assert_eq!(&hist[..ow * 256], rh.as_slice(), "luma parity mismatch");
                        assert_eq!(&r_hist[..ow * 256], rr.as_slice(), "R parity mismatch");
                        assert_eq!(&b_hist[..ow * 256], rb.as_slice(), "B parity mismatch");
                        assert_eq!(&edges[..cells], &re[..cells], "edges parity mismatch");
                    }
                }
            }
        }
        // Cross-check the reference itself against display.rs known test values.
        let mut rgba = vec![0u8; 2 * 4];
        rgba[0] = 200; rgba[1] = 100; rgba[2] = 50; rgba[3] = 255;
        let (h, _, _, _) = display_ref::sample_wave_grid(&rgba, 2, 0, 1, 2, false, ColorMatrix::Rec601, true);
        assert!(h[124] > 0 && h[125] > 0);
    }

    #[test]
    fn wave_render_rgba_c_abi_renders_without_panic() {
        let (w, h) = (128usize, 96usize);
        let mut rgba = synthetic_rgba(w, h);
        let ow = w * 83 / 100;
        let need = ow * 256 * 3 + ow;
        let mut scratch = vec![0u32; need];
        let cfg = (1u32 & 0x7) | (0 << 3) | (1 << 5) | (1 << 6); // Luma, 601, v2, envelope
        let rc = wave_render_rgba(
            rgba.as_mut_ptr(), w as u32, h as u32,
            scratch.as_mut_ptr(), scratch.len(), cfg,
        );
        assert_eq!(rc, 0);
        assert_eq!(wave_render_rgba(rgba.as_mut_ptr(), w as u32, h as u32, scratch.as_mut_ptr(), 8, cfg), 3);
        assert_eq!(wave_render_rgba(core::ptr::null_mut(), w as u32, h as u32, scratch.as_mut_ptr(), scratch.len(), cfg), 1);
    }

    #[test]
    fn wave_render_rgba_v4_doc136_key_pixels() {
        // Uniform frame: Rec709 luma = (54*200+183*100+19*50)>>8 = 117,
        // so waveform lands on a single row (oy+49-117*49/255 = 209) and
        // rows 182..208 / 210..231 contain only backdrop + border + label.
        let (w, h) = (1062usize, 281usize);
        let mut rgba = vec![0u8; w * h * 4];
        for chunk in rgba.chunks_exact_mut(4) {
            chunk[0] = 200; chunk[1] = 100; chunk[2] = 50; chunk[3] = 255;
        }
        let ow = w * 22 / 100;
        let mut scratch = vec![0u32; ow * 256 * 3 + ow];
        let cfg = 0x400069u32;
        let rc = wave_render_rgba(
            rgba.as_mut_ptr(), w as u32, h as u32,
            scratch.as_mut_ptr(), scratch.len(), cfg,
        );
        assert_eq!(rc, 0);
        let px = |x: usize, y: usize| -> [u8; 3] {
            let i = (y * w + x) * 4;
            [rgba[i], rgba[i + 1], rgba[i + 2]]
        };
        // Amber 1 px border, outside the 96 px label strip.
        assert_eq!(px(723 + LABEL_W, 182), [150, 130, 70]);
        // 'F' glyph at (726,184): row 0 = 31 => first pixel lit, a=255.
        assert_eq!(px(726, 184), [255, 170, 60]);
        // Label dark base: src*55/100 then src*40/100 => [44,22,10].
        assert_eq!(px(724, 183), [44, 22, 10]);
        // Panel backdrop outside label: src*55/100 => [110,55,27].
        assert_eq!(px(723 + LABEL_W + 1, 183), [110, 55, 27]);
        // Outside panel untouched.
        assert_eq!(px(722, 183), [200, 100, 50]);
    }
}
