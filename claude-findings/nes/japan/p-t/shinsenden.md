# Shinsenden (J)

Shinsenden (Japan).nes

- MD5: 93586577d4ff5a52f3c5e0ab3d157753
- SHA1: 7bed195dc5dcf9cb0d9faa04be8bfd875f7f62c2
- SHA256: ce36ddc8eaf4661814a0b1cf7947b122666c54140e6e2581f10e8a93d13074dd

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C2D0, RESET $C000, IRQ $C000.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 13 $BD30, bank 15 $FBD9. Buttons in `$16`, `$0301`, `$0405`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

7:$8A62 sorts items with two lists. 12:$8A08 and 12:$8A3C compare the places of four or eight objects with a list, a puzzle of the game.

Controller 2 (`$17`) is read, but nothing uses it. All tests of `$16` want one button, one of A and B, or a direction; 12:$8135 only repeats A while it is held.
