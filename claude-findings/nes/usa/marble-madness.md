# Marble Madness (U)

Marble Madness (USA).nes

- MD5: 383be45df6d37550de0b46defc328638
- SHA1: 845ce8763d5266b88c4256fce266a264f3fad719
- SHA256: 1cb316770b2127666b412034a508f8209c1f1520a2bf751fea8fb300628cd91d

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 7, 8x16K PRG, CHR RAM. NMI $FF9C, RESET $FFC4, IRQ $FFC3.

Status: **from code, not yet run.**

Pad routine: bank 1 $BB7C. `$22` / `$23` controllers 1 and 2 held, `$0C` / `$0E` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

These are the places that read the buttons:

| Where | Buttons | What for |
|---|---|---|
| bank 0 $83F4, $8410, $928D | Start, any | leave the title, demo and score screens |
| bank 0 $84C7 | Select, Start | 1 or 2 players, begin |
| bank 0 $856D | Up, Down, A | choose 90 or 45 degree control |
| bank 0 $90F2 to $914C | D-pad, A | enter initials |
| bank 0 $9AF4, $9FBD | Start | pause and unpause |

The initials are not compared with anything.

### Reset

No button is read there.
