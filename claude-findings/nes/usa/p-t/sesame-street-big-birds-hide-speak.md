# Sesame Street - Big Bird's Hide & Speak (U)

Sesame Street - Big Bird's Hide & Speak (USA).nes

- MD5: e3a8bccd2ca0f0101912b874e5118174
- SHA1: a654abf856ec16d689c053129fa890c8ae569d87
- SHA256: 2bbbfb22f12f47378807e7a0335908acc83a710a880237ce52a460e2e64fe897

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $DDC7, RESET $DE57, IRQ $DE34.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $C664. `$03E8`-`$03F5`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
