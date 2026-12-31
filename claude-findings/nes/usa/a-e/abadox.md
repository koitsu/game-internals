# Abadox - The Deadly Inner War (U)

Abadox - The Deadly Inner War (USA).nes

- MD5: b41a356c8d91984d743be2153a64bcd7
- SHA1: a7d4f01d6250d3c6d065ed45c99088b7b9949f0b
- SHA256: 4e0bc83316a008b3957310717a43dbf12631098d54b687aef9372fe2bc1b74bf

## Secrets

There are three codes for the title screen. Enter them on the **second** screen, the one with the copyright text and PRESS START. (The logo comes first; press Start there.) You have about 10 seconds. After one wrong button the attempt is lost until the title comes round again.

### Power refill

Each time you end a pause, your ship gets the laser, more speed, shield hits and its satellites.

1. On the title screen press **Up, Down, Right, Right, Up, Left, Right, Down, Left, Up**.
2. Press **Start**.
3. In the game, press **Start** to pause and **Start** again to go on. The ship now has the extras.

In one part of stage 7 the refill does not work.

Confirmed: tried in the emulator.

### Invincible, with power refill and stage select

1. On the title screen press **A, A, Up, B, B, Down, A, B**.
2. If you like, press a button for the stage (see the table below).
3. Press **Start**.

Without a stage button you are invincible from stage 1. It lasts until Reset, also after a game over.

Confirmed: tried in the emulator.

### Stage select

1. On the title screen press **Left, Up, Right, Down, Up, Right, Left, Down**.
2. Press the button for the stage:

| Button | Stage |
|---|---|
| **Up** | 2 |
| **Left** | 3 |
| **Down** | 4 |
| **Right** | 5 |
| **Select** | 6 |
| **B** | 7 |

3. If you like, press **A** as well to start in the second part of the stage.
4. Press **Start**.

Confirmed: tried in the emulator.

### Watch the ending

1. Enter the stage select code above.
2. Press **B**, then **A**, then **Start**.

Confirmed: tried in the emulator.

### Invincible after finishing the game

1. Finish the game without the stage select or a power code.
2. Play again. You are now invincible until you press Reset or switch off.

Tried in the emulator only in part: the ending was reached with the stage code, and the game's memory was then changed as if no code had been used. The next game was invincible.

## Technical details

Mapper 1 (MMC1), PRG 8x16K, CHR 16x8K. Fixed bank 7 at $C000. NMI $C47B, RESET $FFB0 -> $C3A4.

Status: **from code; the three codes and the invincibility after the ending were run in MesenCE.**

Pad routine $C5E1/$C60F (bank 7): held `$15`/`$16`, new `$13`/`$14`, reads D0 and D1.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.
`$17` masks which held buttons are suppressed: `$FF` in the menus (true new presses),
`$0E` in play (A and directions pass through while held).

### Three title-screen codes

All are entered on the **title screen with PRESS START** (state $0E, $CC49), one button at a time.

- $CDCD records every non-zero `$13` into `$05B2-$05BC` (11 bytes, count `$05B1`).
- Start is recorded too, then $CDE0 compares the buffer with the tables.
- The buffer is only cleared when the title is set up ($CDB5). A wrong press therefore
  spoils the attempt until the title comes round again.
- The title gives up after `$0258` = 600 frames (10 s), whatever is pressed ($CC90).
  The code must be finished in that time.

| Code | Table | Buttons | Then |
|---|---|---|---|
| 1. Power refill | $CEB9 | Up Down Right Right Up Left Right Down Left Up | Start |
| 2. Invincible + refill + stage select | $CEC4 | A A Up B B Down A B | stage button, optional A, Start |
| 3. Stage select only | $CECC | Left Up Right Down Up Right Left Down | stage button, optional A, Start |

Stage button (table $CED4), result in `$3D`:

| Button | Stage | | Button | Stage |
|---|---|---|---|---|
| Up | 2 | | Right | 5 |
| Left | 3 | | Select | 6 |
| Down | 4 | | B | 7 |

- An extra **A** after the stage button sets `$4F` = 1: start in the second part of the stage
  (`$3D`*2+`$4F` indexes the map/bank tables, $FC06).
- **B, A, Start** is special: $CE76 selects state 4 instead, which is the state the last stage
  enters when it is finished ($D04C). It goes straight to the **ending** (4 -> 5 -> $11 -> $12).
- If the stage button is missing or invalid, the game starts at stage 1. Code 2's flags have
  already been set by then, so code 2 + Start gives invincibility from stage 1.

#### Effects

- **Power refill** (`$05AF` = 1). Each time the game is *unpaused* in the normal play state,
  $C72C copies it to `$05B0` and $CE82 gives: weapon type 2 (`$8C`), speed 2 (`$8B`),
  2 shield hits (`$89`), the B-button shot at level 3 (`$037D`), and four frames of the
  satellite pickup (`$95`), enough for the maximum of 4. The same variables are raised by
  the pickup handlers at $F0B2-$F113. The separate play state at $CF8B (used in stage 7)
  has its own pause code without the refill.
- **Invincible** (`$037C` = 1). The hit routine $DD05 and the solid-tile check $DE09 skip
  the death branch ($DD35).

`$037C` is never cleared by the program, only by the RAM clear at reset. It survives game over.
`$05AF` is cleared each time the title is set up.

Seen in MesenCE: **the screen for the codes is the second one**, with the copyright text and PRESS START. The logo comes first; press Start there.
On the logo screen the codes do nothing.

- Code 1: after a pause the ship has weapon 2, speed 2, 2 shield hits and four satellites.
- Code 2 with Right: stage 5. The ship was still flying after 37 seconds without any steering. With code 3 the same stage ended in GAME OVER.
- Code 3 with Left: stage 3. Code 3 with B, A: straight to the ending.

### Finishing the game also makes you invincible

At the end of the ending (state $12, $CD49), if neither stage select (`$05AE`) nor the power
code (`$05AF`) was used, `$037C` is set to 1. The next game, until power-off or Reset, is
played invincible.

Seen in MesenCE: after the ending the next game starts with `$037C` = 1, and the ship is still flying after 38 seconds without any steering. A game
started normally is at GAME OVER by then. I reached the ending with code 3 (B, A) and cleared `$05AE` by hand, so that it counted as an honest finish.

### Reset

All RAM cleared, no signature, no reset trick.

### Other button consumers

Pause $C722/$CF8E, intro skip $C917, demo exit $CA5F (Select/Start), continue menu $D1E6,
movement and fire $DE45/$E0B9/$E110/$E1CA/$E257. Pad 2 (`$14`) is read but never used.

### The weapon types

Seen in MesenCE, with `$8C` set by hand and B tapped once:

| `$8C` | One press of B fires |
|---|---|
| 0 | one small bullet (the normal gun) |
| 1 | one large ring |
| 2 | one long laser beam. This is the weapon the power refill gives. |
| 3 | three small rings that spread out |
| 4 | five balls that spread out in a wide fan |

The number of shots is the first byte of each row in the table at $E489 (1, 1, 1, 3, 5). 5 draws a wrong figure for the player, so it is
probably not a real type.

### Not covered

What the game's manual calls these weapons.
