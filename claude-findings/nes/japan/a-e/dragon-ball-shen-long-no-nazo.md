# Dragon Ball - Shen Long no Nazo (J)

Dragon Ball - Shen Long no Nazo (Japan).nes

- MD5: b5b0d9a7624f12e39ca0048ffe6b7b77
- SHA1: 11d42cac06ad78f8b138fe87209fb170df8f1ceb
- SHA256: 2a7e4c99771c4292cc9d1261a01af1d93f4d94e6865d1c257e2a19fc4dca6451

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Parts of a test mode of the makers are still in the game, but they cannot be used.

## Technical details

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $FCAD, RESET $FF88, IRQ $FCB0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$DF`/`$E0` controller 1, `$E1`/`$E2` controller 2.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.

### Leftover

Controller 2 once gave energy (Down), walked through walls (A) and went to the next level (B). The game jumps over all three (bank 0 $8095, $84D0, bank 2 $8A14).
