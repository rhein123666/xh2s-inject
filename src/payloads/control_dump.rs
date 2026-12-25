#![no_std]
#![no_main]

#[panic_handler]
fn panic(_: &core::panic::PanicInfo) -> ! {
    loop {}
}

/// Read OSD0 control registers (bank0 0xff990060, bank1 0xff9a0068)
/// and store them to 0x1b000100 / 0x1b000104 for `boot --dump`.
/// All 32-bit MMIO addresses are aligned; 0 FP/SIMD, no relocations.
#[no_mangle]
#[link_section = ".text.payload"]
pub extern "C" fn payload_entry() {
    unsafe {
        let ctrl0 = core::ptr::read_volatile(0xff99_0060 as *const u32);
        let ctrl1 = core::ptr::read_volatile(0xff9a_0068 as *const u32);
        core::ptr::write_volatile(0x1b00_0100 as *mut u32, ctrl0);
        core::ptr::write_volatile(0x1b00_0104 as *mut u32, ctrl1);
        core::arch::asm!("ret");
    }
}
