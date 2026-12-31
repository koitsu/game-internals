# Hokuto no Ken (J)

Hokuto no Ken (Japan).nes

- MD5: 3c8d0ad9cd5219b3a39a9b73a241d332
- SHA1: b9dcd6b5e4defc99dba1fb155a7eab2f114b1d37
- SHA256: f2cc1d9b3ba0ce7ba69740cea4a66e68f14f1be76834f8606572c30d6d9cb665

## Secrets

### Player 2 is turned around

1. On the title screen hold **A + B + Down + Left** on controller 2.
2. Make noise in the microphone of controller 2 until it was heard at least **10** times.
3. Press **Start** on controller 1.

In a game for two, the second player's directions are then turned around: up is down and left is right.

Confirmed in the emulator: the game accepts the code. The turned directions come from the code.

### Doors

Stand at one of the hidden or open doors and hold **A + B + Up**. The hero goes in and comes out in another part of the stage. The four stages with doors (1, 2, 3 and 5) have 44 of them.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8E03, RESET $8106, IRQ $8E53.

Status: **read in the code; tried in MesenCE.**

`$02` held on controller 1, `$03` on controller 2, `$04`/`$05` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 0 $BDAA counts microphone pulses in `$E2` (`$07` & 4). $BE00: `$03` & $63 = $63 and `$E2` at least 10 copy it to `$0F`. With `$0F` set, $920D turns the directions of controller 2 around with the table at $91CE, and $91B5 lets player 2 play with these alone.
- Doors: $9AC0 compares the place with a list of the stage (pointers at $9B0D; screen, X, room; 5, 10, 14 and 15 places) and sets bit 7 of `$4A`; $8BA1 then wants `$02` & $13 = $13.

The American version (Fist of the North Star) has the same doors with A + B + Right, and the first code only as a dead leftover: the NES has no microphone, and the part that uses it is skipped.

### Test notes

With 11 noises `$E2` = 0B, and after Start `$0F` = 0B.
