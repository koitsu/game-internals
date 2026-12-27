# Family Trainer 4 - Jogging Race (J)

Family Trainer 4 - Jogging Race (Japan).nes

- MD5: 948a5d29b7046fb057a7f6ba37a8ef29
- SHA1: f5a5ba75c7379470b1765398b1493cf913e88bcf
- SHA256: 2feb371ff905d7ea49529defaf150a4c9577180da346d6f639eee2885882c0db

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 16x8K CHR. NMI $CE00, RESET $CCE0, IRQ $CE48.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $FA01. Buttons in `$0416`, `$041B`, `$0417`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
