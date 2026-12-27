# Blodia Land - Puzzle Quest (J)

Blodia Land - Puzzle Quest (Japan).nes

- MD5: dba3c63cfdda3f5a4aabf675a513d2ce
- SHA1: 162ae00ea10e05b9e54234ac237137b8cd179a22
- SHA256: e837bee02317af5de2e8aaba25e40653efb76e69f0ef6a0dda4c4edb03fdccbe

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFB0, IRQ $FFB0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $ECEC. Buttons in `$EF`, `$EE`, `$EC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $E4AF: `lda EE; and #40; beq E4D0; lda EF; and #08; bne E508; lda EF; and #04`
