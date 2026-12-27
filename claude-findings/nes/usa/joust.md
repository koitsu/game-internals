# Joust (U)

Joust (USA).nes

- MD5: 91e202a7560e18cb69abf3a352cdd683
- SHA1: 050eabcd02ea9e5af7dfbb24b3ca20614d23c1ba
- SHA256: 9c47a4797cdf3e46f068020ca6cd6ebfc5ee06d3083b12ded656051a1368ee4e

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 3, 1x16K PRG, 2x8K CHR. NMI $FEB2, RESET $FE50.

Status: **from code, not yet run.**

Pad routines: $CEF6 in the game (`$18`,x flap, `$16`,x direction), $DF68 on the title screen, $FFA6 for the pause.

### Result: no secret codes found

The routines keep only what the game needs: A or B to flap, left or right, Select and Start. There is no code that
could recognise a sequence or a combination.

### Other checks

| Where | What it does |
|---|---|
| $DF7D | Title: Select chooses one of the four game types (`$E7`) |
| $DFA8 | Title: Start begins |
| $FF2F, $FF3C | Start pauses |

### Reset

RESET keeps the high scores if nine bytes at `$010C` are right. No button check, no Reset counter.
