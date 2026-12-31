# Kyuukyoku Harikiri Koushien (J)

Kyuukyoku Harikiri Koushien (Japan).nes

- MD5: 6bb95d0f9713eff62aecb06509eb42fd
- SHA1: 67b735dd222da2286671d4d418dee2c6e0933ab7
- SHA256: 4b044adb00d0a0635d1fd26ff9d0374d9e323b1eee417734ef21e8a20242b9f3

## Secrets

### Second settings page

The settings screen has a second page with SOUND SELECT, STADIUM WATCH, CURSOR SELECT and DIRECTOR.

1. On the MODE SELECT screen choose the last line, ほうかごMODE (after school mode). This is the settings screen, where four things can be changed.
2. Move the cursor to the fourth line with **Down**.
3. Press **Select**. The second page opens.

On the second page choose a line with **Up** and **Down**. On SOUND SELECT, **Left** and **Right** change the number, **A** plays it and **B** stops it. **Start** leaves the page.

Whether the game itself tells you about this page is not known, so it may not be a real secret.

Confirmed: tried in the emulator.

## Technical details

Mapper 82, 8x16K PRG, 32x8K CHR. NMI $E08B, RESET $E000, IRQ $E0EF.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E185. Buttons in `$F7`, `$04A4`, `$25`, `$F9`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: second settings page

Settings screen: bank 2 $814D, cursor line `$04A0` (0 to 3), page `$24`. Bank 2 $82B9: with new presses in `$F7`, Select (20) on line 3 raises `$24` and sets the line to 0. On the other lines Select only moves the cursor ($82D2). On the first page A, Left and Right switch the option of the line in `$0576` (masks at $841F: `20 10 08 04`), B or Start leaves.

The second page is handled at $824C: line 0 = $81CE (sound number `$04A1`, 1 to $39), line 1 = $83BB (stadium), line 2 = $8261 (cursor, `$04FE`). Start leaves ($822B to $8249). Its texts are at bank 6 $BA6A.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $8721: `lda 25; cmp #E2; beq 8744; cmp #E8; bne 872F; lda #F2; bne 8744; adc #0C` (A + B + Select + Left)
- bank 5 $86FC: `lda 25; and #44; cmp #44; beq 873A; lda 25; and #82; cmp #82; bne 8749` (B + Down)
- bank 5 $8704: `lda 25; and #82; cmp #82; bne 8749; beq 8730; lda 25; and #42; cmp #42` (A + Left)
- bank 5 $870E: `lda 25; and #42; cmp #42; beq 873A; lda 25; and #88; cmp #88; bne 8749` (B + Left)
- bank 5 $8716: `lda 25; and #88; cmp #88; bne 8749; beq 8730; lda 25; and #48; cmp #48` (A + Up)
- bank 5 $8720: `lda 25; and #48; cmp #48; beq 873A; lda 25; and #81; cmp #81; bne 8749` (B + Up)
- bank 5 $8728: `lda 25; and #81; cmp #81; bne 8749; lda 59,x; and #07; beq 8754; lda #01` (A + Right)
- bank 2 $8514: `lda F9; cmp #A2; bne 8521; inc 63F3,x; lda #2D; sta 44; jsr E83F; lda #4B` (A + Select + Left)
- bank 4 $9227: `lda F9; and #22; cmp #22; bne 9237; lda #05; sta 45; lda #2D; sta 44` (Select + Left)
- bank 4 $8AAF: `lda 04A1,x; cmp 25; bne 8ABB; lda #05; sta 0380; lda 05B2,x; jsr AB07; bmi 8AED`
- bank 4 $8AE1: `lda 04A1,x; cmp 25; bne 8AED; lda #0F; sta 0380; ldy #08; lda 47,x; cmp #02`
- bank 4 $8B4C: `lda 05B2,x; cmp 25; beq 8B65; txa; pha; lda AB83,x; tax; lda #23`
- and 2 more

### Words in the program

These words were found as text: SOUND SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): the settings screen is ほうかごMODE, the sixth line of MODE SELECT. Select on its fourth line opened the second page (`$24` = 1) with SOUND SELECT 01, a line that looks like STADIUM MATCH or WATCH, CURSOR SELECT and DIRECTOR. The effect of the lines was not tried.
