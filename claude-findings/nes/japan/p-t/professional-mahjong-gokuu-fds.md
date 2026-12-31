# Professional Mahjong Gokuu (J) (disk)

Professional Mahjong Gokuu (Japan).fds

- MD5: eaf4ebf9ebe0cab5d5543176601bae01
- SHA1: 7ffc06f7b54c68732298f87c9b22a5154de1e681
- SHA256: 127f892fbec1143e50a1eb1913fd9c519e81384f25915e076ddfbb5d81ae64d4

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 0 $05BF. Buttons in `$33`, `$34`, `$35`, `$36`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

2:$6E99 compares the ten switches of the rules `$07F6` with the saved ones, 2:$8145 and 2:$A355 compare tiles.
