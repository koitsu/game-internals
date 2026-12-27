# Hiryuu no Ken II - Dragon no Tsubasa (J)

Hiryuu no Ken II - Dragon no Tsubasa (Japan).nes

- MD5: 6dbd14ac722b74f7704a297d50105b11
- SHA1: 6a6614f84f930f520d7e695c37cdd1a8ed4d26a1
- SHA256: 686e8f6bd393424614b341d030bc7acd81564a8f85ff4d77b70ef730556f34cd

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

An unused tool of the developers for changing the stage number is still in the game, but nothing opens it.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F4F2, RESET $F445, IRQ $F46C.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $FC90. `$2A` new, `$28` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

### Leftover: stage changer

Bank 7 $FF54-$FFCC changes the stage number (`$033A`) while A is held; Start confirms. Nothing calls it.
