# Wayne's World (U)

Wayne's World (USA).nes

- MD5: c0b0434de9a6409ff2722df382e03483
- SHA1: 4af32878b6c1a6a89dc9570c9af620fbd23e7659
- SHA256: 6d0753b723cfb1437989840a46c97f94e64473cee2f215183673ef60e1ce48a4

## Secrets

### Skip levels

1. During play press **Start** (pause).
2. Press **A, B, A, Select**. A sound plays after each right button.
3. Press **Start** again. The figures do not move now.
4. Press **B** to go to the next level, as often as you like.
5. Press **A** to play the level that you see.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $D7E3, RESET $FE47, IRQ $D93F.

Status: **read in the code; tried in MesenCE.**

Buttons: `$0417` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- The pause loop, bank 7 $F8E6, compares `$0417` with the list 80 40 80 20 at $F9A2 and counts in `$07DB`. After four `$07DA` = $FF.
- With `$07DA` set, bank 0 $82F1 jumps to $8BC7 instead of the play: B loads the next of the six levels in the table at $8BF0 (`$07B7`), A clears `$07DA`.

### Seen in MesenCE

`$07DA` became $FF; each B showed another level (donuts, club, alley, studio). After A the level could be played.
