# Mahjong RPG Dora Dora Dora (J)

Mahjong RPG Dora Dora Dora (Japan).nes

- MD5: f340ef581b149c62d73148147c2dc3e4
- SHA1: cfcaccfd23baaa76a31d0ee07378dba33d864cd6
- SHA256: f970a52d5db335ecc8f4c4f685ef7fd281c64e2684ef7ada2ef7a8d96fb940cd

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C04C, RESET $BFD0, IRQ $C0B4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CA72. Buttons in `$04`, `$0500`, `$50`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $9787: `lda 0500,x; and #3F; cmp 979E,y; beq 979E; dey; bne 978C; inx; dec 86`
