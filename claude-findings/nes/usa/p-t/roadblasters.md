# RoadBlasters (U)

RoadBlasters (USA).nes

- MD5: 20f66355ff0828ba453738423e20a5f9
- SHA1: 3b3da90698b96603129cff000fb2ce7724273967
- SHA256: 3da7c86373186745ae6134fa7a4f4a73984f2b50c7c343f7727e2c11b54be8be

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D9E8, RESET $CE7E, IRQ $DA4A.
Status: **from code, not yet run.**

Pad routine: bank 7 $F787. Held buttons in $0223, previous in $6A. Controller 1 only.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

Every place that reads the buttons is a normal control. Controller 2 is never read.

### Other checks

| Where | What |
|---|---|
| $FB2A | Left/Right pick the starting rally |
| $BAA1 | Initials entry |
| $F863 | Start pauses |
| $DA02 | Any button ends the demo |

### Reset

No reset counter and no reset trick found.
