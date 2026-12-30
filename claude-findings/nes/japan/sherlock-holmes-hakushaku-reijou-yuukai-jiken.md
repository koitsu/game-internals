# Sherlock Holmes - Hakushaku Reijou Yuukai Jiken (J)

Sherlock Holmes - Hakushaku Reijou Yuukai Jiken (Japan).nes

- MD5: bf99110081ac4a7ad014ea8e9154ad49
- SHA1: 7fa394d8e9da41752b1cab4a99c5e43d720e89c5
- SHA256: 8db7339cff896516df08e19f2c0546a4865726f2e0c8d699ae124cce371fa957

## Secrets

### Continue after GAME OVER

The words GAME OVER stay for about 8 seconds, then the title screen comes back. During that time you can go on with the same game. Hold one of these:

- **Select + Start** on controller 1: you go on with almost no energy.
- **A + B + Right** on controller 2: you go on with full energy.

Hold exactly these buttons and no others on that controller. In both cases you lose half of your money.

Confirmed: tried in the emulator.

### Keep all your money

When you continue with controller 2, also hold **A + B + Left** on controller 1. You go on with full energy and lose no money.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C981, RESET $D3C0, IRQ $D3C0.

Status: **read in the code; tried in MesenCE.**

Pad routine: bank 7 $C954. Buttons: `$08` controller 1, `$09` controller 2, `$81` for play. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 4 $80FD, after the words GAME OVER, for about 510 frames:

- $810B: `$09` = $C1 (A + B + Right on controller 2): energy `$0306` = $10.
- $8111: `$08` = $30 (Select + Start on controller 1): energy `$0306` = 1.
- $812E: when continuing, `$08` = $C2 (A + B + Left on controller 1) returns at once. Otherwise the money (`$030B` hundreds, `$030A` the rest) is halved.
- With nothing held, the game jumps through the reset vector.

Seen in MesenCE. The energy was set below zero by hand to get to GAME OVER, and the money was set to `$030B`/`$030A` = 01/80:

| Held | Energy | Money after |
|---|---|---|
| nothing | back to the title screen | |
| Select + Start | 1 | 00/72 |
| A + B + Right on 2 | $10 | 00/72 |
| A + B + Right on 2, A + B + Left on 1 | $10 | 01/80 |

Bank 0 $B73E compares the name that you type with the right one of each town (`$19`). In the last town, another name (bank 0 $B975) is accepted only when all the clue bits in `$034B`-`$034D` are set. This is part of the normal story.
