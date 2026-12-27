# Business Wars (J)

Business Wars (Japan).nes

- MD5: 0cb1e0e51794a91c2f3577a137a1e010
- SHA1: d7810420988ce3f2cd8d0ac4451055eb432a20b3
- SHA256: 107ea738724723569c4a01b27e7b32b248cad0a507acb7fdfd0603c0398462a0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $A100, RESET $E100, IRQ $A181.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 14 $AFDC. Buttons in `$00`, `$18`, `$01`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 8 $A9B1: `ldx 01; cmp (FE),y; txa; sty A8; sta DF`
