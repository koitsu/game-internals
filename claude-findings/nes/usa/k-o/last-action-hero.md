# Last Action Hero (U)

Last Action Hero (USA).nes

- MD5: 4c3a87c081d5ab16ae1a14b3b1e354f8
- SHA1: 176854ca32af149e18edc88323f91de32cda4d3e
- SHA256: 3138d1e85f72e68bd1eeb41b6c07e8aadc6375f2a9e2fe9042d57eeaa5ea6852

## Secrets

None found. The places where the game uses the buttons were read in its code. The continue screen looked odd in the code and was tried in the emulator: it is an ordinary one.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB84, RESET $E000, IRQ $F7C3.

Status: **the button checks were read in the code, the continue screen was also run in MesenCE; no secret found.**

Buttons: `$3D` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The continue screen ($E510-$E55C) waits in both of its ways ($E537, $E546) until `$3D` is FF, as if all eight buttons had to be held. In MesenCE the loops ended by themselves: a button during the countdown gave three new lives and one continue less, and without a button the game went back to the title. The game over was forced with `$6B` = FF.

The test at $E82D is an ordinary one of play. `$065A` and `$065B` belong to the demonstration.
