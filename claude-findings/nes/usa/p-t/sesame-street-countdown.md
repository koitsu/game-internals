# Sesame Street - Countdown (U)

Sesame Street - Countdown (USA).nes

- MD5: ba73325dd91ddb24566437c09fd26ca4
- SHA1: 05897c3d41c1a779f9f937b967afad2a8eac07ff
- SHA256: 4904fab5e68164da3c1c1b6abb6bafccada16d33513aa48f182ab7364b3dac6b

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CDF9, RESET $D1CD, IRQ $C9DD.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $DCD1. `$04B5`-`$04C2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
