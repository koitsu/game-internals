# Toxic Crusaders (U)

Toxic Crusaders (USA).nes

- MD5: b04a8ae91f6955984bb8c541950fbdf5
- SHA1: 5a83a65d6351e96a7ac3e3f0b755d92ae0e1f7f3
- SHA256: ed9d3414c84e78858306e6cbfcd231e2e85ec1e2440ac5e6c6a32067069be3b7

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

At one place in the game you must turn the D-pad round (**Up, Right, Down, Left**, twice) to get free or to turn something. That is part of the game.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C47E, RESET $FFD0, IRQ $C525.

Status: **from code, not yet run.**

Pad routine: see below. `$45`-`$49`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

The table at bank 4 $AA24 (Up, Right, Down, Left, twice) belongs to an object in the game: you must turn the D-pad round to get free or to turn something.
There is no other table of buttons.
