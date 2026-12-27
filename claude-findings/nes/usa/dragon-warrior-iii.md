# Dragon Warrior III (U)

Dragon Warrior III (USA).nes

- MD5: 5f585a1c9d855a585e7fc92309f844dd
- SHA1: 19ab26df82c3f92af545c93008022cab9c16f542
- SHA256: 8334d342a780d8340848b6ec8ff488d7042a7163363e0f9f6211c45307118c63

## Secrets

No secret button code that works in this game was found. The parts of the game's code that check the buttons were read.

The developers' trick of walking through walls (holding **B**) is still in the game, but it is switched off, and no button can turn it on. It worked in the emulator only after the game itself was changed.

## Technical details

Mapper 1 (MMC1/SUROM), 32x16K PRG, CHR RAM, battery save. NMI $C96C, RESET $FFD8, IRQ $E864.

Status: **from code; the cut-off feature was run in MesenCE.**

### Controller reading

$CB53 reads both pads. New presses: $14 (pad 1), $15 (pad 2). Repeat masks: $16, $17.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.
Pad 2 is read but never used.

### Result: no secret codes that work in this ROM

Every use of $14 is a plain check of one button or a simple group.

### Cut-off feature: walk through anything

$D7D2 and $D877: if ROM byte $FF8D were 0, holding **B** while walking would make every square passable. In
this ROM the byte is $FF, so it is off and no input can turn it on. Dragon Warrior II has the same
switch.

Seen in MesenCE with the byte changed to 0 in the emulator's memory: holding B, the hero walks up through the
wall of the first house and out of it. With the original byte they stop at the wall.

### Other checks

| Where | What |
|---|---|
| $CEDB | Walking: A opens the menu, directions move |
| $CF53 | On one map the directions are turned by two kinds of floor. This is part of the game |
| Bank 14 $9FAE-$A2xx | Menu cursor and name entry |
| Bank 4 $8940 | B stops automatic battle orders |
| Bank 23 $9C79, bank 24 $821B | Start skips scenes |

### Reset

RESET ($E7E8) starts over from the beginning. It counts nothing.
