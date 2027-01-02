# Nankin no Adventure (J) (disk)

Nankin no Adventure (Japan) (Disk Writer).fds

- MD5: dc3f5333f60186bbf37cb6b1c4c6d6ec
- SHA1: cf4f3b1f9f206c6bcba25e6350340e5244b055dd
- SHA256: bfe340bfe0a07ca8ccf9bf7d151f6ba88f6c0d3c9b9d848f6479c92d0bc7082b

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

The disk system BIOS reads the controllers: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- File 8 (MAINA) $BFDC to $C0D9 and $C48F to $C59A: A chooses, B goes back, the D-pad moves the arrow, Start opens a page of its own ($CC04).
- File 8 $D940 and $D97C: A and B on the pages for the disk.
- File 6 (OPENING) $6040 and $6100: Start ends the opening, Up, Down and A choose in the menu.

Controller 2 is not used. No combination of buttons is tested.

Holding A or B makes the text come faster (file 8 $C7E3).
