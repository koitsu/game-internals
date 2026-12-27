# Parodius da! (J)

Parodius Da! (Japan).nes

- MD5: 93edead96a12320b9958b0bcbd911675
- SHA1: fc8ee2c4d869b1d09ad4d66d3c2d557336a6560d
- SHA256: ef1dd05ad5b6095d1d8e9a9f81fcb549b5cf0248779d4e76eb7bd9b139de4c9a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $FEA1, RESET $FE41, IRQ $EC16.

Status: **from code, not yet run.**

Pad routine: $FF91, reads both pads twice and drops the frame if the reads differ. New presses `$40` / `$41`,
held `$42` / `$43`. `$F8` / `$F9` are a second copy of the new presses.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

No routine compares the buttons with a sequence, counts presses, or asks for an unusual combination. The
Konami code is not in this game.

### Other checks

| Where | What |
|---|---|
| $9D25 (bank 5) | title: Select picks 1 or 2 players, Start begins |
| $C82E | Select or Start ends the demo |
| $DDCA, $DE8C, $DEEA | character, power-up mode and option menus: directions and A |
| $E423 | Start pauses. Nothing else is read while paused |
| $806A (bank 5) | holding B becomes rapid fire after a delay |
| $9C48 (bank 5) | the bell roulette: B stops it |
| $A04E (bank 5) | any button ends the opening |

### Reset

RAM is cleared. No Reset counter.
