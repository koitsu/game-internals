# Suishou no Dragon (J) (disk)

Suishou no Dragon (Japan).fds

- MD5: 552c7310d3e27859667aab109305b75b
- SHA1: cd9f19a0721099601197c99b732cfe052ddf0543
- SHA256: 4c33ec6a2499d6a7a41206ee69cda3da30b587ba515896e8f806f0e33635b4c2

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Controller 1 is read at file 4 `$6372`: `$1A` held, `$1B` held in the last frame. Controller 2 is not read. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- File 4 $6077: Select changes to another way of giving commands (`$9D4E`).
- File 4 $6386 to $63E5: the directions move the pointer. $63E7 to $6429: B with a direction changes the command.
- File 4 $60AE, $64C5, $66E8 and $6A0B: A uses the command or goes on with the text.
- File 4 $64DA and $66F3: Start goes back to the pointer.
- File 4 $79ED: the page for loading and saving, with two lines. $7937 and $7977 look at Start after it: Start leaves the page and does neither.
- File 4 $7E92 to $7FC2 and $8091: Start ends the opening.
