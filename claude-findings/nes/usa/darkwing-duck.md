# Darkwing Duck (U)

Darkwing Duck (USA).nes

- MD5: da86da29043284e236b5ece1c293c5ee
- SHA1: c7b81ee2ff158a58582bc1bf508ffb1213e7a53a
- SHA256: 1271dce8678ffc261e2c05cc785ae53e29ac1f9ecf6265a4265bed825abb0a00

## Secrets

None found. Most of the game was only checked by a script, and nothing was tried in the emulator.

STAGE SELECT is a normal choice on the GAME OVER screen: **A** continues, **B** goes back to the stage selection.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFE0, IRQ $FFE0.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C16D. Buttons in `$0580`, `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### STAGE SELECT: the GAME OVER screen

Bank 2 $8789 holds GAME OVER, CONTINUE - A BUTTON, STAGE SELECT - B BUTTON. The loop at bank 2 $9940 waits on that screen: `lda $14; cmp #$80` (A) or `#$10` (Start) goes to $995E (continue), `cmp #$40` (B) goes to $998C (the other way out). There is no hidden test.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $8D5B: `lda 0580,x; cmp #02; bne 8D6D; inc 04F0; lda 04F0; bne 8D6D; inc 0500; lda #00`
- bank 6 $85FF: `lda 0580,x; cmp #09; beq 8619; cmp #05; beq 8622; cmp #0A; beq 862B; cmp #0A` (Up + Right)
- bank 6 $8812: `lda 0580,x; cmp #09; beq 8820; cmp #0A; beq 8826; jmp 8820; jsr F4FD; jmp 8829` (Up + Right)

### Words in the program

These words were found as text: SECRET, STAGE SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
