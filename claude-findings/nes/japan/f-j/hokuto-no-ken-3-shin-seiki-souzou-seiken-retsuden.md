# Hokuto no Ken 3 - Shin Seiki Souzou Seiken Retsuden (J)

Hokuto no Ken 3 - Shin Seiki Souzou Seiken Retsuden (Japan).nes

- MD5: b6114a1e3a64336024caadf097a03ee7
- SHA1: 6b7da5b3a123f1293d20fc42866ad5884cdc2d02
- SHA256: 10e77786243fea6265988930b7ea3f75b8e0640b06ba0c837520555b2ca532a0

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C883, RESET $FFF0, IRQ $C9B2.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $AE8F. Buttons in `$05`, `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

3:$BF9A and 8:$BC3F compare the place of the player and the number of the map with lists of places (hidden things to find with the search command, a normal part of the game). 10:$BE92 is the mark MASAHIRO in the save RAM.
