# Idol Hakkenden (J)

Idol Hakkenden (Japan).nes

- MD5: 6428e216f1160ee5ba9f52d9b8333abe
- SHA1: dd68e5447f88b932b7a6de5507c2dcca590e8b52
- SHA256: 0acc28166a758589d7301e62581bd4bf1db8c898c3a13a8794c237149719b671

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C049, RESET $BFD0, IRQ $C0DD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C143. Buttons in `$20`, `$04`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $D190: `lda (7E),y; cmp 20; beq D19C; iny; iny; iny; jmp D185; iny`
