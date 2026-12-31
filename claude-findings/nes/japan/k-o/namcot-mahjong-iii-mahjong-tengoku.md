# Namcot Mahjong III - Mahjong Tengoku (J)

Namcot Mahjong III - Mahjong Tengoku (Japan).nes

- MD5: 360bbabbedfc354a4540439c0d1a79b5
- SHA1: 7f042bf0a7c5a8581608ebf5329f599967cbb926
- SHA256: 494a45ec0ca9f1f00cff99c17a6fef3ec4249d624587c97ef51b6a1ed892370c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 88, 8x16K PRG, 16x8K CHR. NMI $E070, RESET $E000, IRQ $E000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CBDA. Buttons in `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The counter at bank 4 $A952 moves a cursor through a menu and goes back at the end of a line. The comparisons of lists look for hands of tiles.
