# Hanjuku Hero (J)

Hanjuku Hero (Japan).nes

- MD5: 60e08c13d85400b77b90b9d581f26fce
- SHA1: 6ee60b5177d0ba71cde9d6637bab1114a5586a2d
- SHA256: c2e0caa791f5285490aa81673aeabd4300ad4f7377ccec7238dc801caa63b12b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FE74, RESET $C05D, IRQ $FEFB.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $8104, bank 6 $A991. Buttons in `$42`, `$43`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $989C: `lda 42; cmp #04; bne 98C2; jsr 9964; ldx 0222; inc 0222; lda 0222; cmp 0221`
