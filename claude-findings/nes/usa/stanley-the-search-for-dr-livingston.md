# Stanley - The Search for Dr. Livingston (U)

Stanley - The Search for Dr. Livingston (USA).nes

- MD5: 7d81f07b657b5c13444bebf8eea24e0b
- SHA1: c3ce8a957185f1add7a38e602aef4e3815ed17e1
- SHA256: 380b3ee203ec43a22c20c74b160de8b7915d7f913404b5209b9fc6e39bf5a544

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C81A, RESET $FFA6, IRQ $C819.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C774. Buttons in `$13`, `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $DA4A: `lda B513,x; cmp 13; bne DA5D; lda #05; jsr C6B4; jsr B004; lda #01; sta D6`

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
