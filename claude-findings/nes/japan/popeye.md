# Popeye (J)

Popeye (Japan).nes

- MD5: 9c1c12b79a18e9fdf0323c8d8ea1eaad
- SHA1: 9d68099af5a11577e9584c9467064ae7cfb0b1fd
- SHA256: a7839c11dc043c66cdc0fade769541bb0a215d1a5f4e36c148173d8e80dc1591

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C701, RESET $C649, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $EEA0. Buttons in `$7A`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $D0AE: `lda 00; ldx 64; cmp C3E9,x; bcc D10B; cmp C3EA,x; bcs D10B; lda 6F; and 7C`
