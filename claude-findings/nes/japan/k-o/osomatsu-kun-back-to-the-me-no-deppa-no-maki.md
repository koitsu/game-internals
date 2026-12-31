# Osomatsu-kun - Back to the Me no Deppa no Maki (J)

Osomatsu-kun - Back to the Me no Deppa no Maki (Japan).nes

- MD5: cbc8c03798ad8648c5e99562eb09fc47
- SHA1: c7e3edd01d7212231147fe73456aae96391554c6
- SHA256: 39b160b30fa2b9c4899ffd03b060e6d91d685abd93b21b9d1cf9e663ab53f231

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C97B, RESET $FFB0, IRQ $CA3B.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C5EC. Buttons in `$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The counting at bank 6 $9E86 makes the cursor move at an even speed. The word that the script found is the mark of the save RAM or of the RAM after Reset.
