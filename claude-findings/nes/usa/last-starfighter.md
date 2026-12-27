# The Last Starfighter (U)

Last Starfighter, The (USA).nes

- MD5: 3ff67720718fc56c9c1b60b32157b7f7
- SHA1: 801241e145b73092102ef66e5ef1748c089b4813
- SHA256: e044e4cea98c63a1af5f31440a48ff9f607238ab80be80d5d32f13163b989a6e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8006, RESET $8081, IRQ $8067.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $815E. Buttons in `$00`, `$50`, `$51`, `$52`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
