# JuJu Densetsu (J)

JuJu Densetsu (Japan).nes

- MD5: e561156e9109ee24157e46be25124bf9
- SHA1: 4d1169362af38bdfbe2bb6d0392ee763bc67eb3c
- SHA256: c992a268cea37f126327fa3be4b8fe871bd985545272348f40d6b88192396ae8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FBF5, RESET $F400, IRQ $FFF7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $8E6A, bank 1 $8F2A. Buttons in `$015A`, `$051B`, `$00`, `$0158`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $907A: `lda 051B; and #04; beq 908B; lda 051B; and #03; bne 908F; jmp 90EF; lda #00`
