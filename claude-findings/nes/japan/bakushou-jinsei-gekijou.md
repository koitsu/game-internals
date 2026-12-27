# Bakushou!! Jinsei Gekijou (J)

Bakushou!! Jinsei Gekijou (Japan).nes

- MD5: 900d87bf63a3565ec9c17e218983bed3
- SHA1: c58c608bdc0e6a9a1ae17e9a92328e65b6d29896
- SHA256: 014e6e20385eae9479a3d3a5f35c1bc81a85a75b491bd0dc1563112743cd41bc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 33, 16x16K PRG, 16x8K CHR. NMI $C613, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C512. Buttons in `$3C`, `$00`, `$3A`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 4 $BDAB: `ldx 00; ora B6; cmp B2BE,x; jsr BEBB; cmp 2000,y; and (08,x)`
- bank 15 $ECD0: `lda 00; cmp ECEE,x; lda 01; sbc ECEF,x; pla; bcc ECBE; bcs ECE4; iny`
