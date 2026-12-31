# Family Tennis (J)

Family Tennis (Japan).nes

- MD5: bd442e6600a2a67305aa6d37a53aefb6
- SHA1: 85cd8107b7c2f00934aaa76c00d0c5fc890a98c2
- SHA256: fcda2f7e9e610286ba5845b78d97caa0ebcb54c14f576f6289e2093edd36c8d2

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 206, 4x16K PRG, 8x8K CHR. NMI $F424, RESET $F368, IRQ $F368.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9115. Buttons in `$70`, `$71`, `$1C`, `$1D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The text COPYRIGHT 1987 is compared with RAM to tell a reset from a power-on. Buttons: `$1C` and `$18`.
