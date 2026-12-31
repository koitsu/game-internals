# Mahjong Taikai (J)

Mahjong Taikai (Japan).nes

- MD5: 6a619ceb31985bddae2f1fe6f018c776
- SHA1: 899e85df933ee2d9764b77aaabc3af0bd4da42d9
- SHA256: 0d095920c47ed3b743ea5354d460e6a83de4aaf1d4ca0b9f0c9c24d14beea80e

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $DA0F, RESET $F621, IRQ $F530.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F551. Buttons in `$F9`, `$FA`, `$FB`, `$FC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Both comparisons belong to the names of the players in the save RAM.
