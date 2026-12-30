# Mirai Shinwa Jarvas (J)

Mirai Shinwa Jarvas (Japan).nes

- MD5: 4ed04f6e38be9538d90d5f295ef5ce09
- SHA1: 91c6eb7834786b7f0430e575ee4d108dbb719b9c
- SHA256: f43b1fb5efe1940807cb1d4cfa61ba90e4fc8cdc2323a6daf77ef3cc4ec00c32

## Secrets

### Warp back to the start

The hero goes back to the starting place at once, for free.

1. During the game press on **controller 2**: **Up, Up, Down, Down, A, B, A, B**.

After a wrong button start again. Select and Start on controller 2 do not matter.

Confirmed: tried in the emulator.

## Technical details

Mapper 80, 8x16K PRG, 16x8K CHR. NMI $C2BB, RESET $FE50, IRQ $FEFE.

Status: **from code; the warp was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C1EC. `$16` controller 1, `$17` controller 2, both held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: warp back

**During the game press on controller 2: Up, Up, Down, Down, A, B, A, B** ($C39C, list at $C3CF).

**What it does: it takes the hero back to the starting place at once, for free.**

`$0424` becomes 0 and `$6C` becomes $55. This is just what the first choice of one of the game's own lists does ($DC57, when
`$0671` = 3 and `$0672` = 1): it moves you to a fixed place. So the code works like that item or spell, and costs nothing.

- Select and Start on controller 2 are ignored.
- A wrong button starts the list again.

Seen in MesenCE: I walked to the right first. The code put the hero back at the starting place, with `$6C` = $55.
