# BurgerTime (U)

BurgerTime (USA).nes

- MD5: d48df338cc9c0134b7415cf194feabb3
- SHA1: 3737eefc3c7b1934e929b551251cf1ea98f5f451
- SHA256: 4a1d493c65327711b5e054a681179813a3fabd351b03c309494e275799347ff1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $FF7F, RESET $FD24, IRQ $FD24.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $FE38. Buttons in `$2F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
