# Mahjong Kazoku (J) (disk)

Mahjong Kazoku (Japan).fds

- MD5: 768af9c743403a69f8ab10eeb5c587a8
- SHA1: c24d7e2e7ccc900b831e73165989cc37de29ab82
- SHA256: f04dbb48a62889e7e6df0561b0b82cf095e27394d6b7a626091d2cc88ae3c210

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 2 $9A0A, file 3 $86E1. Buttons in `$00`, `$23`, `$15`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- file 3 $6F6D: `lda 00; and #80; beq 6F82; lda 00; and #7F; bne 6F82; ldx 066C; jsr AB67`
