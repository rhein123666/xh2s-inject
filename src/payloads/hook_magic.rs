#![no_std]
#![no_main]

#[panic_handler]
fn panic(_: &core::panic::PanicInfo) -> ! {
    loop {}
}

/// SD-card hook payload for X-H2S 7.30 emulator verification (L4/L5).
///
/// Installed via a `BL` word at H = 0x1705344 (which replaces the patched
/// `mov w0, #3000` instruction). On return to H+4 this payload must:
///   * preserve x8..x11 exactly (16-byte aligned stack frame),
///   * write magic 0xDEADBEEF to 0x1b000100 (L5 readback anchor),
///   * read OSD control shadow/MMIO words into 0x1b000104 / 0x1b000108,
///   * emulate the overwritten `mov w0, #3000` (0x52817700) in x0/w0.
///
/// 0 FP/SIMD instructions, no relocations, flat binary offset 0 = entry.
#[no_mangle]
#[link_section = ".text.payload"]
pub extern "C" fn payload_entry() {
    unsafe {
        core::arch::asm!(
            // 16-byte aligned stack frame: save x8..x11
            "sub sp, sp, #32",
            "stp x8, x9, [sp, #0]",
            "stp x10, x11, [sp, #16]",

            // L5: magic at 0x1b000100
            "movz x8, #0x0100",
            "movk x8, #0x1b00, lsl #16",
            "movz w9, #0xbeef",
            "movk w9, #0xdead, lsl #16",
            "str w9, [x8]",

            // OSD bank0 control: [0xff990060] -> 0x1b000104
            "movz x10, #0x0060",
            "movk x10, #0xff99, lsl #16",
            "ldr w11, [x10]",
            "movz x8, #0x0104",
            "movk x8, #0x1b00, lsl #16",
            "str w11, [x8]",

            // OSD bank1 control: [0xff9a0068] -> 0x1b000108
            "movz x10, #0x0068",
            "movk x10, #0xff9a, lsl #16",
            "ldr w11, [x10]",
            "movz x8, #0x0108",
            "movk x8, #0x1b00, lsl #16",
            "str w11, [x8]",

            // Simulate the overwritten patched instruction at 0x1705344: mov w0, #3000
            "movz w0, #0x0bb8",

            // Restore x8..x11 and return to H+4
            "ldp x10, x11, [sp, #16]",
            "ldp x8, x9, [sp, #0]",
            "add sp, sp, #32",
            "ret",
            options(noreturn)
        );
    }
}
