# Flying Dragon - The Secret Scroll (U)

Flying Dragon - The Secret Scroll (USA).nes

- MD5: 750b82efb845f1486e25a87312063a3f
- SHA1: 0e053316e1d0d26cadbd0bbae69ab419536abdc6
- SHA256: 1ee8b34c26bf0036e139b1c9dac87a35e2754a8ead8ad283a85816330dcc1084

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C171, RESET $C118, IRQ $C118.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C2EE. Buttons in `$00`, `$0318`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $87B8: `lda 00; ldy #00; cmp (04),y; beq 87D7; pha; clc; lda 04; adc #02`

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
