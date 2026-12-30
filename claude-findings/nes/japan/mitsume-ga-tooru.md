# Mitsume ga Tooru (J)

Mitsume ga Tooru (Japan).nes

- MD5: a985f91a621b65f5e5db0c983c19c795
- SHA1: 935a8f0c6af755f2f06382f94cb2fd02247b2287
- SHA256: c44e133f212da80394be904533cbaa143ba9af5593c832fa7c428efc90bcf744

## Secrets

### Stage select

1. On the title screen (EASY / NORMAL) hold **A + B on controller 2** and keep them held.
2. On controller 1 press **A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B**.
3. STAGE SELECT opens. Choose stage 1 to 6 and press **Start**.

Confirmed: tried in the emulator.

### Leftover: a second code

There is a second code (controller 2 **A + B** held, controller 1 **A** eight times), probably for the test screens. Nothing in the game reads it, so it cannot be used.

Tried, but it did not work: this part of the program is never started.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F109, RESET $F8D0, IRQ $F4D1.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $D94B. Buttons in `$30`, `$32`, `$6E`, `$31`, `$33`, `$D9`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden test screens

**Code 1.** Hold **A + B on controller 2** and press on controller 1: **A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B** (bank 1 $81FE, table $8225). `$F1` becomes 4 and the program leaves the screen for another part.

**Code 2.** On the second screen hold **A + B on controller 2** and press **A eight times** on controller 1 (bank 1 $8250, table $8268).

The ROM has the texts TEST MODE (BANK, OBJ), SOUND TEST and STAGE SELECT in bank 2, so the two codes lead to these. Which code opens which was not proved.

Seen in MesenCE (26 December 2026): code 1 on the title screen (EASY / NORMAL) opens **STAGE SELECT** with the stages 1 to 6; Start begins the chosen one. Code 2 did nothing on that screen.

### Other places with more than one button

- bank 1 $8207: `lda 8225,x; cmp 30; bne 8220; inc C8; lda C8; cmp #10; bne 8224; lda #04`
- bank 1 $8250: `lda 8268,x; cmp 30; bne 8263; inc C9; lda C9; cmp #08; bne 8267; lda #10`

### Words in the program

These words were found as text: SOUND TEST, STAGE SELECT, TEST MODE. They can be part of an ordinary menu; see above.

### Read again: code 2 is never called

Code 1 is read by $81F9, called at $8163. The routine for code 2 starts at bank 1 $8242; no call, jump or table in the ROM leads to it. The texts TEST MODE and SOUND TEST can therefore not be reached with a code.
