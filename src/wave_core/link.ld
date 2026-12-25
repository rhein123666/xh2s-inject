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
