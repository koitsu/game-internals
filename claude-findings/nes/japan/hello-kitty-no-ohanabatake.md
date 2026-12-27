# Hello Kitty no Ohanabatake (J)

Hello Kitty no Ohanabatake (Japan).nes

- MD5: ecad791e35a0166752839786926319c4
- SHA1: 6c9b6821b0217eb5a6b5dd3961918336d82d3c19
- SHA256: e8940655233f626411abb5a951f31999f815ad0aeb9da15025f12369c153ac44

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C070, RESET $FFD0, IRQ $C133.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $C5AA. Buttons in `$22`, `$00`, `$0734`, `$23`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $D63B: `lda 0734; and #0F; cmp #05; bne D68E; lda 0776; eor 0776,x; and #40; beq D659` (A + Select)
- bank 1 $D6C1: `lda 0734; and #0F; cmp #06; bne D68E; lda 0776; and #40; bne D6E5; lda 0642` (B + Select)
