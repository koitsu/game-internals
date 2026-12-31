# Meiji Ishin (J)

Meiji Ishin (Japan).nes

- MD5: 2ced85d491ebe06ab7868ea7109fd44a
- SHA1: a79e8ab6f17fc1dd4e5e062276a160b5590e3483
- SHA256: 6f6dd18003dd77961df9679afe98179de7e83303a501ef7c5dcd3020ea365688

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FFD8, IRQ $C006.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $DF20. `$17`-`$1E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
