# Kamen no Ninja - Hanamaru (J)

Kamen no Ninja - Hanamaru (Japan).nes

- MD5: 4b56a6ce22587e7580059487add93366
- SHA1: 0d6bcda2a4882e388a56de83abb4c17a6962d817
- SHA256: 84c6d67802e4858726bef4bbc8fd846a3a4899802f8cfaead25b68d2408565bc

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A test screen of the developers is still in the game, but the title always skips it.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C33B, RESET $FFD1, IRQ $C413.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C4DA. `$65` new, `$67` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Yo! Noid.

### Result: no secret codes found

### Leftover: skipped test screen

There is a test screen (step 3, $DAF4), but the title adds 2 to the step number at $DA2B and so jumps over it.
