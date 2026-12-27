# Monopoly (J)

Monopoly (Japan).nes

- MD5: 46f9362babb6819d71e87300d8bd7fde
- SHA1: 8f098e6dbf848da6f13470bf3ccde1c58b803062
- SHA256: 06eb8c4509d28db3fe3d934e05028ee863a2ae980634f50b47e0b18045fc0c08

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C004, RESET $FF56, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C2AC. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 5 $80FF: `lda 00; cmp (7C),y; ldx 00; lda A77C,y`
