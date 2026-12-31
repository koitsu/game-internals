# SD Gundam Gaiden - Knight Gundam Monogatari 3 - Densetsu no Kishi Dan (J)

SD Gundam Gaiden - Knight Gundam Monogatari 3 - Densetsu no Kishi Dan (Japan).nes

- MD5: 4a9d89831f4db1513b25f4651efa3ee1
- SHA1: a8877f63d9d6bc01b244d0afe61ef028da3ef36e
- SHA256: fa793f1153719a8950a3be187f9a6fad7ccaa2c59ee923d08d93c50b3fb221d7

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $CD56, RESET $C628, IRQ $CF97.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CAFF. Buttons in `$22`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

SDG3 (bank 8 $AA64) is the mark of the save RAM. A test of Start at bank 8 $AA39 is switched off by a byte at $FFF9. Bank 14 $A9A4 chooses a number from 0 to 94 with A and B, which looks like a sound test of the makers; no way into it was found.
