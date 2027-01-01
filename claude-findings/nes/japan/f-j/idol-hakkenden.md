# Idol Hakkenden (J)

Idol Hakkenden (Japan).nes

- MD5: 6428e216f1160ee5ba9f52d9b8333abe
- SHA1: dd68e5447f88b932b7a6de5507c2dcca590e8b52
- SHA256: 0acc28166a758589d7301e62581bd4bf1db8c898c3a13a8794c237149719b671

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C049, RESET $BFD0, IRQ $C0DD.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words. Nothing was run.

Pad routine: the controllers are read at bank 7 $C143. Buttons in `$20`, `$04`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The lists are the right orders of puzzles in the story.
