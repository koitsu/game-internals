# Total Recall (U)

Total Recall (USA).nes

- MD5: f7636e694eaa0b8c5c99b6bce29a76e1
- SHA1: fabbb3de50a9dfe49d657a9d1746fc0f8034925c
- SHA256: 3c264fc64be9b677c6bdf14ad023c1caebf617b91785f3a8c50c51caad5d5ecb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C093, RESET $C196, IRQ $C182.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C087. Buttons in `$33`, `$20`, `$54`, `$35`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 5 $9C9C: `lda 35,x; cmp 9ADD,x; cmp 8504; and B1B4,y; adc (1F),y`
