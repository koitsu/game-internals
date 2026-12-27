# Sugoro Quest - Dice no Senshitachi (J)

Sugoro Quest - Dice no Senshitachi (Japan).nes

- MD5: 86766b5eae28ef3cfc2a5e9b75378fc7
- SHA1: a78a3d95b2b960079e523c2795c5bb6d25ea33a9
- SHA256: 5fb87a77b6bc3784fc431c8d7e072176e5bb4e351899ef09a44fe6e3ebbb6646

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F584, RESET $F4BE, IRQ $F68A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FB14. Buttons in `$04`, `$047B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
