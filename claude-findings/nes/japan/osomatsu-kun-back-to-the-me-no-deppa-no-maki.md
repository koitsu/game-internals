# Osomatsu-kun - Back to the Me no Deppa no Maki (J)

Osomatsu-kun - Back to the Me no Deppa no Maki (Japan).nes

- MD5: cbc8c03798ad8648c5e99562eb09fc47
- SHA1: c7e3edd01d7212231147fe73456aae96391554c6
- SHA256: 39b160b30fa2b9c4899ffd03b060e6d91d685abd93b21b9d1cf9e663ab53f231

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C97B, RESET $FFB0, IRQ $CA3B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C5EC. Buttons in `$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
