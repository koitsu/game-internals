# Kung Fu (U)

Kung Fu (Japan, USA) (En).nes

- MD5: 80f3e8672c5642249fc070e335a93180
- SHA1: b36ece8fc8330c36716a7eb19874c31fc5f14287
- SHA256: 2275213352411a23df7428496ad03991348ddee3034ac6db83d2d16f0d1f8554

Kung Fu (Europe, Hong Kong) (En).nes

- MD5: 7a31c3f8fd40f047bba9acb46e734230
- SHA1: 77fdc3b491e65655fa00131df301bb6a3e7e57ca
- SHA256: c0f77647578744c44f9d511520f3beaad233edf024b657694e6e769c3605f3eb

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $82D6, RESET $8258.

Status: **from code, not yet run.**

Pad routine: $8FC5. `$14`/`$15` controller 1, `$16`/`$17` controller 2, `$6A` the pad of the current player.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $8471 | Select, Start | title |
| $836C | Select, Start | end the demo |
| $88E4 | Start | pause |
| $892D | Start | skip a wait |
| $A4C0 to $A5A0 | D-pad, A, B | play |

### Reset

RESET looks for $A5, $5A in `$051E`/`$051F`. If they are there, the high score is kept. No Reset counter and no button check.

### Variation: Europe, Hong Kong

Same result: all 9 uses of the button variables are the same.
