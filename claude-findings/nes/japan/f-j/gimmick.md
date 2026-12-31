# Gimmick! (J)

Gimmick! (Japan).nes

- MD5: 5ff815533e1044d2c1035a65be37f8f1
- SHA1: bb19be49dad26236b03c91d086e90abdbc94da1d
- SHA256: ce2f84618dfe3d5581fcdf11a10190b717853af3be0bea7988cd27cd1498c092

## Secrets

### Sound test

1. On the title screen hold **Select** and press **Start**.
2. The list MUSIC SAMPLER opens:
   - **Up** and **Down**: choose one of 18 pieces
   - **A**: play
   - **B**: stop
   - **Select**: back to the title

Confirmed: tried in the emulator.

### Leftover

Test functions of the developers (full energy, one more life, jumping to another part of the stage) are still in the game, but they are switched off.

## Technical details

Mapper 69, 16x16K PRG, 16x8K CHR. NMI $E9C6, RESET $E000, IRQ $EAE9.

Status: **from code; the title screen code was run in MesenCE.**

Read again for this ROM: 48 bytes of the program part differ from the dump used before. All of them are in the unused
filler ($00 and $FF) at the ends of banks, none in code, so everything here applies.

Pad routines: $F2B4 and $F2FA. `$F5` / `$F6` controllers 1 and 2 new, `$F7` / `$F8` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

On the title screen hold **Select** and press **Start** (bank 13 $A185).

| Button | Effect |
|---|---|
| Up, Down | choose one of 18 pieces |
| A | play |
| B | stop |
| Select | back to the title |

Seen in MesenCE: the list is headed MUSIC SAMPLER and names the pieces, such as GOOD MORNING and HAPPY BIRTHDAY. Select goes back to the title.

### Leftover: test functions on controller 2

$E271 to $E2D2 would do this during play:

| Buttons | Effect |
|---|---|
| Select on controller 1 | full energy |
| A + B on controller 2 | one more life |
| Up, Left, Down or Right on controller 2 | go to part 1, 2, 3 or 4 of the stage |

The code just before, $E26D, always jumps past it (`lda #$00`, `beq $E2D5`), and nothing else was found that enters it. So it is switched off. A further part, for going to the next stage, is cut off even inside this code.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 13 $A13C to $A17C | Up, Down, Select, Start | title menu |
| $E2DB | Start | pause |
| $C026 to $C2CB | D-pad, A, B | play |
| bank 13 $A85B, $A991; bank 14 $93CB | Start | go on in scenes |

### Reset

No button is read there.
