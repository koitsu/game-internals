# Family Mahjong II - Shanghai e no Michi (J)

Family Mahjong II - Shanghai e no Michi (Japan).nes

- MD5: 815532513ebcd02ceb6aa9b22d10e4ac
- SHA1: 1771d2e1c1d59482ff7d506276b1d6bb6917010a
- SHA256: 8a071c1c0acf3d3893033ef5cc22cd98a56dedfe48bd50810c14a3ca9a7f10f1

## Secrets

### Move the table in the pause

1. During a hand in the normal game (the first line of the title screen) press **Start**. The game stops, but nothing on the screen says so.
2. Hold **Up** or **Down**. The whole table moves, until the tiles at one edge are out of the picture.
3. Press **Start** again to go on.

It is no advantage: the tiles of the other player stay face down.

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F300, RESET $F48A, IRQ $F48A.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words.

Pad routine: the controllers are read at bank 7 $F514. Buttons in `$08`, `$09`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The lists at bank 5 $AE05 are special mahjong hands. The word that the script found is the mark of the save RAM or of the RAM after Reset.

### The pause

The NMI (bank 7 $F3DA) chooses by `$4E`: 0 nothing, 1 the demo (Select or Start leads to the title), 2 the game (a new Start makes it 3), 3 the pause (a new Start makes it 2 again), 4 a page that A ends. In the pause, bank 7 $F402 changes the scroll `$06`/`$07` by 1 per frame while Up ($10) or Down ($20) of `$09` is held, up to $28 and down to $D8.

Seen in MesenCE (31 December 2026): `$4E` = 2; Start: 3; Up for 60 frames: `$06` = $28; Down for 120 frames: $D7; Start: `$4E` = 2.
