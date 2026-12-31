# Pictionary - The Game of Video Quick Draw (U)

Pictionary - The Game of Video Quick Draw (USA).nes

- MD5: a369acf0e8c1e3e27695bc8931975425
- SHA1: 401d90271c89014e4d7473725385a62a512c988d
- SHA256: 221fe616edf6d85d8605e3a5ee5e23a9e14c14055b78d1e2e6297eb6cb37c910

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF00, IRQ $C239.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$07`/`$08` held; `$09` to `$10` one byte for each button, new when it is 01 in the top bits.

The tests of $07A4 to $07A6 that the script found belong to the sound program.
