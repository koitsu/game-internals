# Nazo no Kabe - Block Kuzushi (J) (disk)

Nazo no Kabe - Block Kuzushi (Japan).fds

- MD5: 604356017ab4f240ba28b84029723a46
- SHA1: 2e22b4fb1663960dcb3003147d21f31d8a7f8ef6
- SHA256: c62d5bcea8d7cbc85df302d2db05a60d800d5a0509dd75a1a31c4820c41c85f6

## Secrets

### The last word

Late in the game a screen asks for a word with 14 letters. It is:

**MERRYCHRISTMAS**

With a wrong word the game says TRY AGAIN. and sends you back.

Not tried yet: this comes from reading the game's code. An attempt to open this screen by hand in the emulator did not work. It belongs to the last part of the game (the program file with the texts BREAK UP SYSTEM and KANGEKI), but where exactly it comes was not seen.

## Technical details

Status: **read in the code.** MesenCE was run, but it did not reach the place.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 7 (BLOCK_50) has the screen at $6000. $6168 writes a letter to `$05C0`, up to 14; 26 deletes, 27 ends.
- $61C2 compares them with the word at $63DB (A = 0B). Right: `$20` = 0A, the next part of the game ($6425). Wrong: `$20` = 04.
