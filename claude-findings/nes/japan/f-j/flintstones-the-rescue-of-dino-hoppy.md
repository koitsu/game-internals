# The Flintstones - The Rescue of Dino & Hoppy (J)

Flintstones, The - The Rescue of Dino & Hoppy (Japan).nes

- MD5: a97c5c4d6cb42dbb1562cb2e8e2017d9
- SHA1: 5557c682846c90a6dea327d347c6112be250615e
- SHA256: d247db8fab4dc4841e62e3f6c716fba49434e6be1750e5e46536850e9757992d

## Secrets

### Debug mode (no damage, choose the stage)

1. On the title screen press **Select** once. This clears what you pressed before.
2. Press **A, A, B, B, Right**, then **Down** 7 times, then **Left**, then **Start**. DEBUG MODE opens.
3. Choose NORMAL or NOHIT (nothing can hurt you) and press **A** or **Start**.
4. A screen with a number opens. Change the number with the **d-pad**. **Start** begins the game at that stage. **A** plays the sound with that number, **B** stops it.

Confirmed: tried in the emulator.

### Test mode (choose the stage)

1. On the title screen press **Select** once.
2. Press **A, B, A, B, Up, Right, Right, Right, Down, Down, Down, Down, Left, Left**, then **Start**. The screen with the number opens, as above.

Confirmed: tried in the emulator.

## Technical details

Mapper 48, 8x16K PRG, 32x8K CHR. NMI $FA52, RESET $F867, IRQ $01FD.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $D502. Buttons in `$E0`, `$03AF`, `$041B`, `$10`, `$03F7`, `$E1`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 5 $A8A0: `lda 03AF,x; cmp #05; bne A8AA; jmp A954; lda 03AF,y; cmp #05; bne A8B8; lda 0553,y` (Down + Right)
- bank 5 $A8AA: `lda 03AF,y; cmp #05; bne A8B8; lda 0553,y; cmp #08; bne A8CF; lda #01; sta 10` (Down + Right)
- bank 5 $A8D7: `lda 03AF,y; cmp #05; bne A954; lda 03E5,x; bpl A93A; lda #00; sta 041B,x; sta 042D,x` (Down + Right)
- bank 5 $B6B6: `lda 03AF,y; cmp #06; beq B6BE; rts; lda 04C3,y; clc; adc #20; sta 04C3,y` (Down + Left)
- bank 5 $B73A: `lda 03AF,y; cmp #06; bne B7B6; lda 04C3,y; clc; adc #18; sta 04C3,y; lda #01` (Down + Left)
- bank 5 $9463: `ldy 041B; cpy #12; bne 9470; ldy #00; tya; sta 041B; lda 951B,y; sta 0553` (Start + Left)
- bank 6 $8B66: `lda 041B,x; cmp #19; bne 8BC1; lda #48; sta 05B3,x; lda #00; sta 041B,x; ldy #F8` (Start + Up + Right)
- bank 6 $9DA5: `lda 041B,x; cmp #06; beq 9DAF; jmp 9E2F; lda #00; sta 041B,x; lda #0A; sta 04DB,x` (Down + Left)
- bank 6 $9DE1: `lda 041B,x; cmp #06; bne 9E2F; lda #0A; sta 04DB,x; lda #00; sta 041B,x; lda 039D,x` (Down + Left)
- bank 7 $EA77: `lda 10; cmp EB16,y; bcs EA9F; lda #C0; sta 0463,x; inc 0355,x; lda 0355,x; cmp #10`
- bank 5 $9A0C: `ldy 03F7; cpy #05; bne 9A21; lda #00; sta 03C1; sta 039D; lda #01; sta 0312` (Down + Right)
- bank 5 $9D0C: `ldy 03F7; cpy #05; bne 9D2D; lda #00; sta 039D; sta 03F7; sta 0367; sta 0313` (Down + Right)
- and 6 more

### Words in the program

These words were found as text: DEBUG, TEST MODE. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: two title codes

The title writes presses of A, B and the d-pad to `$06AB` (bank 4 $8916); Select clears the list. Start compares it ($88D2, pointers $88F5):

- $88F9 `80 80 40 40 01 04 04 04 04 04 04 04 02`: DEBUG MODE, `$043E` = 0. `$0306` = 1 is NOHIT.
- $8907 `80 40 80 40 08 01 01 01 04 04 04 04 02 02`: TEST MODE, `$043E` = 1.

Number screen: bank 4 $8866, `$03C0` = 0 to 99. Start puts the stage into `$05E5` (bank 7 $F589; limits $26 and $21).

To test: watch `$06AB`, `$0306` and `$05E5`.

Seen in MesenCE (26 December 2026): DEBUG MODE opened with the choices NORMAL and NOHIT, TEST MODE with the number 00. A game was not started from there.
