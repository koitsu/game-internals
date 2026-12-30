# Image Fight (J)

Image Fight (Japan).nes

- MD5: 36409afe0f57ad080e43d780f9582cce
- SHA1: cdfda8e5f8aa6fd147b239fbf805043b56ccd482
- SHA256: 9a3c53907bc6939c347d8efeffd5f7833356c49440f88dbcc04d6d256ccf9aed

## Secrets

### Stage select

You need two controllers.

1. On the title screen hold **A + B** on **both controllers**.
2. Press **Start** on controller 1. A screen with a stage number appears.
3. Press **Select** on controller 1 to raise the number (1 to 9, then 1 again).
4. Press **Start** to begin there. Only player 1 starts at that stage.

Confirmed: tried in the emulator.

## Technical details

Mapper 32, 8x16K PRG, 16x8K CHR. NMI $FE00, RESET $FFA0, IRQ $FF79.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$19`/`$1B` held, `$1A`/`$1C` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 6 $A052: both held variables together `and #$C0; cmp #$C0`. The stage is `$0331` (0 to 8).

Leftover: Start + Up on both controllers when leaving this screen (the same place) would change one more setting, but only if the byte at $FFF8 is not 0. It is 0.

Seen in MesenCE: the hidden screen opened and the chosen stage began.
