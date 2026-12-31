# Jeopardy! 25th Anniversary Edition (U)

Jeopardy! 25th Anniversary Edition (USA).nes

- MD5: 67edc5b78300104bbc40a645113617fc
- SHA1: cc83bbf01407cfbc49fa0e04bbc687d6727be3d6
- SHA256: 43a2a02374838e92cf4c28f6f93e1f27c36f418905b1418c43a7b1d2bd24d2ff

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FE85, RESET $FF94, IRQ $FE94.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9083. Buttons in `$1A`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.
