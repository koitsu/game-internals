# Quinty (J)

Quinty (Japan).nes

- MD5: 8fbf16f99f0ea1cf8dfa99efd27dfe73
- SHA1: 9e240e6bddb69082091227f9b3e05d014d05cb6a
- SHA256: e2095be6ff6c0699fc0df4d1fde1f9f6db9f796f81c3a0de1ab8908b9fbd583e

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 88, 8x16K PRG, 16x8K CHR. NMI $C029, RESET $C001, IRQ $C087.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 2 $8239. `$46`, `$47`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
