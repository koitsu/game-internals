# Cocona World (J) (disk)

Cocona World (Japan).fds

- MD5: 7a85e31a5e99537e9305a9bc4449a85c
- SHA1: 927485cdae98fd20d18d36a28b11de7d951ddbe3
- SHA256: df04ce810e5c15e81007bc3653bd165f4fc4734ecfb17577e547c4a5f77ec3de

## Secrets

### Fast clock

You need two controllers.

1. In the game press **Start** to pause.
2. Press **A** on **controller 2**. Nothing shows that it worked.
3. Press **Start** to go on.

The clock of the game now runs ten times as fast. Do the same again for the normal speed.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$F6` controller 2 new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

File 18 $A8BC (`lda $F6; bmi`), then $A8D2 changes `$CA` between $F0 and $18, the frames for one minute of the game. Time: `$36` minutes, `$37` hours, `$38` days.

Seen in MesenCE: `$CA` = $18; in 5 seconds 12 minutes went by instead of 1.
