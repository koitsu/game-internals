# Monster Party (U)

Monster Party (USA).nes

- MD5: a6b5b6ee5e35b8d7caa62af56ad7d159
- SHA1: f01328b8f142e0db2579691b5ef0f5fda5b5376c
- SHA256: 19bdf783d014315cc97efae714e1eb177b301bab0091d011647b58da883f3ce3

## Secrets

### Start at any round

1. On the password screen enter **0, 5, 5**.
2. Choose the field SPACE in the bottom row (the third of five). This leaves the fourth place empty.
3. Enter one digit for the round:

| Digit | Round |
|---|---|
| 0 | 1 |
| 1 | 2 |
| 2 | 3 |
| 3 | 4 |
| 4 | 5 |
| 5 | 6 |
| 6 | 7 |
| 7 | 8 |

4. Choose END at the bottom right.

Confirmed: tried in the emulator with 7 (round 8). The others come from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C1F3, RESET $FFD8, IRQ $C0C0.

Status: **from code; the password was run in MesenCE with 7 in the fifth place.**

Pad routine: $C621. `$0467` / `$0468` controllers 1 and 2 held, `$0469` / `$046A` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: stage select password

On the password screen enter **0 5 5**, leave the **fourth place empty**, and put a digit from **0 to 7** in the **fifth place**. Then choose the end field at the bottom right.

| Fifth character | Stage |
|---|---|
| 0 | 1 |
| 1 | 2 |
| ... | ... |
| 7 | 8 |

- To leave the fourth place empty, use the field in the bottom row that moves the cursor to the right. It is the third of the five.
- What stands in places 6 to 9 does not matter.
- Seen in MesenCE: 0 5 5, SPACE, 7, END gives "ROUND 8 START!". The third field is labelled SPACE.

How it works: bank 4 $9C4D compares the entry with a list at $9C83 (`00 05 05 80 FF`; $80 is an empty place) before the normal password check. If it matches and the next
character is below 8, that character goes straight into the stage number `$97`.

### Leftover: both controllers at the start of a stage

At $80C5 the buttons of both controllers are added and compared with $CF. The branch after it goes to the next instruction either way, so it has no effect.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 4 $94AF, $9566, $9633, $9660 | D-pad, Select, Start, A | title and continue menu |
| bank 4 $9763 to $987F | D-pad, A, B | password |
| bank 4 $931C | Start | pause |
| bank 4 $8202 to $8D54 | all | play |

### Reset

No button is read there.
