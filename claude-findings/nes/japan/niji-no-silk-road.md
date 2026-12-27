# Niji no Silk Road (J)

Niji no Silk Road (Japan).nes

- MD5: 72e42a42c8d7f720613dd7b82a2b2dce
- SHA1: 8fbcd67f62f6423860c5d4256692bde0c96bd4b5
- SHA256: 752a46fab98ba8636004e3559d1cdb00ac78bd060254ed875b0dbe3672c61410

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C076, RESET $FF30, IRQ $C18C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C574. Buttons in `$0200`, `$0202`, `$0201`, `$0204`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
