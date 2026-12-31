# The Last Starfighter (U)

Last Starfighter, The (USA).nes

- MD5: 3ff67720718fc56c9c1b60b32157b7f7
- SHA1: 801241e145b73092102ef66e5ef1748c089b4813
- SHA256: e044e4cea98c63a1af5f31440a48ff9f607238ab80be80d5d32f13163b989a6e

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8006, RESET $8081, IRQ $8067.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $815E. Buttons in `$00`, `$50`, `$51`, `$52`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The variable with the buttons was not found for certain.
