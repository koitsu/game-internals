# Image Fight (U)

Image Fight (USA).nes

- MD5: c01f0ea3a908531fef1581350483e3a1
- SHA1: e57bd7b6c91f8a80c34b7c3a2ab3a8ded9f4b9c9
- SHA256: ec027effc21d7e2ce8af748db8a2ce5d6f0cc0eb642f46c49ba44c813ec1d223

## Secrets

### Stage select

You need two controllers.

1. On the title screen hold **A + B** on **both controllers**.
2. Press **Start** on controller 1. A screen with a stage number appears.
3. Press **Select** on controller 1 to raise the number (1 to 9, then 1 again).
4. Press **Start** to begin there. Only player 1 starts at that stage.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FDE0, RESET $FF90, IRQ $FF81.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$17`/`$19` held, `$18`/`$1A` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 6 $A04E: both held variables together `and #$C0; cmp #$C0`. The stage is `$0331` (0 to 8).

Leftover: Start + Up on both controllers when leaving this screen ($A0A4) would change one more setting, but only if the byte at $FFF8 is not 0. It is 0.

Seen in MesenCE: the hidden screen opened and the chosen stage began.
