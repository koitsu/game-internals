# Metal Flame - Psy Buster (J)

Metal Flame - Psy Buster (Japan).nes

- MD5: f730b8dd49c6944763a4868c2a943ea4
- SHA1: a5966b534821d9f930477f22a791d8b48b6589db
- SHA256: 091eacff60deda68461345d3d6aefafee6af077cfa59fcf60a2ee4ed560fd437

## Secrets

### Finish the stage at once

1. While you sit in the machine, press **Start** for the pause menu.
2. Choose the third line with **A** or **B**.
3. Within two seconds, while its message is shown, hold exactly **A + B + Select + Left** and then press **Start** as well.
4. By the code the stage counts as cleared.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D786, RESET $D352, IRQ $D7AD.

Status: **from code.** Nothing was run.

Buttons: `$00` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip

$D535 `lda $00; cmp #$F2`, `lda $18; cmp #$04`: `$F2` + 1, $D562 ends the stage. A pause needs `$F6` = 0, `$5D` below 5 and `$05B6` = 0.

The same code is in [MetalMech](../../usa/k-o/metalmech-man-machine.md).
