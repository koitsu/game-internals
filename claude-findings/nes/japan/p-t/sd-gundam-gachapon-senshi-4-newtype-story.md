# SD Gundam - Gachapon Senshi 4 - NewType Story (J)

SD Gundam - Gachapon Senshi 4 - NewType Story (Japan).nes

- MD5: d0268962bbc4f2d3db6e10a2b5a5bd83
- SHA1: c98edd22021a4e78d1ed9770e6e7d1775aee5d94
- SHA256: 2343fd55912b3bd24323528d151b7c9e39088c729af5b12b8539937591601498

## Secrets

No secret was found. The word DEBUG that the script saw is not a word at all; it is a row of numbers that looks like it.

All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $F47B, RESET $FE3D, IRQ $F69D.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 8 $8D4B. `$40` / `$41` = held buttons of controller 1 / 2, `$43` / `$44` = new, `$4E` (held) and `$4F` (new) = the player whose turn it is.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Places with more than one button

- bank 15 $FB51: `lda 43; cmp #01; bne FB76; inc 09; lda 09; cmp #EF; bcc FB63; lda #00`

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 15 $ECAF: "SDG3 "

### The word DEBUG

Correction: the match at bank 13 $81C7 is a false one. The bytes are small numbers in a data table, not text.

Read again on 31 December 2026: bank 15 $F79B is a leftover of the makers. It looks once at `$40`: A shows all letters and pictures of a graphics bank, B leads to another picture page. It stands behind a loop without end ($F795), and nothing that calls it was found. Reset ($FE3D) looks at no buttons.
