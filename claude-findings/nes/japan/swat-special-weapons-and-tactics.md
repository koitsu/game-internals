# SWAT - Special Weapons and Tactics (J)

SWAT - Special Weapons and Tactics (Japan).nes

- MD5: 39663cce41a5d2cac8c05bc48627fca1
- SHA1: 7dca524e58be3a4eacd9b943d837ea63b0418302
- SHA256: 761e349877c4bd4972a92518b3641eacabbefb629fb700182ae57b2043f43613

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C7FD, RESET $C000, IRQ $C885.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CABD. Buttons in `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
