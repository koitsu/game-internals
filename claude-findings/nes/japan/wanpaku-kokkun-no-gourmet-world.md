# Wanpaku Kokkun no Gourmet World (J)

Wanpaku Kokkun no Gourmet World (Japan).nes

- MD5: ece980ea03b0c1c2b0e83dd611a832a2
- SHA1: 66f413d2e95c096ab9aa43f9f0559e3be27c58bf
- SHA256: b5979d1142d52758aabf973fcd5f1666179e8be77ed353ef5339e5a5f0fa75a8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FABA, RESET $FF70, IRQ $F26A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F8A8. Buttons in `$00`, `$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $F65F: `lda 0B; and #10; beq F68B; lda 0B; and #0F; bne F67C; inc 94; lda 94`
