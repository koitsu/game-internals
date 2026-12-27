# Mendel Palace (U)

Mendel Palace (USA).nes

- MD5: f20da12c8541b1569110f09614b40685
- SHA1: 1b71349b8e572510d1e39702646bee5290059bce
- SHA256: 87585d3eedda5c36eaad9c45b80ebe860a1147b71d34d40c4c5ddbac8e5b2cd5

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FF16, IRQ $C068.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 2 $81FA. `$46`, `$47`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
