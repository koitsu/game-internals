# Mappy Kids (J)

Mappy Kids (Japan).nes

- MD5: 64ebfb449deafae2c4d7b4b32cb22744
- SHA1: 374826565f57593f6f9564df0370699217a85bc5
- SHA256: b8b8a447f88a5b557de3d70e1103c8cfccbca5276365c620ba38f904eb4aeb43

## Secrets

None that a player can reach. The game still contains a sound test, but nothing in the program starts it any more.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $06A0, RESET $FE1D, IRQ $06A3.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F49A. Buttons in `$06`, `$E0`, `$1D`, `$E2`, `$1E`, `$E1`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The leftover sound test

SOUND TEST MODE is the screen at bank 2 $BB33: Up and Down change the number `$DF` (0 to 47), A plays it. Its only entry is the small routine at bank 7 $C096 (`ldy #$34; jsr $F6B2; jmp $BB33`). No call, jump or table leads to $C096.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $CEDC: `lda 1E; and #80; beq CEF9; lda 1D; and #04; bne CEEF; lda 6E,x; bne CEF9`

### Words in the program

These words were found as text: SOUND TEST, TEST MODE. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
