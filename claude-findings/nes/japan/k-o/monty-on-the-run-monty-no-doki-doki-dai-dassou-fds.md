# Monty on the Run - Monty no Doki Doki Dai Dassou (J) (disk)

Monty on the Run - Monty no Doki Doki Dai Dassou (Japan).fds

- MD5: 537f5a3def981c7e8b4a9a24acfc4a84
- SHA1: 2b07d11963da2487f533fa662fca795e9beeb691
- SHA256: a6514911ba57fb956e8a002ae996db176c40096450e38899f171324792b738d4

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words. Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 10 $C414 checks 12 things that must be in the right order; what follows is one of two sets of objects. It looks like a puzzle of the game, not like a code.

The other button tests are the menu (Select, Start), the choice of objects, the entry pages, the pause and the walking.
