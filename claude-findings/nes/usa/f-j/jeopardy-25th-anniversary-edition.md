# Jeopardy! 25th Anniversary Edition (U)

Jeopardy! 25th Anniversary Edition (USA).nes

- MD5: 67edc5b78300104bbc40a645113617fc
- SHA1: cc83bbf01407cfbc49fa0e04bbc687d6727be3d6
- SHA256: 43a2a02374838e92cf4c28f6f93e1f27c36f418905b1418c43a7b1d2bd24d2ff

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FE85, RESET $FF94, IRQ $FE94.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $9083. Buttons in `$1A`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.

The three Jeopardy! games for the NES use the same program for the buttons. Only ordinary uses were found: the loop of the title, the menus and the automatic repeat of a held button.
