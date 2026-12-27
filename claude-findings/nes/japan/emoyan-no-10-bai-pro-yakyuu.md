# Emoyan no 10 Bai Pro Yakyuu (J)

Emoyan no 10 Bai Pro Yakyuu (Japan).nes

- MD5: 97d5d78847d348b22ce70a6dcef20462
- SHA1: 747cc6842597a1841ecba8703a72468d85abadb4
- SHA256: c8e185d93326c7cedb4f5f47bd5eea15ce32b8d7b5973ed0b1707ccc77b877b5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $DE2B, RESET $C100, IRQ $DE84.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C3CC. Buttons in `$17`, `$19`, `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $9435: `lda 17; and #40; beq 946D; lda 19; and #0F; beq 946D; lda 016C; clc`
