# Star Wars (U)

Star Wars (USA).nes

- MD5: 6be763499918424496274e1daaa0c55a
- SHA1: 40c41eb086defc83cf4c45a1571ed0ff27153948
- SHA256: 1c4c63b64f8fa4b1555f5eb2843849c7af1ff3c8410b0dfcfa1f698c3bd3a0fe

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E003, RESET $E7B0, IRQ $E000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FD19. Buttons in `$0316`, `$030F`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $B716: `lda 7AC8,y; cmp 2F; beq B723; dey; bne B716; jmp D726; jmp D7F1; lda 0309`

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
