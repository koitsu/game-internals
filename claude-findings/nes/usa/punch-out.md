# Punch-Out!! (U)

Punch-Out!! (USA).nes

- MD5: 207d7d37d0af3525f3bb2d90e280b339
- SHA1: 0dbc137e7ba18dea3006d028c09227cd636e349b
- SHA256: 2f06867500d5bc105cfa30f041fcb6bf5934d6b464779fbc4b041203af72b052

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 9, 8x16K PRG, 16x8K CHR. NMI $A008, RESET $A000, IRQ $A000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 6 $AF78. Buttons in `$E0`, `$06A1`, `$06A0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $AFF9: `lda 06A0,y; cmp E0; bne AFF3; sta D0,x; rts; ldy #07; ldx #01; jsr AFF0`

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
