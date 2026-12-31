# Field Combat (J)

Field Combat (Japan).nes

- MD5: 2d27a4803a20025e4721b1f959079e69
- SHA1: ef4a7954a80fd60c6da19e783924b5b132f579b0
- SHA256: b73c3cff9f4011d7340d8f94b75480fbd4082e2b1e2475db0aaa9b691be6e153

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $84F8, RESET $8000, IRQ $855A.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$1C` controller 1, `$1D` controller 2, `$1E` before, `$18` in the game. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The title tests Start and Select ($C8E0), the game Start for the pause ($C95C), A, B and the directions.
