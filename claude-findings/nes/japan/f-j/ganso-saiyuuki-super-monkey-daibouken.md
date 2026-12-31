# Ganso Saiyuuki - Super Monkey Daibouken (J)

Ganso Saiyuuki - Super Monkey Daibouken (Japan).nes

- MD5: d202b6670e42c9b4eefaa0c57156d910
- SHA1: 67302578000fb0406e317576c3544496c47ab3e3
- SHA256: 189606e3e73a1f13a564cc82374e4311124bd130b3c9cdcac008254643d06014

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $ADF9, RESET $F049, IRQ $FFF0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0320`-`$0327` (A, B, Select, Start, Up, Down, Left, Right; one byte per button), new presses in `$0330`-`$0337`.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
