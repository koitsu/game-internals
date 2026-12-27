# World Champ (U)

World Champ (USA).nes

- MD5: 31b2feee215b813038b09840b4b0f56a
- SHA1: 9ac778599057b92a9d6ed0d4dfb6c8e41ee9a513
- SHA256: e0411aaef489c1cf061718b524345915965d071316f35b42d4c2be5ac9248250

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D14F, bank 7 $D23D. Buttons in `$8E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
