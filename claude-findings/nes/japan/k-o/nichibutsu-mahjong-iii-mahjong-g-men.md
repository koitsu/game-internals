# Nichibutsu Mahjong III - Mahjong G Men (J)

Nichibutsu Mahjong III - Mahjong G Men (Japan).nes

- MD5: 16ea702b4a9c9508d5fe68a15809e5ab
- SHA1: 40823964f0c9e3bbc5c5fa6095f2c31aab0be76f
- SHA256: 3a6d73ab90a9795b401896b831c447d8d93c910df42b438b841b3e6980dc777f

## Secrets

### Falling tiles that do not fall

1. Plug in a second controller and choose the **second game** in the menu, the puzzle with the falling tiles.
2. Choose the rank, the stage, the type and the music as always, but hold **B on controller 2** while you choose the music, and keep it held until the first tile is there.

The tiles now hang in the air and do not fall by themselves. You have all the time that you want: move them, and bring them down with **Down**. New tiles still come into the row at the top as time goes by.

By the code the game looks at this button again at the beginning of each stage, so hold it again for the next one.

Confirmed: tried in the emulator with the first stage, and with a control run without the button, in which the tile fell. The next stages were not tried.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F793, RESET $FFD8, IRQ $E000.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $C041. Buttons in `$F5`, `$07A3`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

"NIHONBUSSAN CO.,LTD." at bank 3 $8C19 is the mark of the save RAM. The list at bank 5 $8E0A is a special mahjong hand.

### The tiles that do not fall

- Bank 5 $8614 runs when a stage begins (called from $800F and $8063). `$62EB` = 1 if `$F2` (held on controller 2) has bit 1 (B), otherwise 0.
- Bank 5 $8A10: with `$62EB` the loop goes back to $8A00 and never raises `$56`, the counter that is compared with `$62F5` (the speed). So $9132, which moves the tile down, is never called from there.
- The counter `$57` for new tiles (`$62F6`) still runs. `$62F1`-`$62F4` are rank, stage, type and music.

Seen in MesenCE (31 December 2026): rank 1, stage 1, type A. With B held `$62EB` = 1, `$56` stays 0 and the tile hangs at the same height; Down brings it to the floor and the next one comes. Without it `$62EB` = 0 and the tile falls.
