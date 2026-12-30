# Break Time - The National Pool Tour (U)

Break Time - The National Pool Tour (USA).nes

- MD5: d78848011d0f431edbc10222934a72a1
- SHA1: 26771cfe092ea57003a23a4d089d21eed9417687
- SHA256: dbcecd769c0f8055351d432e0c683c136bd9625479aa63dab88d0dfbbbe720de

## Secrets

### Skip a match

In the NATIONAL POOL TOUR hold **A + B + Select** on controller 1, without Start, while you leave the screen of the city. The match counts as won. After the fifth city comes the ending.

Not tried yet: this comes from reading the game's code.

### Weaker computer

You need two controllers. While the computer thinks, hold exactly **Select + Up** on controller 1 and **A + Down + Left** on **controller 2**. The computer then does not look for a good shot.

Not tried yet: this comes from reading the game's code. How badly it plays then is not known.

### No music

Hold **Select** when you leave the title screen. Some or all of the music stays off.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C571, RESET $8000, IRQ $C5EE.

Status: **from code.** Nothing was run.

Buttons: `$58`/`$59` held, `$56`/`$57` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Match: $C216 `and #$0F; cmp #$07`, then $C2D1.
- Computer: bank 3 $87FC compares `$58` with $14 and `$59` with $61, then jumps over the search ($88B3).
- Music: $C1B6 stores $FF in `$C5`; bank 6 $8057 then ignores sound numbers below $10.
