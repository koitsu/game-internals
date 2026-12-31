# Fushigi no Umi no Nadia (J)

Fushigi no Umi no Nadia (Japan).nes

- MD5: 5607cf2af4d0327bf39adaa664436937
- SHA1: b530a44b9b72eb4c5b0d686dc9c359081f52fe45
- SHA256: 5dc44812222c2591663dc8751472d3d2ff850994d5d1f2920cce96ef0adefec4

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CFCC, RESET $FFD8, IRQ $E2D8.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E7A2. Buttons in `$0282`, `$0283`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The word that the script found is the mark of the save RAM.
