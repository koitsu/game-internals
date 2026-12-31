# Break Time - The National Pool Tour (U)

Break Time - The National Pool Tour (USA).nes

- MD5: d78848011d0f431edbc10222934a72a1
- SHA1: 26771cfe092ea57003a23a4d089d21eed9417687
- SHA256: dbcecd769c0f8055351d432e0c683c136bd9625479aa63dab88d0dfbbbe720de

## Secrets

### Skip a match

In the NATIONAL POOL TOUR hold **A + B + Select** on controller 1, without Start, on the map and keep holding while the text about your opponent appears. The screen closes by itself and the match counts as won. You travel to the next city.

You can hold the buttons all the time: all five matches are skipped and the ending comes.

Confirmed: tried in the emulator, from the first city to the ending.

### Weaker computer

You need two controllers. While the computer thinks, hold exactly **Select + Up** on controller 1 and **A + Down + Left** on **controller 2**. The computer then does not look for a good shot.

Not tried yet: this comes from reading the game's code. How badly it plays then is not known.

### No music

Hold **Select** while you switch the console on. The title screen and the main menu then have no music.

Confirmed: tried in the emulator for the title screen and the main menu. The rest of the game was not checked.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C571, RESET $8000, IRQ $C5EE.

Status: **from code; the skipped match and the silent music were run in MesenCE. The weaker computer was not.**

Buttons: `$58`/`$59` held, `$56`/`$57` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Match: $C216 `and #$0F; cmp #$07`, then $C2D1.
- Computer: bank 3 $87FC compares `$58` with $14 and `$59` with $61, then jumps over the search ($88B3).
- Music: $C1B6 stores $FF in `$C5`; bank 6 $8057 then ignores sound numbers below $10. $C1B6 runs once, at frame 12 after power-on, before the title screen.

### Emulator notes

Nothing was set in RAM.

- Match: with `$58` = 7 held, $C216 went to $C2D1 five times (`$AB` = 0, 1, 2, 3, 4), then the ending "YOU HAVE FINALLY BECOME AMERICA'S NO.1 HUSTLER". Without the buttons the match starts.
- Music: Select held from power-on gave `$C5` = $FF. Writes to $4000-$400F in 600 frames of the title: 394 without, 14 with; in the next 600 frames after Start: 803 without, 0 with. Select held only when Start is pressed on the title does nothing.
