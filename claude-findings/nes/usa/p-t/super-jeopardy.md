# Super Jeopardy! (U)

Super Jeopardy! (USA).nes

- MD5: fc67c207615e35c5a857ae154f87ec1e
- SHA1: 263f93d6f2046021901944f23ffef4766356c64e
- SHA256: ed74b17caa1270a5f5d0d78371b458968d2ba159613afc3b046355b8d2f2ab76

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C4A2, RESET $FFF0, IRQ $FFF0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0741` and the bytes after it. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game reads more bits than a controller has and compares them (`$073C`-`$073F`) to see whether an adapter for four players is connected. This is no button code.
