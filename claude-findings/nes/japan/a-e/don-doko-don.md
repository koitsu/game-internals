# Don Doko Don (J)

Don Doko Don (Japan).nes

- MD5: cd5424a15bed1df6db543549430e8b7b
- SHA1: d182547d7a09e45f1d1a57d5db1f63e5214f1fbb
- SHA256: c3905e70ce37cb49082b83ebeb3fcbda9699cd394ee18b756be486b7e1c5e568

## Secrets

### 12 credits instead of 6

1. On the title press **Start**. The screen with 1 PLAYER, 2 PLAYERS and CREDIT 6 comes.
2. Hold **A** on controller 1 and press **Left, Up, Right, Down, Up, Right, Left, Down**.
3. The number changes to CREDIT 12. Let go of A and press **Start**.

One wrong direction closes the code until you come to this screen again.

Confirmed: tried in the emulator.

### See the scores in the pause

Press **Start** for the pause, then **Select**. The line at the bottom now shows the scores of both players and the high score. Select again brings the old line back.

Confirmed: tried in the emulator.

## Technical details

Mapper 33, 8x16K PRG, 32x8K CHR. NMI $C0CE, RESET $FFC7, IRQ $C238.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $C2D2. `$03E4` / `$03E5` = new buttons of controller 1 / 2.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The code for 12 credits (first reading; the screen is corrected below)

On the Game Over screen press these eight in a row, each time **A together with a direction**: **Left, Up, Right, Down, Up, Right, Left, Down**. Bank 4 $96A0 compares them with the table $96ED (`82 88 81 84 88 81 82 84`). Select and Start are ignored; one wrong press closes the code until the next Game Over (`$78`).

The code sets `$21` to $0C (12) and draws two signs next to the cursor. `$21` is most likely the number of continues, but that was not proved.

### Other places with more than one button

- bank 4 $96A4: `lda 03E4; ldx 79; cmp 96ED,x; beq 96B1; inc 78; rts; inc 79; lda 79`
- bank 4 $AA3E: `lda 0303,x; cmp AB6B,y; bcs AA4C; inc 0303,x; jmp AA6F; dec 0303,x; inc 040A,x; jmp AA6F`
- bank 7 $DDE5: `lda 0303,x; and #E8; cmp #E8; beq DDEF; rts; lda #00; sta 0308,x; sta 0409,x` (A + B + Select + Up)
- bank 7 $FAD3: `lda 0303,x; cmp #D8; bne FAE0; lda #04; sta 0500,x; rts; lda 0309,x; bpl FAEB` (A + B + Start + Up)

### Read again in the code (26 December 2026)

`$03E8` = $7F on this screen lets A count as pressed for as long as it is held, so A can stay down while the directions are new presses. A alone, Select and Start are ignored.

`$21`: Game Over sets it to 6 at bank 4 $95F1, the code to 12. It is read at bank 7 $C7D8, $C959 and $C980 (there it goes down by 1) and at bank 0 $BE31. $C954 lets a player who is out come in again only when `$21` is not 0. That fits a number of continues (credits); not seen yet.

To test: Game Over screen, code: `$79` = 8, `$78` = 1, `$21` = $0C.

Seen in MesenCE (26 December 2026): the code is not on a Game Over screen: $95F1 and $96A0 run on the screen for the number of players, right after Start on the title. After the eight directions `$79` = 8, `$21` = $0C and CREDIT 12; the two "signs" are the digits. With a wrong last direction `$21` stayed 6. In play `$21` was still 12.

Read again on 31 December 2026: the checks at bank 7 $DDE5 and $FAD3 are not buttons. `$0303,x` is the position of an object on the screen. The other places are play, the pause (Start) and Select in the pause, each for one button. Reset ($FFC7) looks at no buttons.

Seen in MesenCE (31 December 2026): pause in the first round (`$2D` = 3): Select at $C3C3 changed `$2E` from 0 to 1 and the bottom line showed the scores; Select again: 0 and the old line. Control run without Select: `$2E` stayed 0.
