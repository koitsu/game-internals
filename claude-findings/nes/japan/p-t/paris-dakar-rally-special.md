# Paris-Dakar Rally Special (J)

Paris-Dakar Rally Special (Japan).nes

- MD5: 82dc7e936d8c508a45273fb73a6afc17
- SHA1: 32f73f4190029684b966f97a24f79a11f98adb0f
- SHA256: 7c379b8074325e0395bf37839af044e31b016282432fea8545d7e3cd060206be

## Secrets

### 99 instead of 3

1. On the title screen press **Up, Up, Down, B, Right, Left, Left**. (A starts the code again.)
2. Start the game. You have 99 cars or lives instead of 3.

Confirmed: tried in the emulator.

### Skip a stage

1. Enter the code above.
2. In a driving stage hold **Select + Start** together.

You go on to the next part.

Confirmed: tried in the emulator.

## Technical details

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $86BC, RESET $8100, IRQ $8100.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 0 $8900, bank 2 $8900. `$F5` = new buttons of controller 1, `$F7` = held; `$F6` and `$F8` (controller 2) are never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code: stage skip and 99

Press **Up, Up, Down, B, Right, Left, Left** (bank 0 $9E5C, table $9E8C `08 08 04 40 01 02 02`). Pressing A starts the code again. It sets `$AA` = 1:

- `$C5` starts at **99** instead of 3 (bank 0 $82AE): your cars or lives,
- **Select + Start** together during play ends the stage and goes to the next one ($8C2C).

Seen in MesenCE (26 December 2026): entered on the title screen, `$AA` becomes 1 and `$C5` is 99 at the start instead of 3. The stage skip was not tried: it needs a driving stage, and the game starts in the town.

### Other places with more than one button

- bank 0 $9E75: `lda 9E8C,x; cmp F5; bne 9E87; lda 84; cmp #07; bne 9E86; lda #01; sta AA`

### Read again: the stage skip

With `$AA` = 1 and Select + Start ($30) held in `$F5`:

- in the driving stages (banks 1 to 5) $8C48 is called in every round: `$3F` = 6 and on to $817B, the next part,
- in the scene of bank 0 that calls $8C2C at $989D: `$3C` (the stage) + 1, `$3E` = `$40` = 0, `$3F` = 2.

To test: code on the title (`$AA` = 1), drive, hold Select + Start: `$3F` = 6, or `$3C` one higher.

Seen in MesenCE (26 December 2026): code on the title, a name of one letter, then the first drive through the streets seen from above. Select + Start: `$3C` from 0 to 1 and the next stage, a street at an airport, came.

Read again on 31 December 2026: the other places are the title, the menus and driving. Select + Start is asked for only at $8C2C and $8C48, in the same way in all banks. Reset ($8100) looks at no buttons.
