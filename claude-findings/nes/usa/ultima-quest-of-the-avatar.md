# Ultima - Quest of the Avatar (U)

Ultima - Quest of the Avatar (USA).nes

- MD5: ffb77b81aa07543fb9b310c350b6ca5d
- SHA1: f603c7f274cb6db9be0508a9aa150521ff27d14c
- SHA256: 2545ac47aba351fc6a028833e13dec0dd773b0d0d8b5977248d945d463db8f30

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $F1A1, RESET $FFDA, IRQ $FFDA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F46A. Buttons in `$F8`, `$F9`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $BB87: `lda F9; eor (89),y; bvc BB93; ora (95,x)`
