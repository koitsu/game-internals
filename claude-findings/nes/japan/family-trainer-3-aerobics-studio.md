# Family Trainer 3 - Aerobics Studio (J)

Family Trainer 3 - Aerobics Studio (Japan).nes

- MD5: 421793191cd86b739cd2d0cf73cd13b6
- SHA1: 327ba735b9ea196f00dbfb93188312d70ad2c0e2
- SHA256: 772dcf1a85c07aee34f0397a8ff9d8202b2ce2f5c3d57a72b17c06f1e27b6845

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $F282, RESET $F13B, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80B7. Buttons in `$030B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
