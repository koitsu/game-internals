# Double Dragon (J)

Double Dragon (Japan).nes

- MD5: 91cd2063ee7adfe58817b1008a13b87c
- SHA1: e54debe7bbeb69017a7f8f8ebc3254973d2d6dad
- SHA256: 58e048593d38f854b02ac542b67560ac38d0af1afc7f54f53b48f8fcf9a290eb

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FF16, RESET $FFE8, IRQ $E165.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $FDAE. `$F5` new, `$F7` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

| Where | What it does |
|---|---|
| $E2CB, $E0DC, $E120 | Select: menu |
| $E58E | Start pauses |
