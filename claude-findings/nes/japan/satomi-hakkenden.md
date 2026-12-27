# Satomi Hakkenden (J)

Satomi Hakkenden (Japan).nes

- MD5: b0f9cf6aa65ae4f8ea47dfb290fe67cf
- SHA1: a18e6eef47d58fb21392f0da82a0ea71dc7936bf
- SHA256: c423a44f8fe3ff6889af7a4e819069a0e30d6693254d2d0ab8202c9b9fc5f462

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C1DA, RESET $C026, IRQ $FFFF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C2B4. Buttons in `$F2`, `$2F`, `$31`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $C26E: `lda 2F; ldy #00; cmp (32),y; bne C283; iny; lda (32),y; clc; adc #01`
