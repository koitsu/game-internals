# Mickey's Adventure in Numberland (U)

Mickey's Adventure in Numberland (USA).nes

- MD5: 68e9b8fe724e50db7747683758abc936
- SHA1: 666a2495993bf2fae4ab0ff399e2c53ed6fd8728
- SHA256: 97d449fbc8c88a2eeeeb3a32dfa7cdaa670610965145f551ce0a31e8ee233ab1

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E091, RESET $E000, IRQ $E08E.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $ECCF. Buttons in `$0389`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

One comparison is a mark in the RAM, the others check the answers to the number games.
