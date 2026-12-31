# Heracles no Eikou II - Titan no Metsubou (J)

Heracles no Eikou II - Titan no Metsubou (Japan).nes

- MD5: 43e6f72cca35e5c53cb7c9c146095bea
- SHA1: 323e3e343d284174aca39941608ce11490128262
- SHA256: ad3dbe9909bc5742388f89d78c1f9995c1813458151738beea1a0e6bfecc1d55

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

A small surprise: the game does not accept the name **へらくれす** (Heracles). The name screen just starts again. This comes from the code and was not tried.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C3B7, RESET $FFD0, IRQ $C449.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C5A4. Buttons in `$B5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

14:$813C compares the finished name `$7500` with 27 31 12 34 17 (へらくれす; 0B = あ) and jumps back to $80B2, the start of the name screen. The four bytes at `$7FE0` compared at 14:$A38C only show whether the save RAM holds a game. 14:$A985 is the letter wheel.
