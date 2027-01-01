# Mahjong Kazoku (J) (disk)

Mahjong Kazoku (Japan).fds

- MD5: 768af9c743403a69f8ab10eeb5c587a8
- SHA1: c24d7e2e7ccc900b831e73165989cc37de29ab82
- SHA256: f04dbb48a62889e7e6df0561b0b82cf095e27394d6b7a626091d2cc88ae3c210

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at file 2 $9A0A, file 3 $86E1. Buttons in `$00`, `$23`, `$15`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All comparisons are with lists of tiles (hands of mahjong), not with buttons or names.

`$17` is controller 2; $6D18, $6F65 and $768B look at it when controller 1 is idle, for the same buttons. $8F4B is an ordinary Select and Start.
