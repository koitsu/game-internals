# Advanced Dungeons & Dragons - Hillsfar (U)

Advanced Dungeons & Dragons - Hillsfar (USA).nes

- MD5: b4af1b68fefb05b30d8f3552c55001cb
- SHA1: 3d4fd4571326dae6e3344c176ea135b90ae0ad95
- SHA256: b759bfe3371cb07ec10cd7a90b73a2672e590d3801b2ab26d8b771dc5ba73de2

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FFD8, IRQ $FFD8.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $CF07. held `$3C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. **A+Left** and **A+Right** together (bank 8 $B1ED and bank 10 $B1AB) are moves in one of the action parts.

### Reset

No reset trick.
