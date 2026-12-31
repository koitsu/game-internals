# Final Mission (J)

Final Mission (Japan).nes

- MD5: 5a400298dedbf1c30d7b73216b76f963
- SHA1: 48dbedecd54a57c1b4d067181da972b49b5b799e
- SHA256: 02cc8158e038a8d5740d4e829177f289e64261f7a239f2d51ba24c991f74fb81

## Secrets

### Start at a later level, at the ending, or with more life

1. When a game starts, hold **A + B** on controller 2.
2. At the same time hold exactly one of these on controller 1:

| Controller 1 | What you get |
|---|---|
| **Start + A** | level 2 |
| **Start + B** | level 3 |
| **Start + Right** | level 4 |
| **Start + Left** | level 5 |
| **Start + Up** | the ending |
| **Start + Select** | 10 units of life instead of 3, and rapid fire while you hold B |

You can use only one line at a time.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C040, RESET $BFD0, IRQ $C0C5.

Status: **from code; all six codes were run in MesenCE.**

Pad routine: $C25B. `$04`/`$05` new, `$06`/`$07` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of S.C.A.T.

### Secret: start codes with both controllers

**Hold A+B on controller 2 when a game starts. At the same time hold exactly one of these on controller 1** ($CE88):

| Controller 1 | What it does |
|---|---|
| Start+A | Level 2 |
| Start+B | Level 3 |
| Start+Right | Level 4 |
| Start+Left | Level 5 |
| Start+Up | The ending (`$38` = $0B) |
| Start+Select | `$87` = 1: 10 units of life instead of 3 ($CEEA), and rapid fire while B is held ($E1DD) |

You can use only one line at a time.

Seen in MesenCE: the four level codes start in four different places, Start+Up shows the ending, and Start+Select sets `$87` to 1.
