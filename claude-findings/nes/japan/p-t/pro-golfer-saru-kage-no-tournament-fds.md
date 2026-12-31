# Pro Golfer Saru - Kage no Tournament (J) (disk)

Pro Golfer Saru - Kage no Tournament (Japan).fds

- MD5: 3e1fa35a8a91571e18f811c71c103341
- SHA1: badade6842bc124208fd971ccfaec86c6f0cfb6a
- SHA256: 817839fef36e89be0441cc093578f1dbf02e2bd088d4296eeb6d8bc7fff7937f

## Secrets

### Skip a hole in the training

1. Start a game and choose **TRAINING**. (To play without a name, press Select on the name screen to go to NONENTRY GAME, then Start.)
2. Press **B** on controller 2 while you stand at the ball.

The training goes on with the next hole at once, without a stroke. It is probably a test button of the makers.

Confirmed: tried in the emulator. By the code it does not work on the COURSE.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

The disk system BIOS reads the controllers: `$F5`, `$F6` new (controllers 1 and 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### B on controller 2

- File 5 `$AB69`, in the interrupt routine of the training (TI.PRG, loaded together with the title): `$F6` (controller 2 new) AND `$40` sets `$13` to 1.
- The loops at file 5 `$A7D1` and `$A852` and file 4 `$91F7` and `$9216` end when `$13` is 1.
- File 16 `$C08F`: A on controller 1 or on controller 2 does the same thing there, so controller 2 is not special.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): on the putting hole of the training, B on controller 2 set `$13` to 1, and the hole with the driver came. A on controller 2 did nothing.
