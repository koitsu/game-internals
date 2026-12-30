# Chibi Maruko-chan - Uki Uki Shopping (J)

Chibi Maruko-chan - Uki Uki Shopping (Japan).nes

- MD5: 1c4a0bab012e3421067ed8c9638b52a1
- SHA1: 4e41d31c00e0336b0a9b8902100792f42ea88d03
- SHA256: e2f29095f6fe63af1d9b1f9450d044e9fb4c91634fd4ffd3ba459b148b354d50

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $F5A2, RESET $F521, IRQ $F521.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$1C`/`$1D` raw, `$1A`/`$1B` new, one byte for each button in `$30`-`$3F` and `$40`-`$4F`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
