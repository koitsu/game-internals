# Shoukoushi Ceddie (J)

Shoukoushi Ceddie (Japan).nes

- MD5: 3ebdb7adb3cd2d540c295bda8682a870
- SHA1: 998ce022dd4895daf6c7cc560b80baf58f233030
- SHA256: 06bbff6dddba577cac960a3df75d6c9ad3d0862073067ede0cb8f64a6ab849f1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FF82, IRQ $FF81.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $9DA0, bank 15 $C76C. Buttons in `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
