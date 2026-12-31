# Gauntlet II (U)

Gauntlet II (USA).nes

- MD5: 12c60282cb554c0560bb2a90b6b4caf7
- SHA1: 2337c89345e82ca57b5ccaf2253b5b634fbcb9cc
- SHA256: 30cb3c53261de04d59763d8b9bcfcbb761da5a612ca74bbf755579f4984d2ed1

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F65F, RESET $F6C2, IRQ $F69D.

Status: **from code, not yet run.**

Pad routine: bank 7 $F7E1. Y chooses the pad: 0 and 1 are controllers 1 and 2, 2 and 3 the third and fourth pads of a
four-player adapter. `$00` is held, `$06` new (D-pad bits stay on while held).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

Only two places call the pad routine, and every test after them uses one plain button mask:

| Where | What it does |
|---|---|
| Bank 7 $C58D (called at $C1B8, $C2DF, $C496) | Goes through all four pads and asks for any of A, B, Select, Start |
| Bank 7 $E38F | Choosing a character: a direction chooses, any other button confirms |
| Bank 7 $E4AD | In play: Select or Start pauses, A uses magic, B shoots, D-pad moves |
| Bank 7 $E4C4 | During the pause: any button continues |
| Bank 7 $E855 | D-pad direction for one special movement routine |

There is no password.

### Reset

RESET clears the hardware and starts over. No button check, no Reset counter.
