# Artelius (J)

Artelius (Japan).nes

- MD5: 08551b017cffbc58d0213276a5d53ca2
- SHA1: d19c10e83b7eaf670259ae3064c7b889182f8bbd
- SHA256: 549fa1f89d960edcc33044ea7a309e2fb3bcbd226611f39fe2c998edce3905b7

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C0E2, RESET $C000, IRQ $C000.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C2FD. `$62`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
