# City Connection (J)

City Connection (Japan).nes

- MD5: ac4824fa7d6546261cd006d57f4d9bf3
- SHA1: ea2e8d9a61f2239739b4d0686a5d26607c4f8b49
- SHA256: 940f588e324c3739117ea17e7c27620b44727762e07fa852f797387f00bfc1ce

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 87, 1x16K PRG, 2x8K CHR. NMI $869E, RESET $8000, IRQ $873F.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$1D`/`$1E` raw, `$19` current player. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
