# Dusty Diamond's All-Star Softball (U)

Dusty Diamond's All-Star Softball (USA).nes

- MD5: c0921bc53f9e3f4c6ca2f7dc66c411a2
- SHA1: ad62d7ddb4fffae5f0e6df91b003a29d07b34026
- SHA256: 958b30271b20d3d5b7d98a53a8a1b7dc15317f7f8fe22ddba9b4d15f2d456b94

## Secrets

### Free camera

You need two controllers. Be quick; the title screen does not stay long.

1. On the title screen hold **Up** on **controller 2** and press **A** 6 times. Then hold **Down** and press **B** 4 times.
2. Press **Select** on controller 1.
3. In the game hold **Start** on controller 1. The **D-pad** moves the camera.

Confirmed: tried in the emulator. The camera moves only while the whole field is shown, that is after the ball was hit.

### Hidden picture

You need two controllers.

1. While the home run show runs, hold **Up** on **controller 2** and press **A** 3 times. Then hold **Down** and press **B** 6 times.
2. Press **Select** on controller 1.

A drawing of seven cave people with their Japanese names appears, probably the makers of the game, with the line PRESENTED BY BRODERBUND. Press **Reset** to leave it.

Partly confirmed: the picture was opened in the emulator by hand. The buttons come from reading the code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D4F9, RESET $C001, IRQ $D707.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$2E`/`$30` held, `$2F`/`$31` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Camera: $D7A2, counters `$5E` and `$60`, `$06DE` = 1; used at bank 2 $80CA and $8244.
- Picture: bank 6 $B8B8, `$29` = 0 and `$28` = $0E.

Seen in MesenCE: `$06DE` = 1; the picture with `$28` set by hand.

Seen in MesenCE (30 December 2026): after a hit, Start + Up and Start + Down moved the view (`$3F` $C9, $8D, $CF) and $8244 ran 48 times; without Start it never ran.
