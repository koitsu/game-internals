# Shanghai II (J)

Shanghai II (Japan).nes

- MD5: ba780dc1fb66f6d61f4fb29c484b76fb
- SHA1: e37a097ab3a70eb2d82028bf462f797ecc0e3f05
- SHA256: d2a3688a6266920fa39c592e526567b57793fccd2f41655790493506f6c1763e

## Secrets

### The game solves the board by itself

1. Plug in a second controller. Start a game in **SOLITAIRE MODE**.
2. Choose **HELP2**, then **RETRY**. A small menu with OK opens.
3. Hold **Up + B on controller 2** and choose **OK** with **A**. Keep the buttons held until the new board is being built.

The arrow now moves by itself. It takes pair after pair, without a mistake, until the board is empty and you see the winning picture. This takes about four minutes. Then the next game begins as always.

Do not change the SETTINGS before: by the code it works only with the arrangement of tiles that is set after switching on.

Confirmed: tried in the emulator. With the buttons held the game cleared all 144 tiles; without them the same RETRY waited for the player. The arrow was put on the menus by hand.

### A much easier board

The board has only four kinds of tile (東, 久, 原 and 杉), so nearly every tile fits another.

1. On the title screen hold **A + Down**.
2. Press **Start**.

Confirmed: tried in the emulator.

### Restart the game

This cannot be used. The game still contains a check for **Select + Right**, which would start the game again, but nothing in the game ever calls it.

Tried, but it did not work: holding the buttons in the emulator did nothing.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C3AC, RESET $C001, IRQ $C3FE.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $C175. Buttons in `$29`, `$28`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Hidden choice on the title, and a reset

- On the title screen hold **A + Down** and press **Start** (held buttons `$28` = $29): bank 7 $C4DE sets `$6B` = $FF. $DC7C then goes to $FD24 instead of the normal way: it fills the board from pairs of random numbers, not from the fixed list. The words STAGE SELECT and TIME SELECT belong to the ordinary menus.
- Holding **Select + Right** (bits $84) would start the program again: bank 7 $C0B8. Nothing calls it.

Seen in MesenCE: with the code the board has the normal shape but **only four kinds of tile**: 東, 久, 原 and 杉, instead of the usual mixture. So nearly every tile fits another and the board is much easier. The characters look like pieces of names, perhaps of the makers (a guess). It is not a stage select.

### The game that plays itself

- `$2A` is held on controller 2. RETRY with OK sets `$25` = 1 ($DA47), which leads to $C75C: if `$2A` = $12 (Up + B), `$6C` = $FF.
- $FF4D, when the board is built again: if `$6C` is set and `$47` = 1, `$6D` = $8F. Otherwise `$6C` is cleared. `$47` is a choice of the settings (bank 6 $B3B8); it is 1 after switching on.
- With `$47` = 1, $FDDA builds the board in pairs from the last to the first, so that it can always be solved, and writes the order into `$0700`-`$078F`.
- $C7F8: with `$6C` the arrow is not moved by the player. $FF05 moves it to the place `$0700` + `$6D`, clicks there and goes one back, until `$6D` = $FF.

Seen in MesenCE (31 December 2026), stage TIGER: `$6C` = FF and `$6D` = 8F; about 14,000 frames later `$6D` = FF, 0 tiles, the picture with the dragon. Control run without controller 2: `$6C` = 0, 144 tiles, no movement.
