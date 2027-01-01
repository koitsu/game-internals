# Space Hunter (J)

Space Hunter (Japan).nes

- MD5: cce5c035b1b1e487004e83f41d510475
- SHA1: 3e33b5eb0e6982a6245600340dfaeb1cfa3758aa
- SHA256: 537c20ef7f4a8ba3dd00b6b5f92956bc4fc6b9524577af5a259893a822840f75

## Secrets

### Full power

1. On the map of the planets hold **A + B + Right** on controller 2.
2. Fly to a planet with controller 1 and keep holding until you are inside.

POWER is now 255, far more than the 20 that you start with. There is a second gift: every time you press **Start** to look at the map and the items, your LIFE is full again.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $81A2, RESET $8000, IRQ $8761.

Status: **read in the code; confirmed in MesenCE.**

`$1C`/`$1D` held on controllers 1 and 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 0 $9653: `$1D` with all bits of $C1 puts $FF in `$CC` (20 at the start, as POWER on the screen) and sets `$E5`. With `$E5` set, bank 1 $F3F0 draws the number `$0732`, and $FDFE, which runs when Start is pressed, copies `$0742` (the largest LIFE) to `$063E` (LIFE).

### Seen in MesenCE

Seen in MesenCE (31 December 2026): with the buttons held `$CC` = $FF and `$E5` = $C1, without them $14 and 0. `$063E` was set to 1 by hand; after Start it was 6 with the secret and 1 without it.
