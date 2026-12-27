# Family Trainer 5 - Meiro Daisakusen (J)

Family Trainer 5 - Meiro Daisakusen (Japan).nes

- MD5: 6415d4fc07e68a3605dd37c2d72c59bf
- SHA1: 2ed7d9b26d159e14173913a75cc536097b741019
- SHA256: 4a6fd99d7c011da60da7bd1db9ea57cc66115a72456c6348e9c37ddd954c6332

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 70, 8x16K PRG, 16x8K CHR. NMI $D0A1, RESET $CF31, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CAA9. Buttons in `$0311`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
