# Final Fantasy II (J)

Final Fantasy II (Japan).nes

- MD5: 4175fc8f00ff6644921d9d816391b3a1
- SHA1: 4a02d61982966205cdf3a4d27381d610515eb494
- SHA256: f9a5ab86d21f002e387ef4552f0288e58ee5d2516979dc59371e436fe43e58fb

## Secrets

### Double speed for the airship

1. Fly the airship and keep holding a direction.
2. While you fly, press **B** again and again, about 31 times. The airship suddenly flies twice as fast.
3. From then on every press of **B** switches between normal and double speed.

Keep flying while you press. If you stand still and press more than 31 times, you miss the right moment and must go on to 63.

The trick stays in your saved game.

Confirmed in the emulator. (The airship was given there by hand, near the start of the game.)

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $0100, RESET $FE2E, IRQ $FEBC.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $DBB5. `$20` held; `$22`-`$25` count presses of Select, Start, A and B.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: double speed for the airship

Bank 15 $D45D-$D4AA chooses the speed for every step on the world map. In the airship (`$42` = 8) it looks at `$25`, the number of B presses since the map was opened:

- If the last five bits of `$25` are 31 ($1F) when a step begins, bit 0 of `$601A` is set. So the count must be 31, 63, 95 ... at that moment.
- Once the bit is set, the speed is 8 if `$25` is odd and 4 if it is even.

`$601A` is in the saved area, so the trick stays with your saved game.

Seen in MesenCE (26 December 2026): the world map was opened by hand and `$42` and `$46` were set to 8. Right was held for 32 frames each time:

| B presses before the step | `$601A` | Squares |
|---|---|---|
| 30 | 0 | 8 |
| 31 | 1 | 14 |
| 32 | 0 | 8 |
| one more after the trick | 1 | 8 |
| again one more | 1 | 14 |

With Right held all the time and 39 presses, the trick was on as well.

### Other checks

| Where | What it does |
|---|---|
| $C181 | World map: hold B and press Select for the map, once you have the item for it (`$601A` bit 1). This is a normal feature |
