# Halley Wars (J) (disk)

Halley Wars (Japan).fds

- MD5: b98bd57d88ab94e27df836ff8d1bd637
- SHA1: 57def4cee65ab0f7eeac02940411c6334e45ce5f
- SHA256: fb66178c0135cfedb108dd9e3fc3c87dfb8f078a463413b33e12e455bdcde54f

## Secrets

Both use controller 2 and the bomb.

### No damage

1. While flying, press **A** on controller 1 to use a bomb. You need the item for it.
2. Hold exactly **A + B** on controller 2 until the screen stops shaking.

Hits no longer hurt the ship. The same again switches it off.

Confirmed: the game switched it on in the emulator. The bomb was put in by hand and exploded with A. That hits do nothing then comes from reading the code.

### Best weapons at once

Do the same, but hold exactly **Up + Right** on controller 2 while the bomb explodes. The weapons go to their highest level.

Confirmed: tried in the emulator, with the shaking of the screen started by hand. The ship then fired the strong shots.

## Technical details

Status: **read in the code.** Run in MesenCE. The game waits at PLEASE SET SIDE B after Start; with the disk turned the flight begins.

`$10` held on controller 1, `$16` held on controller 2, `$14` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- File 15 $93C0 sets the counter of the shaking screen, `$0597`, to $10 when the bomb explodes, if `$AE` = 0.
- When `$0597` reaches 0 (file 3 $CE4A) and `$AE` = 0, `$16` = $03 changes `$056E` over (item 9 at file 15 $8778 looks at the same variable), and `$16` = $90 puts 5 in `$0517`. At $872B this becomes `$0550` = 4 and `$0551` = 5.
- File 4 $91FF: A + B on controller 2 when `$0579` becomes 2 skips one more step of a scene. What is seen then was not checked.

Seen in MesenCE (30 December 2026): `$0513` = 2 (the bomb), a bomb at `$0557` by hand, A pressed: `$0585` went 2, 4, 0, and with `$16` = $03 `$056E` went from 0 to 1. With `$0597` = $10 by hand and `$16` = $90: `$0550` = 4, `$0551` = 5; without controller 2 `$056E` did not change. `$056E` is also 1 for a while after a new ship starts, so the test began with 0.
