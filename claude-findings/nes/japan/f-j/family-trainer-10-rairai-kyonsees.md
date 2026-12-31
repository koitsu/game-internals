# Family Trainer 10 - Rairai Kyonsees (J)

Family Trainer 10 - Rairai Kyonsees (Japan).nes

- MD5: 5411b2497701e1a6027dd866fd2436e8
- SHA1: 7d40fc8cfbf9c61737beddbc65b75598c84cad7d
- SHA256: 5f74790ba02d8886d2b641e166f6f2e8bd76c5d936bd80139869cb45379bae7b

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8068, RESET $8000, IRQ $812C.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $BA4E, bank 1 $C0A6. Buttons in `$80`, `$81`, `$82`, `$83`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game reads the mat into `$7E`-`$80` (one row each) at bank 1 $C091 and turns it into a number for the step. The normal controller was not traced through the program.
