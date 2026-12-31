# World Grand-Prix - Pole to Finish (J)

World Grand-Prix - Pole to Finish (Japan).nes

- MD5: 62dc3ffa37cc206575ea9ef6f9b9dbf4
- SHA1: 91d2a491131030f5202bd8fd91477c32ab362acb
- SHA256: c70254c752a4b27f09656648583e4ba51c0080b81b81dcba1f832bd1f784783c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E91E, RESET $FF80, IRQ $E961.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E94D. Buttons in `$14`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

"DATA EAST" at bank 6 $8000 is the mark of the save RAM. The check at $8E45 sees if a name is empty.
