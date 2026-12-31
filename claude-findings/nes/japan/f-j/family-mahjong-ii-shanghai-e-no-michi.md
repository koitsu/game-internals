# Family Mahjong II - Shanghai e no Michi (J)

Family Mahjong II - Shanghai e no Michi (Japan).nes

- MD5: 815532513ebcd02ceb6aa9b22d10e4ac
- SHA1: 1771d2e1c1d59482ff7d506276b1d6bb6917010a
- SHA256: 8a071c1c0acf3d3893033ef5cc22cd98a56dedfe48bd50810c14a3ca9a7f10f1

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F300, RESET $F48A, IRQ $F48A.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F514. Buttons in `$08`, `$09`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The lists at bank 5 $AE05 are special mahjong hands. The word that the script found is the mark of the save RAM or of the RAM after Reset.
