# Nintendo World Cup (U)

Nintendo World Cup (USA) (Rev 1).nes

- MD5: e8bd33492d07e719c27749df6e88e290
- SHA1: 509d3bf7b88350dc7680c7cd77d02881a1a0ec55
- SHA256: 981674f2a7c4780c52e2c4f6bf5c83a3bcd372ad02e85c55835a654bf885e37e

Nintendo World Cup (USA).nes

- MD5: 44c6fa0f2b5f8435bdbb874a8761f526
- SHA1: 02cfc05afa18ac5c45d974a7610c11247f6001b6
- SHA256: 758e948a969da77ea6cc9fc7b9a696eea07adeba9c6ac33bc01a3db0b9a04699

## Secrets

### Choose the length of a match

1. On the first screen (the title with the modes) hold **Select** on controller 1.
2. Press **A** 1 to 9 times: that is the number of minutes.
3. Let go of Select and press **Start**. Each half of the match is now set to that many minutes; normal is 3:59. In the emulator the clock began at 3:00 after three presses.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF5B, RESET $FF82, IRQ $E38F.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$D6` held, `$DA` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Match length

The first screen counts the presses: $EC0D `lda $D6; and #$20`, `lda $DA; and #$80`, `$0107` bit 0 = 1, `$0108` + 1 (at most 9). $EA1F puts `$0108` into the minutes `$051B`. Nothing was seen that sets `$0108` back, so a second try may add to the first until you press Reset.

### Leftover

Debug keys are switched off by the byte $FFF6 = 0. The second revision has the same code 3 bytes later.

Seen in MesenCE (2026-12-26): `$0108` = 3 and the clock shows 3:00 at kick-off; without the code 3:59.
