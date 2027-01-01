# Star Wars (J)

Star Wars (Japan) (Namco).nes

- MD5: 6f71e1f0bbbca2163006f3ea4da77d31
- SHA1: d0f38e67fa7b8e0493b2a629d7240adeb48cdf21
- SHA256: 2a41e73c8e0bbffa6703e0f6dc8f9ffc39b8a3da44ebdb4b77c336a955081a68

Star Wars (Japan) (Victor).nes

- MD5: 35993f7a3ba036ef02d66ee7affa1e5b
- SHA1: aa4b3d1985ce79fc8527be3261a33b1806c722f0
- SHA256: 2ec8df2f55553a7ec78d1e07d7c46fb16a8a35393c3f00839a4406342f8056a2

## Secrets

### Continue

1. You need at least 30 crystals.
2. Wait until GAME OVER is on the screen. Then hold **Up** and press **A** 8 times. Presses before that do not count. Do not press Start before, and be quick: the screen goes away after a few seconds.
3. CONTINUE appears and 30 crystals are gone. Press **Start**: 3 lives, same stage.

Confirmed: tried in the emulator. With 29 crystals, or without Up, nothing happens.

### Stage select

You need a controller on which **Up** and **Down** can be pressed together. A normal D-pad cannot do that.

1. Go to the screen with NOVICE MISSION and PRO MISSION.
2. Hold **Up + Down** and press **Start**. A number appears.
3. **Down** and **Up** change it (0 to 13). **Start** begins there.

Confirmed: tried in the emulator.

The other game called Star Wars, by Victor, has none of this.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $F0B7, RESET $F04C, IRQ $FD05.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$08`/`$09` held, `$0A`/`$0B` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Continue: $F903, Up in `$08`, A in `$0A`, counter `$01A7`; needs `$0145` of 30 or more.
- Stage select: bank 5 $9C95 `lda $08; and #$0C; cmp #$0C`; stage `$0144`, and the things found in earlier stages are marked in `$0179`-`$017E`.

Leftover: a frame by frame mode (controller 2: Up and B, $F094) that needs `$0111`, and a debug flag `$DE`; nothing sets them.

Seen in MesenCE: the number screen, and the start at stage 2.

The Victor game uses `$0316` held and `$030F` new, controller 1 only; all uses are ordinary.

Seen in MesenCE (31 December 2026): the continue. `$0145` was set to 40 by hand and all lives were lost in stage 1. Up + A 8 times: CONTINUE, `$0145` = 10, `$01A6` = 1, and Start began stage 1. With 40 and no Up, and with 29 and Up, GAME OVER stayed and Start led to the opening.
