# Magmax (U)

Magmax (USA).nes

- MD5: 66e1290984725ac10cef8dc1a2846e7d
- SHA1: ce75f0621c963ee1fa2c347ff9ce9192fc6886cc
- SHA256: c83ed4e6fa95bfce35efa078e9b4e5571361a7a8731d5bad676e9b2847ad992d

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $BD33, RESET $BC33, IRQ $BC33.

Status: **from code, not yet run.**

Pad routine: $CF87. `$50` / `$51` controllers 1 and 2 held, `$54` / `$55` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

These are all the places that read the buttons:

| Where | Buttons | What for |
|---|---|---|
| $CB85 | Select | title: 1 or 2 players |
| $CBB4 | Start | title: begin |
| $CBF0, $E5B6 | Start, Select | leave the demo or the score screen |
| $C5B7, $CA6F | Start | pause and unpause |
| $C5C7 to $C660 | D-pad, A, B | play |

### Reset

The reset code compares 128 bytes at `$057E` with its own first 128 bytes ($BC42). If they match, the console was reset rather than switched on,
and the high score is kept. Resets are not counted and no button is read.
