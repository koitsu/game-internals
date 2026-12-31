# Sunsoft Dev Disk Lot - 'E180L05' no. 4 (J) (disk)

Sunsoft Dev Disk Lot - 'E180L05' no. 4 (Japan).fds

- MD5: 1531b63bb22a822f9038f7796174fd88
- SHA1: 24e7d78c1b4396d666994312938288f605104d92
- SHA256: 7f83f9c09a61618282f5c2dc6f8f7818e45fe426ffc454ffba20479028018b1c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F3`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

13:$618F and 13:$6209 look for four equal tiles in a table while a picture is packed into blocks. The disk is a tool of the makers, not a game.
