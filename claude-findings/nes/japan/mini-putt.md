# Mini-Putt (J)

Mini-Putt (Japan).nes

- MD5: d4d0dc17a0038af101b36baf9ffcadbf
- SHA1: 75741aa78f9fb877047357d1a7019827cf7415a9
- SHA256: 7eb01afde3d6d1e32e44a89a4af36547d749c839e9b86df2f1df168e2b6596fd

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C05D, RESET $C000, IRQ $C09B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8077, bank 1 $8077. Buttons in `$31`, `$35`, `$36`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $EA11: `bit 31; rti; eor (64),y; adc A990,y; cpy E1`
