# Donald Land (J)

Donald Land (Japan).nes

- MD5: 2672e20668625e93043badabc927c5a8
- SHA1: 3de2c5aee8a11dc9ea40605f6dc7a64f82a4788e
- SHA256: 6e86203f84df4fc924d4c3128a96fb095050661368ab51f00c73bf5a7db61278

## Secrets

### Stage select

1. Soon after the title screen has appeared, before Donald starts to walk, press **A, B, Right, Left**.
2. You now have about four seconds. Hold the buttons for the stage:

| Stage | Hold | | Stage | Hold |
|---|---|---|---|---|
| 1 | **A** | | 7 | **A + B + Select** |
| 2 | **B** | | 8 | **Right** |
| 3 | **A + B** | | 9 | **A + Right** |
| 4 | **Select** | | 10 | **B + Right** |
| 5 | **A + Select** | | 11 | **A + B + Right** |
| 6 | **B + Select** | | 12 | **Select + Right** |

3. While you hold them, press **Up**. The game starts at that stage.

Confirmed: stages 2 and 12 were tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFD0, IRQ $C006.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C2DC. `$C7`, `$C9`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: stage select

On the title screen press **A, B, Right, Left** (bank 4 $B57C, table $B5C2). You then have about four seconds to **hold the buttons for a stage and press Up** ($B58F):

A = 1, B = 2, Select = 4, Right = 8; add them up. So A is stage 1, B stage 2, A+B stage 3, Select stage 4, ... up to **Select+Right = stage 12**.
The game starts there (`$51` = stage, `$0627` = 1).

Seen in MesenCE (26 December 2026): A, B, Right, Left on the title, then Select + Right held and Up starts the game at stage 12 (`$51` = $0C, a ruin with 500 on the clock); with B held it is stage 2. Do it soon after the title has appeared, before Donald starts to walk (the code is read for about four seconds).
