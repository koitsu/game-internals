# Sunsoft Dev Disk Lot - 'E180L05' no. 4 (J) (disk)

Sunsoft Dev Disk Lot - 'E180L05' no. 4 (Japan).fds

- MD5: 1531b63bb22a822f9038f7796174fd88
- SHA1: 24e7d78c1b4396d666994312938288f605104d92
- SHA256: 7f83f9c09a61618282f5c2dc6f8f7818e45fe426ffc454ffba20479028018b1c

## Secrets

None found. This is a working disk of the makers with drawing tools, not a game.

The button tests were read in the code. In the emulator the disk does not start: the disk system shows DISK TROUBLE ERR. 20.

## Technical details

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The disk did not start in MesenCE (ERR. 20).

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F3`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

13:$618F and 13:$6209 look for four equal tiles in a table while a picture is packed into blocks. The disk is a tool of the makers, not a game.

The button tests (new presses in `$F5`, held ones in `$F7`) are the lists, the cursor and the painting of the tools.
