# Teenage Mutant Ninja Turtles - Tournament Fighters (U)

Teenage Mutant Ninja Turtles - Tournament Fighters (USA).nes

- MD5: 1b04aff093c89068fe1c86d8c061ee79
- SHA1: 85873ccfafe233309bacfb8d5d30a3721ee4508f
- SHA256: 4c85e96521428c66e82e46995211464887197c1991a832d16ddd7e43a6dd9baf

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F219, RESET $F174, IRQ $F85E.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $F32F. `$00`-`$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.

### Reset

RESET compares `$01` and a list at `$0122`, to keep values over a Reset. No button is involved.
