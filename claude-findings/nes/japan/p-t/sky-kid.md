# Sky Kid (J)

Sky Kid (Japan) (En).nes

- MD5: 09ecf76f7a12278ed1e8a64ea3aa3052
- SHA1: 5d54cbfc19403bc0c10a74473beca4c4b7a0e9a3
- SHA256: 0441d82fc542424025fa1fec181e5b5a963fca1b25d331091b26f012bad481a7

## Secrets

### Continue at the last mission

You need two controllers.

1. After a game over wait for the title screen. Do not press Reset.
2. Hold **Down + Left** on **controller 2** and press **Start** on controller 1.

You begin at the mission you had reached. Do not try it right after switching on.

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 2x16K PRG, 4x8K CHR. NMI $F429, RESET $F212, IRQ $F212.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$54`/`$55` held, `$56`/`$57` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$FA62 `lda $55; and #$06; cmp #$06` jumps over the place that sets the mission `$22` and its number on the screen `$23` back.

Seen in MesenCE: the mission stayed.
