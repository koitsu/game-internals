# Space Hunter (J)

Space Hunter (Japan).nes

- MD5: cce5c035b1b1e487004e83f41d510475
- SHA1: 3e33b5eb0e6982a6245600340dfaeb1cfa3758aa
- SHA256: 537c20ef7f4a8ba3dd00b6b5f92956bc4fc6b9524577af5a259893a822840f75

## Secrets

### Full power

Hold **A + B + Right** on controller 2 while a planet is being entered. By the code POWER then becomes 255, far more than the 20 that you start with, and one more number is shown on the screen.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $81A2, RESET $8000, IRQ $8761.

Status: **read in the code.** Nothing was run. In MesenCE the map of the planets was reached, but no planet was entered.

`$1C`/`$1D` held on controllers 1 and 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 0 $9653: `$1D` with all bits of $C1 puts $FF in `$CC` (20 at the start, as POWER on the screen) and sets `$E5`. With `$E5` set, bank 1 $F3F0 draws the number `$0732`, and $FDFE copies `$0742` to `$063E`.
