# Metal Gear (U)

Metal Gear (USA).nes

- MD5: 0e514c68eb8d82342a71a74c6d52499b
- SHA1: 9f7448fddaedc1801e2970e50722ac3cfacd19b8
- SHA256: 79095355436222161cb3841ff9b5c7a572e77af11461935e433bd6e8dfd0f164

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

There are no special passwords either.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C06C, RESET $C001, IRQ $C0B7.

Status: **from code, not yet run.**

Pad routine: $FF26 and $FF00. `$F5` / `$F6` controllers 1 and 2 new, `$F7` / `$F8` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

Controller 2 is read but never used.

### Passwords

25 characters, unpacked at bank 3 $B8C3 and checked at $BA0A. The check is a sum over the first 24 characters plus limits: rank 1 to 4 and
upper limits for the ammunition counters. No word is singled out.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $FF5D | Start, Select | title and demo |
| $C253 | Select, A | new game or password |
| bank 3 $BAC5 | D-pad, A | enter the password |
| $C2B3, bank 2 $BD7A | A, B, D-pad | password display, continue menu |
| $D72C | Start | pause |
| $D7FB, $D8A6 | Select | open and close the menus |
| bank 5 $B861 | Up, Left, Right held | transceiver |
| $E1B3 to $EF25 | all | play |

### Reset

RAM is compared with a pattern at `$07F0` to keep the high score. No button is read.
