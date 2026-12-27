# Pro Yakyuu - Family Stadium (J)

Pro Yakyuu - Family Stadium (Japan).nes

- MD5: 44136ec9b9f08271413ac2194a855129
- SHA1: 5a5eb70fa5eb303e999a5b05b036cffb4b6c9941
- SHA256: 628a9144d2d33e59d3301168d1608d53bf07b6e716ae6888a3fd3a972496463f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 4x16K PRG, 4x8K CHR. NMI $F062, RESET $F000, IRQ $F000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $F20D, bank 3 $FE51. Buttons in `$2B`, `$0320`, `$0321`, `$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
