# Hototogisu (J)

Hototogisu (Japan).nes

- MD5: 84cc0ebd00f3e58cc4c8588bebfb7144
- SHA1: aacdbf31df8c924d3eb975dc9e2e7b70e4718d49
- SHA256: c6d8eafed87bd4815e89665cb797415d4bad64e9d28d7aff02b708bddee938f8

## Secrets

### See the trailer again

The game has a trailer, like a film. The code only makes it play once more. It is not a continue.

1. Switch on and press nothing. After about one minute on the title screen the trailer begins.
2. Wait about a minute and a half, until its last page: four white signs (堂々完成) on black.
3. Within four seconds press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**.
4. The trailer starts again from its beginning. Without the code the title screen comes back.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0E1, RESET $C000, IRQ $C000.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $E9F1. new `$25`, held `$27`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: a code on the last screen

On the screen of bank 2 $BDC9 (the last page of the trailer) press **Up, Up, Down, Down, Left, Right, Left, Right, B, A** within four seconds
($BE23, table $BE3B). With the code the game goes back to screen 0 without a reset ($83C7). Without it, it starts the whole program again ($C000).
So the trailer plays again.

Seen in MesenCE (26 December 2026): bank 2 is the trailer (予告編), a program of its own with 15 pages (`$29`). It is started when nothing is pressed on the title (3436 frames after power-on); Start ends it ($8302). The page at $BDC9 is its last one (堂々完成), reached at frame 8760. With the code `$2E` = $0A and `$29` goes back to 0: the names of the makers, the picture and the title of the trailer came again. Without it the title came. Nothing was set by hand. So the guess "Game Over" and "continue" was wrong.
