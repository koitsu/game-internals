# Super Boy Allan (J) (disk)

Super Boy Allan (Japan).fds

- MD5: bd0abd28941df0b16c10d57383c46e27
- SHA1: ab042c57b308d6f80a7f3e3c3df63a35e30bcd44
- SHA256: 1cbd01bde1cd82af950b5a773dfeca93ebce68c9becd91e7d94830e14e516296

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

The disk system BIOS reads the controllers: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- File 4 $6149: Start for the pause.
- File 4 $7FBF: Select opens the page with your things, $80B8 to $80F3 is that page.
- File 4 $A0D8: A, $A0E6: B (pressed, or held for a longer time), $A0F1 and $A3BB: the directions.
- File 5 $BF84: Start leaves the title.
- File 14 $8842 to $9DD5: Start, or any button, goes on with pages of text and pictures.

Parts of this game are also on a disk of the makers (`sunsoft-dev-disk-lot-j226i22-no-3-fds.md`).
