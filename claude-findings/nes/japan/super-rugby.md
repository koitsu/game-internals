# Super Rugby (J)

Super Rugby (Japan).nes

- MD5: 628056d10c417eb22fcaddd41e822e2e
- SHA1: 63a8a327441d31fbfe3a141b71ca1bd332e0ca2d
- SHA256: 8aecc3e8cf4d7b1d22815630e404d991eb4db66ef62cb552dd78c0ef8124ef4c

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0AE, RESET $FFDA, IRQ $FFF0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0419`/`$041B`, `$041A`/`$041C`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
