# Samsara Naga (J)

Samsara Naga (Japan).nes

- MD5: 7070117fc4a91f70e6fb237b9123f9a5
- SHA1: c7084a7b9ff91007fd76123ed0ddc724c4b3bfa6
- SHA256: ea7b0eb3e3023a41ffda476fc8a92dc1601820734419fdf6a04cde829e45cb89

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $E100, RESET $E106, IRQ $E10C.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 10 $9E5E. Buttons in `$32`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

$E080 is the mark of the save RAM (`$6010`); $E090 is the mark in front of each of the two saved games. Nothing compares the name of the player.
