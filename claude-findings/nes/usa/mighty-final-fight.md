# Mighty Final Fight (U)

Mighty Final Fight (USA).nes

- MD5: a8ad5d885a3e4e70ac083f4589374df8
- SHA1: d64f112d29fad63a0f4f5aca4473f60e9d1bd5a3
- SHA256: 5e70be9de1c0d272c456873216a568eb2377f5c211456c8f8330c601f3920b26

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FE00, IRQ $C13B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C284. Buttons in `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 2 $98DD: `lda 14; cmp #10; bne 98E9; jsr 9A9E; inc 66; rts; dec AB; lda AB`

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
