# Mahjong RPG Dora Dora Dora (J)

Mahjong RPG Dora Dora Dora (Japan).nes

- MD5: f340ef581b149c62d73148147c2dc3e4
- SHA1: cfcaccfd23baaa76a31d0ee07378dba33d864cd6
- SHA256: f970a52d5db335ecc8f4c4f685ef7fd281c64e2684ef7ada2ef7a8d96fb940cd

## Secrets

### Choose the tile that you draw

You need both controllers.

1. Play mahjong until it is your turn. The tile that you have just drawn stands apart at the right.
2. Hold **A** on controller 2 and press **Select** on controller 1. The tile turns into the next one. Press Select again for the one after it.
3. With **B** held on controller 2 it goes the other way.
4. Stop at the tile you need and go on as usual.

After the last tile the first one comes again. Nothing else may be pressed on controller 2.

Confirmed: tried in the emulator, in the normal mode. In the RPG mode it was not tried.

### Move the picture in the pause

Press **Start** in a round to pause. Now **Up** and **Down** move the whole picture a little. It has no use.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C04C, RESET $BFD0, IRQ $C0B4.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $CA61, which reads twice and keeps only the buttons that are in both results. New buttons in `$04` (controller 1) and `$05` (controller 2), held ones in `$06` and `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Changing the drawn tile

Bank 0 $8358 is the step in which you have drawn a tile and may discard one. It first calls $8955:

- `$04` must be exactly $20 (Select, new).
- `$07`, the held buttons of controller 2, must be exactly $80 (A: `$069A` goes up by one, after $22 comes 1) or $40 (B: down by one, before 1 comes $22).
- $8984 writes `$069A` into `$050D`, the drawn tile, and shows it.

`$069A` gets the value of the real tile before ($894E). This is the only use of controller 2 in the game.

Seen in MesenCE (1 January 2027): the drawn tile `$050D` was $1B; Select twice with A held made it $1D, Select with B held $1C. Select without controller 2 changed nothing. The new tile could be discarded, or kept.

### The picture in the pause

Bank 7 $C8A9: Start turns `$0E` on and off, in the steps $33 to $73 of `$68`. While it is on, held Up and Down ($C8CF) change the scroll values `$47` and `$48`.

The other uses are ordinary: A or a short wait to go on, the choice of a tile (bank 0 $9107 and $91A0), A and B in the menus of the RPG (bank 1), and two doors that compare the exact place of the player together with Right or Up (bank 1 $8982). Reset looks at no buttons. 1:$8982 compares the exact place of the player together with Right or Up: these are doors.
