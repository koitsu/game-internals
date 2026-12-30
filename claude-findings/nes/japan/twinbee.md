# TwinBee (J)

TwinBee (Japan).nes

- MD5: e1390a0c7dcc9b3e1be4fd8fa2a1df31
- SHA1: 632b2fcc7d4d0d0373c5a15b2cb26c8144945a17
- SHA256: 5d4c77ed8525b4c9005d7dde8ed346c8fa664c42b503da4a06867744237f275e

## Secrets

### Ten lives (one player)

1. On the title choose **1 PLAYER** and press **Start**.
2. At once hold **A + Up + Right** on controller 1 (and nothing on Down or Left) until the game begins.
3. You start with 10 lives.

Confirmed: tried in the emulator.

### Five lives each (two players)

1. On the title choose **2 PLAYERS** and press **Start**.
2. While the screen before the first stage is shown, player 2 holds **B** and presses **Up, Right, Down and Left** one after the other, in any order.
3. Both players start with 5 lives.

Confirmed: tried in the emulator.

## Technical details

Mapper 87, 2x16K PRG, 2x8K CHR. NMI $8097, RESET $8011, IRQ $80EA.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$05`/`$06` new, `$07`/`$08` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Lives codes

The screen before the stage lasts 160 frames (`$60` counts down). In that time bank 0 $825E tests A in `$07` and `and #$0F; cmp #$09` (Up + Right) and stores 10 in `$80`. With two players $8241 tests B in `$08`, collects the new directions in `$07CB` and stores 5 in `$80` and `$A0` when all four are there.

Seen in MesenCE (2026-12-26): `$80` = 10; with two players `$80` = `$A0` = 5. Without the codes they are 3.
