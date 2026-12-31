# World Super Tennis (J)

World Super Tennis (Japan).nes

- MD5: 44022b2e6740375d184f10d46ee9a08f
- SHA1: a800ee6a631405f1391f7fca02a4d60048be87bd
- SHA256: cd97634517ea55af5b9148e5ba5aa5ebd5d517333484ec9d281d3aa625882269

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F99C, RESET $FFD0, IRQ $FA69.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 3 $BADA, bank 7 $FADA. Buttons in `$27`, `$2B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd comparison at bank 3 $BB0F checks if an adapter for four players is connected.
