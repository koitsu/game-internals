# TaleSpin (U)

TaleSpin (USA).nes

- MD5: 408907e55a9a61f5d8397e87fa8c3696
- SHA1: 4e165e55d1d630532d006d527a22c2ab52b04eea
- SHA256: 3a705f991ef55d69a462ff55d60cb1eaf39f4c5b5e073b7564df540d96b1bcf2

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFE0, IRQ $FFE0.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$14` held, `$16` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game removes opposite directions pressed together ($C1A0).
