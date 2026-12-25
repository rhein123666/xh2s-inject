//! STATIC SOURCE (not compiled, not run, not real hardware).
//! Example bare-metal AArch64 payload binary linking `wave_core_v4`.
//! Built only with `--features payload` (or directly via rustc for
//! `aarch64-unknown-none`); keeps `#[panic_handler]` out of the rlib so host
//! `cargo test` never conflicts with std's test harness.

#![no_std]
#![no_main]

#[cfg(target_os = "none")]
#[panic_handler]
fn panic(_info: &core::panic::PanicInfo) -> ! {
    loop {}
}

/// Minimal integer `memset` for bare-metal linking: avoids pulling in
/// `libcompiler_builtins` (whose AArch64 build contains NEON instructions).
#[no_mangle]
pub unsafe extern "C" fn memset(
    dst: *mut core::ffi::c_void,
    value: i32,
    count: usize,
) -> *mut core::ffi::c_void {
    let p = dst as *mut u8;
    let v = value as u8;
    let mut i = 0usize;
    while i < count {
        core::ptr::write(p.add(i), v);
        i += 1;
    }
    dst
}

#[no_mangle]
pub extern "C" fn _start() -> ! {
    // Safe smoke call (null frame -> status 1) to force the wave renderer into
    // the linked image without dereferencing uninitialized frame memory.
    let rc = wave_core_v4::wave_render_rgba(
        core::ptr::null_mut(),
        0,
        0,
        core::ptr::null_mut(),
        0,
        0,
    );
    // Magic marker for simulator dump verification (docs/91 convention).
    unsafe {
        core::ptr::write_volatile(0x1b000100usize as *mut u32, 0xDEADBEEF ^ rc);
    }
    loop {}
}
