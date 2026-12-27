# Magical Taruruuto-kun - Fantastic World!! (J) (PRG1)

Magical Taruruuto-kun - Fantastic World!! (Japan) (Rev 1).nes

- MD5: 637fb08443e129dd40b93741727789e1
- SHA1: 31466b5d5f4127b4e45edffa9f2d39a0afbf30f6
- SHA256: 973ef3404515502151befa04dc91312a19aeb0459ce858b5e3391fe6f446aea8

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A switch for the developers on controller 2 is left in the game, but it is turned off.

## Technical details

Mapper 159, 8x16K PRG, 16x8K CHR. NMI $D99F, RESET $D2E8, IRQ $DB86.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $D80C. `$2A`/`$2D` new, `$28`/`$2B` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no working secret codes found

### Leftover: debug switch

$D8E0: hold Left on controller 2 and press B to switch `$6C`. It works only if bit 7 of the byte at $FFF9 is 0. In this ROM the
byte is $FF, so it is always skipped.
