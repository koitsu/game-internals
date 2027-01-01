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

### TEST MODE

1. On the title screen (EASY / NORMAL) hold **A + B on controller 2** and **Select** on controller 1.
2. Press **Start** on controller 1. The makers' menu TEST MODE opens.
3. **Select** moves the arrow, **Start** opens the line and also closes it again.

| Line | What it is |
|---|---|
| BANK | all pictures of the cartridge |
| OBJ | the figures, one by one |
| SOUND | sound test: BGM (music) and SE (sounds) |
| MAP | fly over the stages with the D-pad, without enemies |
| EFFECT | picture effects |
| EXIT | back to the title |

Confirmed: tried in the emulator. With Select and Start alone the game began.

### Leftover: a second code

There is a second code (controller 2 **A + B** held, controller 1 **A** eight times), probably an older way to the test screens. Nothing in the game reads it, so it cannot be used.

Tried, but it did not work: this part of the program is never started.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F109, RESET $F8D0, IRQ $F4D1.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $D94B. `$30` / `$31` = new buttons of controller 1 / 2, `$32` / `$33` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden test screens

**Code 1.** Hold **A + B on controller 2** and press on controller 1: **A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B** (bank 1 $81FE, table $8225). `$F1` becomes 4 and the program leaves the screen for another part.

**Code 2.** On the second screen hold **A + B on controller 2** and press **A eight times** on controller 1 (bank 1 $8250, table $8268).

The ROM has the texts TEST MODE (BANK, OBJ), SOUND TEST and STAGE SELECT in bank 2, so the two codes lead to these. Which code opens which was not proved here; see the end of this file.

Seen in MesenCE (26 December 2026): code 1 on the title screen (EASY / NORMAL) opens **STAGE SELECT** with the stages 1 to 6; Start begins the chosen one. Code 2 did nothing on that screen.

### Other places with more than one button

- bank 1 $8207: `lda 8225,x; cmp 30; bne 8220; inc C8; lda C8; cmp #10; bne 8224; lda #04`
- bank 1 $8250: `lda 8268,x; cmp 30; bne 8263; inc C9; lda C9; cmp #08; bne 8267; lda #10`

### Words in the program

These words were found as text: SOUND TEST, STAGE SELECT, TEST MODE. They can be part of an ordinary menu; see above.

### Read again: code 2 is never called

Code 1 is read by $81F9, called at $8163. The routine for code 2 starts at bank 1 $8242; no call, jump or table in the ROM leads to it. An earlier version of this file said that TEST MODE can therefore not be reached. That was wrong, see below.

### TEST MODE

Bank 1 $8174, title: Start new, Select held (`$32` AND $20) and `$33` exactly $C0 (A + B on controller 2) puts 3 into `$03`, the number of the program part: TEST MODE. Its menu is at $8399, the choice in `$CF`.

Another leftover, bank 7 $C25D: Up, Down, Left and Right on controller 2 would change values of the hero during the game. Nothing calls it.

Seen in MesenCE (31 December 2026): A + B held on controller 2, Select held, Start: `$03` = 3 and TEST MODE with BANK, OBJ, SOUND, MAP, EFFECT, EXIT. All but EXIT were opened. Control run without controller 2: `$03` = 4, STAGE 1.
