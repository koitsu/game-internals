# Downtown - Nekketsu Monogatari (J)

Downtown - Nekketsu Monogatari (Japan).nes

- MD5: 9919775c755a296c2e996caa90c3c8eb
- SHA1: ba47f7dd17b3cae560bce6166704bb65e9882a36
- SHA256: fcb87ce0af087f798a94bd42da2c6ab7a9501a9b8c5c716aae2b21dfe44cb125

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Parts of a test mode of the makers are still in the game, but they cannot be used.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF5E, RESET $FF85, IRQ $F1D9.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$F0`/`$F1` held, `$EE`/`$EF` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.

### Leftover

Bank 7 $F98C: A + Select goes to the next area, but nothing calls it.
