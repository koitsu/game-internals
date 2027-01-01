# Wheel of Fortune - Family Edition (U)

Wheel of Fortune - Family Edition (USA).nes

- MD5: 76727b5d02a01c2ebd5185c74c22afba
- SHA1: bf9ba30d9b54701bf744eb3284c0b5937fbd6533
- SHA256: b1932d5cdf35e1ecd4e1cb778c82ac472bb51bc85f15f7b1351b36000c3a754c

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator. The word CHEAT is only part of the puzzles that you must guess.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FC48, RESET $FF90, IRQ $FC5E.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $8781. Buttons in `$21`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word CHEAT

It is in two of the puzzle phrases (bank 4 $AB58 and $B93F).

The three Wheel of Fortune games for the NES use the same program for the buttons: about ten tests of single buttons for the title, the menus and the turns of the players.
