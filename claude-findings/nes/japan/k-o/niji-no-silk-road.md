# Niji no Silk Road (J)

Niji no Silk Road (Japan).nes

- MD5: 72e42a42c8d7f720613dd7b82a2b2dce
- SHA1: 8fbcd67f62f6423860c5d4256692bde0c96bd4b5
- SHA256: 752a46fab98ba8636004e3559d1cdb00ac78bd060254ed875b0dbe3672c61410

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C076, RESET $FF30, IRQ $C18C.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0202` held, `$0200` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The controllers are read at bank 15 $C574. A piece of test code at bank 9 $886A is switched off. The word SILKROAD.SAVE. is the mark of the save RAM; the other word lists are goods for trade.
