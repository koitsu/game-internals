# Toukon Club (J)

Toukon Club (Japan).nes

- MD5: 4a6a2de319fc6d1401e282d4c89c4903
- SHA1: 837d8ec273805bd1433c28a5fac340178f2697f0
- SHA256: 59f25d0e8d8e7b5e9f83a3c31bf7aab2e8b65b56c325d63782b4c53c944e300f

## Secrets

No secret was found. The word DEBUG is only part of the names of the makers.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 18, 8x16K PRG, 32x8K CHR. NMI $C3D4, RESET $FF90, IRQ $C0EE.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 6 $9E4A. Buttons in `$18`, `$1A`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $D588: `lda 18; cmp #20; bne D595; inc 4F; ldx #2D; stx 06A1; rts; jsr 9D02`
- bank 7 $E586: `lda 1A; cmp #08; bne E597; lda #01; sta 0630; inc 0631; jmp E5B7; cmp #04`

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### The word DEBUG

It is in the staff list at bank 6 $A6F2.
