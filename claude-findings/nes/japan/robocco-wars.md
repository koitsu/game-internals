# Robocco Wars (J)

Robocco Wars (Japan).nes

- MD5: 1067fa4d52e1c47ed639b6d60b679a8b
- SHA1: 14b097e9ce2da7c16c0bee15ae797ef50ab603c8
- SHA256: d526aea978fd37d795c02452849fe6b930186acaefbac9c88f746b5d7e492413

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CD41. Buttons in `$8F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 12 $A64F: `lda 8F; and #20; beq A684; lda 8F; and #80; bne A660; lda #01; sta 077E`
