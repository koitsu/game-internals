# Armadillo (J)

Armadillo (Japan).nes

- MD5: cfe864ccc0d2c75b7f60012528f52727
- SHA1: fbb779519748519cfd981d542e6dfc46572574e7
- SHA256: 80ea0154250f22f1d0d4a1098a737b57679871af956c915628bf391b5b88fb69

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 118, 16x16K PRG, 16x8K CHR. NMI $D2F8, RESET $FF11, IRQ $ECFF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $BF0A, bank 15 $D641. Buttons in `$B8`, `$B9`, `$02`, `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 2 $AF97: `bit 00; tya; cmp C41D,x; cmp BA`
