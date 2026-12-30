# Baseball (J)

Baseball (Japan) (En).nes

- MD5: 24030c80b5e147a670dfdbfe2a5ebbc3
- SHA1: fec58420d8f5e31790b0bcfd1f62d4587198723a
- SHA256: e3b36a113bb14c07b7d7bf8bb96d2e7088f48f6d5c6fdc2cfef7f1cfc1069845

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C000, RESET $C3C5, IRQ $C3F8.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$15`/`$16` new, `$11`/`$12` previous. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
