# Chubby Cherub (U)

Chubby Cherub (USA).nes

- MD5: 549d257d41e2649ead22fb8116767fac
- SHA1: d1e5359f2023676676978e21836603236cd1f786
- SHA256: bc6b2a20465549cadccc598130fcbba0ad2d0ec48d8070a20b69ed36df0ba897

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $82B7, RESET $8000, IRQ $8331.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$F2`/`$F3` raw, `$F0` current player, `$F1`/`$F4` previous. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
