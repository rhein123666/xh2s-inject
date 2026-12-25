ENTRY(payload_entry)
SECTIONS
{
    . = 0x1b000000;
    .text.payload : { *(.text.payload) }
    .text.panic   : { *(.text.panic) }
    .text         : { *(.text) }
    .rodata       : { *(.rodata*) }
    .data         : { *(.data*) }
    .bss          : { *(.bss*) }
}
