# Ganbare Goemon Gaiden 2 - Tenka no Zaihou (J)

Ganbare Goemon Gaiden 2 - Tenka no Zaihou (Japan).nes

- MD5: 51bc5596411767c814d8beed9df5cb07
- SHA1: 2c384b4c2ce4e90425238be3f8477dbcbd2ea4b0
- SHA256: 332811fbb9793e1babb289971e5459916410381a6a2c2e1e6598cc7dadcde1a5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 21, 16x16K PRG, 32x8K CHR. NMI $FBDD, RESET $FB77, IRQ $F8F4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FDF3. Buttons in `$00`, `$0A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $A633: `lda 00; and #C0; cmp A672,y; bne A64E; lda #0B; jsr 88E2; ldy #4D; jsr A87C`
