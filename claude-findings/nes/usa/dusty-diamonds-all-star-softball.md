# Dusty Diamond's All-Star Softball (U)

Dusty Diamond's All-Star Softball (USA).nes

- MD5: c0921bc53f9e3f4c6ca2f7dc66c411a2
- SHA1: ad62d7ddb4fffae5f0e6df91b003a29d07b34026
- SHA256: 958b30271b20d3d5b7d98a53a8a1b7dc15317f7f8fe22ddba9b4d15f2d456b94

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D4F9, RESET $C001, IRQ $D707.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E80C. Buttons in `$43`, `$41`, `$2F`, `$44`, `$9B`, `$2E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
