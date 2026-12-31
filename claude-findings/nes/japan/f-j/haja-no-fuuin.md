# Haja no Fuuin (J)

Haja no Fuuin (Japan).nes

- MD5: 5317ac4e874e0cc3de798e361ca38865
- SHA1: 4bbcc6134edb00a92292542f3627af05daa9e257
- SHA256: ea38ae6a4767166d402b43f9d5ffce8c1723fe0e4c75094304f98f2d15d65ce0

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $ED02, RESET $FFB0, IRQ $FFB0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C44B, bank 7 $C520. Buttons in `$80`, `$89`, `$8A`, `$8B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bit 2 of $4017 (bank 7 $C504 / $C51E) is not a button: it is an extra device that saves the game.
