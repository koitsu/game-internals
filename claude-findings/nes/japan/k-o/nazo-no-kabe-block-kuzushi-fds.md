# Nazo no Kabe - Block Kuzushi (J) (disk)

Nazo no Kabe - Block Kuzushi (Japan).fds

- MD5: 604356017ab4f240ba28b84029723a46
- SHA1: 2e22b4fb1663960dcb3003147d21f31d8a7f8ef6
- SHA256: c62d5bcea8d7cbc85df302d2db05a60d800d5a0509dd75a1a31c4820c41c85f6

## Secrets

### The last word

After the fourth part of the game a screen with the title BREAK UP SYSTEM asks for a word with 14 letters. It is:

**MERRYCHRISTMAS**

Then choose O.K. The game says KANGEKI!! ("deeply moved"), and a scene called PRESENT FOR YOU follows, in which the CAST of the game appears. With a wrong word it says TRY AGAIN!! and sends you back to the walls.

Confirmed in the emulator: the right word, and the same word with a wrong last letter. The four parts before it were skipped by hand.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 7 (BLOCK_50) has the screen at $6000. $6168 writes a letter to `$05C0`, up to 14; 26 deletes, 27 ends.
- $61C2 compares them with the word at $63DB (A = 0B). Right: `$20` = 0A, the next part of the game ($6425). Wrong: `$20` = 04.

- `$38` is the part of the game (0-4) and `$37` the area in it. Part 4 loads file 7 (BLOCK_50) from side A instead of one of the BLOCK files of side B.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): a player was registered, and `$06A8` (the part in the record of the player) was set to 4 by hand before START. The word screen came at once.
