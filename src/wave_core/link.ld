/* STATIC SOURCE (not compiled, not run, not real hardware).
 * v4 link script: identical layout policy to wave_core_nostd/link.ld (docs/93).
 * .text starts at 0x5E1A000 with _start first (flat binary offset 0);
 * .rodata aligned to 16 B; .eh_frame / .comment / .note discarded.
 *
 * NOTE on wave_render_rgba entry offset:
 * Removing draw_broadcast_ire_scale (976 B in v3) and adding draw_label will
 * shift wave_render_rgba away from v3's 0x183c. Post-compile, read the exact
 * offset from `wave_core.elf` symbol table and sync bridge `x16` immediate
 * (wave_vg_bridge.rs:73-74) plus `x5=0x400069` (wave_vg_bridge.rs:72).
 * If zero bridge offset change is required, add `#[link_section=".wave_entry"]`
 * to wave_render_rgba and insert `. = 0x5E1A000 + 0x183c; KEEP(*(.wave_entry))`
 * in .text after `*(.text .text.*)`; this pads ~0.6 KiB and is safe only if
 * measured total flat binary stays <= 7114 B (see WAVE_CORE_V4_SPEC.md §5).
 */
ENTRY(_start)
SECTIONS {
  . = 0x5E1A000;
  .text : {
    KEEP(*(.text._start))
    *(.text .text.*)
  }
  . = ALIGN(16);
  .rodata : { *(.rodata .rodata.*) }
  /DISCARD/ : { *(.eh_frame .eh_frame.*) *(.comment) *(.note .note.*) }
}
