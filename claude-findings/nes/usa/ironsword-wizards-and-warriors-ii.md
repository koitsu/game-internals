# Ironsword - Wizards & Warriors II (U)

IronSword - Wizards & Warriors II (USA).nes

- MD5: d0c0c9ca17e3206287c5ca3e874d6052
- SHA1: dc31ef962d9f727b9c60e97efe92717c7304ae97
- SHA256: f5f90c7cab4011ca55bf60fef436691bc1d8707be6eff84d64b2661c636afe8f

## Secrets

### 255 lives

You need two controllers.

1. On the title screen hold **Up** on both controllers.
2. Press **Start** on controller 1.

The bar at the bottom of the screen shows no number for so many lives.

Confirmed: tried in the emulator.

### Always win the bonus game in the shop

1. On the title screen hold **Up + Select + B** on controller 1.
2. Press **Start**.
3. In a shop choose **BONUS CHANCE**. You need some money for it. A skull falls from the top into one of four cups.
4. For your first 40 games the skull always takes the same order. Put your bet on these cups, counted from the left:

| Game | Cup |
|---|---|
| 1, 5, 9 ... | 1 |
| 2, 6, 10 ... | 4 |
| 3, 7, 11 ... | 3 |
| 4, 8, 12 ... | 2 |

Each win gives you more than you paid.

Confirmed in the emulator: six bets in a row won. Without the code the same six bets all lost. (The shop was entered and the money was set there by hand.)

You can use both secrets together, by holding both sets of buttons.

## Technical details

Mapper 7, 16x16K PRG, CHR RAM. NMI $FFDD, RESET $FF91.

Status: **from code; both codes were run in MesenCE.**

Pad routine: bank 0 $A021. `$19`/`$1A` held/new for controller 1, `$1B`/`$1C` for controller 2.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: 255 lives

**On the title screen hold Up on both controllers, then press Start on controller 1.**

$81AC sets the number of lives `$F6` to $FF instead of 3. The start of a stage leaves a number that high alone ($8AF5).

- You need a second controller.
- It was not worked out how the lives counter on the screen shows 255.

Seen in MesenCE: `$F6` is 255 and still is when the first stage begins. The bar at the bottom of the screen shows no number for it.
The second code puts 40 in `$0632`.

### Secret 2: the bonus game in the shop is no longer random

**On the title screen hold Up + Select + B on controller 1, then press Start.**

$81BA puts 40 in `$0632`. This belongs to the gambling page of the shop (bank 1 $DBFB, `$0166` = 3). You pay, choose a place, and an object falls from the top. On the way
it is sent left or right twice (bank 2 $8FB3 and $907A), normally by a random number. If it lands on your place ($DB19-$DB26), you win. While
`$0632` is not zero, that number is used instead, and it counts down by one per game. So for the first 40 games the results come in **a fixed order that
repeats every four games**, and you can know where to bet:

| Game | `$0632` before | First turn (bit 1) | Second turn (bit 0, after the count went down) | Cup |
|---|---|---|---|---|
| 1, 5, 9 ... | $28 | 0 = left | 1 = left | 1 |
| 2, 6, 10 ... | $27 | 1 = right | 0 = right | 4 |
| 3, 7, 11 ... | $26 | 1 = right | 1 = left | 3 |
| 4, 8, 12 ... | $25 | 0 = left | 0 = right | 2 |

The two turns use the number the other way round: 0 is left at the first bone and right at the second.

Seen in MesenCE (26 December 2026): Up + Select + B, then Start, put $28 in `$0632`. The shop was entered by hand (page 5 of the list at $8842, `$47` = 5) and money was given by hand (`$8A`-`$8C`). Bets on the cups 1, 4, 3, 2, 1, 4 all won, 290 more each time. In the same run without the code all six lost 100 each. An earlier version of this file took the falling object for a flying enemy.

You can use both secrets together.

### Passwords

12 characters, with a checksum ($B9FE). No special words. The password stores the place, the items and the lives (up to 3).

### Other checks

| Where | What it does |
|---|---|
| $84B3 | Start pauses |
| $8415, $859F, $86C3 | A button skips a screen |
| $9B45 (bank 1) | Shop: D-pad and A |
| $9DFC (bank 1) | Password keyboard |

### Reset

RESET compares six bytes at `$06FA` with a table to see a warm start, and then skips part of the opening. No button
check, no Reset counter.
