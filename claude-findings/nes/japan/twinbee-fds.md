# TwinBee (J) (disk)

TwinBee (Japan) (Disk Writer).fds

- MD5: 76428c939bf8af9845c5e97d87214e2f
- SHA1: ddf7170d3ae63613801ead7c1ce2ed877a55b280
- SHA256: 074438e1809c92ef78181167704ea63defe99128be67857bd261cff5961aaff3

## Secrets

### Ten lives (one player)

1. On the title choose **1 PLAYER** and press **Start**.
2. At once hold **A + Up + Right** on controller 1 (and nothing on Down or Left) until the game begins.
3. You start with 10 lives.

Not tried yet: this comes from reading the game's code. It works in the cartridge version.

### Five lives each (two players)

1. On the title choose **2 PLAYERS** and press **Start**.
2. While the screen before the first stage is shown, player 2 holds **B** and presses **Up, Right, Down and Left** one after the other, in any order.
3. Both players start with 5 lives.

Not tried yet: this comes from reading the game's code. It works in the cartridge version.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code.** Nothing was run.

Buttons: `$05`/`$06` new, `$07`/`$08` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Lives codes

The same code as in the [cartridge](twinbee.md), in file 1: 10 lives at $6E4C, 5 lives each at $6E2F.
