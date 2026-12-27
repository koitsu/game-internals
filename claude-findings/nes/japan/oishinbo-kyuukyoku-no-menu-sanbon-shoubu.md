# Oishinbo - Kyuukyoku no Menu Sanbon Shoubu (J)

Oishinbo - Kyuukyoku no Menu Sanbon Shoubu (Japan).nes

- MD5: 3e9f36b5ffee27bdb35828b42f9affcd
- SHA1: dc380990a00d8eb8f9148901b3fd62f27cf2ca72
- SHA256: 1106078dc7d5ddebf007aef0814ff17838fa94aa47da31940cbae7bc2a70a9b9

## Secrets

No secret was found. All places where the game looks at the buttons were read by hand. They are all ordinary menus with one button at a time, and controller 2 is never used.

Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C1D8, RESET $C000, IRQ $C25A.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: not found by the scan.

### Result: not checked

The open points were read by hand later; see the end of this file.

The scan did not find where this game keeps the buttons, so nothing can be said about secret codes. The code has to be read by hand.

### Buttons, read by hand

Correction: the button variables are known now. The controllers are read at bank 7 $D142 and $D181. Held buttons are in `$22`/`$23`, new presses in `$26`/`$27`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

`$26` is used in only 10 places: bank 0 $B0A6, $B70A and bank 7 $CEC9, $D01F, $D71B, $D843, $DE23, $EDF2, $EE10 and the pad routine. All are menus that test one button. `$27` (controller 2) is never used.
