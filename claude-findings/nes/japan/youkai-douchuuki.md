# Youkai Douchuuki (J)

Youkai Douchuuki (Japan).nes

- MD5: fb04ee1c3208e17d7db6378de921c4f6
- SHA1: b694f6039fe31f3096751044e2b7c955e39fc9bf
- SHA256: 23458a9f3389b0b79bc8023103795f126e478302ce445f89b9694e01e8c15951

## Secrets

### Test menu

1. Hold **A, B and Up** together on **controller 2**, and no other button there.
2. Switch the game on or press Reset, and keep holding until TEST MODE appears.
3. **Up** and **Down** choose a line (pictures, music, sound effects), **Left** and **Right** change the number, **A** plays, **B** stops. Press Reset to leave.

Confirmed: tried in the emulator.

SCENE SELECT MODE is the second line of the ordinary continue menu, not a secret.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $E0A5, RESET $E010, IRQ $E170.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $E215. Buttons in `$8D`, `$0620`, `$B6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $8C34: `bit 8D; cmp (07),y; lda #25; sta 07D2; lda D0; clc; adc #2B; sta 07D3`
- bank 7 $E937: `lda B6; cmp #20; bne E946; inc D2; lda #00; sta B6; sta 03E2; lda #00`
- bank 7 $E9DC: `lda B6; cmp #20; bne E9E8; inc D2; lda #00; sta B6; lda 83; clc`

### Words in the program

These words were found as text: SCENE SELECT, TEST MODE. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: test menu

Correction: the real button variables are `$65` (new, controller 1), `$66` (new, controller 2), `$67` (held, controller 1) and `$68` (held, controller 2), written at bank 7 $E236. `$8D`/`$8E` are values of the movement scripts, not buttons.

The first step of the title (bank 0 $8886) looks once at controller 2: `lda 68; cmp #C8` (A+B+Up). Then `$70` = $0C and `$71` = 8: TEST MODE (start bank 0 $9970, controls $9A19; text bank 6 $A4AC: OBJ, BGM, EFFECT and colours).

The same step looks for Select held on controller 1 ($88CD) and then puts $3C into `$07D1` (a graphics bank). What changes on the screen is not known.

SCENE SELECT MODE is a line of the continue menu (bank 0 $9514-$955A, marker `$0622` = $8A or $9A).

To test: watch `$70` = $0C and `$71` = 8.

Seen in MesenCE (26 December 2026): TEST MODE with OBJ, BGM and EFFECT opened; `$70` = $0C.
