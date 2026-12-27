# Jeopardy! 25th Anniversary Edition (U)

Jeopardy! 25th Anniversary Edition (USA).nes

- MD5: 67edc5b78300104bbc40a645113617fc
- SHA1: cc83bbf01407cfbc49fa0e04bbc687d6727be3d6
- SHA256: 43a2a02374838e92cf4c28f6f93e1f27c36f418905b1418c43a7b1d2bd24d2ff

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FE85, RESET $FF94, IRQ $FE94.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9083. Buttons in `$1A`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
