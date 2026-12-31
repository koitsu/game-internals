# Magmax (J)

Magmax (Japan).nes

- MD5: 180b71175a9f97fd6aa070f67a356e90
- SHA1: af01b2093cec548c33efb59e9061c5ccc990efeb
- SHA256: 7664c32e8b20ee113cab9f52d8ad955d5d959724924845b6c9868b5f8915873b

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $BD76, RESET $BC76, IRQ $BC76.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $CF92. Buttons in `$54`, `$56`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game compares a piece of its own program with a copy in the RAM to see if it was already running before Reset.
