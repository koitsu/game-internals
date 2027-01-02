# Sunsoft Dev Disk Lot - 'J226I22' no. 3 (J) (disk)

Sunsoft Dev Disk Lot - 'J226I22' no. 3 (Japan).fds

- MD5: 91711f057e3e7ba9e45ed6ec781c6f84
- SHA1: d4af81b804b4b7ecfc05293d414d64686e16c70c
- SHA256: 428e64ed3f7ee99174cb782864d265e1e01fa60e6353602ec69bfa209bcf5cf1

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the disk system BIOS reads the controllers. The program in file 5 makes its own copies, `$21` held and `$3F` new, from one controller or both. The program in file 11 uses `$F5` new and `$F7` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This disk of the makers holds parts of two games. We found out which by comparing the bytes with our other ROMs:

- Files 1 to 6 are probably an early **Shanghai**. Its text has NO MORE TILES, NO MORE MOVES, MUSIC and CONGRATULATIONS, and more than a third of the samples from MAIN.PRG are also in the finished game (`shanghai.md`). The finished game has a hidden button code for the names of the makers; the comparison for it is not in this version.
- Files 7 to 14 are from **Super Boy Allan** (`super-boy-allan-fds.md`). ZONE1 and MAIN1 are nearly the same as on the disk that was sold, MAIN is a different version.

### Places

- File 5 $68FE and $77CA: `$99` holds the kind of game. It decides if controller 1, controller 2 or both move the pointer.
- File 5 $61F8: A takes a tile or a line of the menu, B lets go of a tile.
- File 11 $8882, $921E and $9AD2: title, a page with two lines and a question.
- File 11 $82EA: the directions. $84A9 and $94E2: Select and Start leave a page. $8F24, $95C4, $9688, $9A6A, $9D41 and $9E72: any button goes on.
