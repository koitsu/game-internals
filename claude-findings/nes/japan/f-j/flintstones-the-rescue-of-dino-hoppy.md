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

### Finish a stage or stop the picture (only with NOHIT)

Start the game from DEBUG MODE with **NOHIT**. Now controller 2 works too:

- **Up** ends the stage at once, as if you had finished it.
- **B** stops the game. **A** then goes on by one picture, and faster while you hold it. **B** again lets the game run.

Confirmed: tried in the emulator. With NORMAL the same buttons did nothing. The single pictures with A come from reading the code.

### Test mode (choose the stage)

1. On the title screen press **Select** once.
2. Press **A, B, A, B, Up, Right, Right, Right, Down, Down, Down, Down, Left, Left**, then **Start**. The screen with the number opens, as above.

Confirmed: tried in the emulator.

## Technical details

Mapper 48, 8x16K PRG, 32x8K CHR. NMI $FA52, RESET $F867, IRQ $01FD.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $D502. `$E0` / `$E1` = new buttons of controller 1 / 2, `$E2` / `$E3` = the same with repeat.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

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

### Controller 2 with NOHIT

`$0306` = 1. Bank 5 $83B2: Up new on controller 2 sets `$0300` = $40 (stage finished). Bank 4 $8142: B sets `$0310` = 1 and the game waits; A (`$E3`) lets one picture through, B again puts `$0310` back to 0.

Seen in MesenCE (31 December 2026): DEBUG MODE, NOHIT, stage 0. B on controller 2: `$0310` = 1, again B: 0. Up: `$0300` = $40, then the scene after the stage and the map, `$0304` = 1. Control run with NORMAL: `$0310` and `$0300` stayed 0 and the stage went on.

The [American version](../../usa/f-j/flintstones-the-rescue-of-dino-hoppy.md) has most of these routines, but there the title jumps over the check of the code.
