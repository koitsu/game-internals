# Thunder & Lightning (U)

Thunder & Lightning (USA).nes

- MD5: d44276ccb53bfa220cabd12a87218acb
- SHA1: 6c2aa4dce7ef4dc17652193eb63bedbf67bf5c44
- SHA256: 69be54a3e88f5c11ea03acc1304c64cd3d7eeeb6311eb96d531a81636ed9f43f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $FFCA, RESET $FF50, IRQ $FFCD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $868E, bank 1 $A33F. Buttons in `$0520`, `$08`, `$051F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
