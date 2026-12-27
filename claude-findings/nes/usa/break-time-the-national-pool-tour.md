# Break Time - The National Pool Tour (U)

Break Time - The National Pool Tour (USA).nes

- MD5: d78848011d0f431edbc10222934a72a1
- SHA1: 26771cfe092ea57003a23a4d089d21eed9417687
- SHA256: dbcecd769c0f8055351d432e0c683c136bd9625479aa63dab88d0dfbbbe720de

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C571, RESET $8000, IRQ $C5EE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C4C9. Buttons in `$36`, `$37`, `$56`, `$57`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
