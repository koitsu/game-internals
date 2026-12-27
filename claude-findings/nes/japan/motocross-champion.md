# Motocross Champion (J)

Motocross Champion (Japan).nes

- MD5: f99abab485c74dfa3178b6535d63c853
- SHA1: ae1462e4042c89009446a793dfa0722c8b1a21f2
- SHA256: 3367f8fa66ddb88ca2758c61a6c199f70b2f44c502b5103cff01db2795b5334e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C01C, RESET $8000, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C3AB. Buttons in `$0436`, `$0435`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
