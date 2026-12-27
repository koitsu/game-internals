# TM Network - Live in Power Bowl (J)

TM Network - Live in Power Bowl (Japan).nes

- MD5: 069d99da054fcacbddd486997fc3f697
- SHA1: 973d2add0571006d34c8fb32c8e189cc434656f9
- SHA256: f8e3d6b53aad6980186b7184775a6b2ee039281f212c98c56b3d2d5b3b3641fe

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C067, RESET $FFD8, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $A13E, bank 7 $D6E2. Buttons in `$051D`, `$051B`, `$2E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
