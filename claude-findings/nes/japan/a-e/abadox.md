# Abadox (J)

Abadox (Japan).nes

- MD5: 7bc3f1c144fde4e03a05b5f2c4100b92
- SHA1: c5d23ac1f81f2879d95b01ccdb8f7169a9fd632f
- SHA256: e63fb2995067ee21fe88b0d40602802fbb326a7958a72655fc6f68dbbdbc7c1a

## Secrets

There are three codes for the title screen. They are the same as in the [American version](../../usa/a-e/abadox.md). Enter them while the title shows PUSH START KEY, one button at a time, on controller 1. After one wrong button the attempt is lost until the title screen comes round again.

### Power refill

Each time you end a pause, your ship gets the laser, more speed, shield hits and its satellites.

1. On the title screen press **Up, Down, Right, Right, Up, Left, Right, Down, Left, Up**.
2. Press **Start**.
3. In the game, press **Start** to pause and **Start** again to go on. The ship now has the extras.

Confirmed: tried in the emulator.

### Invincible, with power refill and stage select

1. On the title screen press **A, A, Up, B, B, Down, A, B**.
2. If you like, press a button for the stage (see the table below).
3. Press **Start**.

Without a stage button you are invincible from stage 1.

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

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C47B, RESET $FFB0, IRQ $C5BB.

Status: **from code; the three codes were run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C63E. New `$13`/`$14`, held `$15`/`$16`, `$17` = mask.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The three codes and all their buttons are the same as in the [American version](../../usa/a-e/abadox.md), where they also work.

### Secret: three title-screen codes

Enter them on the title screen, one button at a time. $CE0A stores each press in `$05B2-$05BC` (11 bytes), and $CE1D compares them with the tables after Start.

| Code | Table | Buttons | Then | What it does |
|---|---|---|---|---|
| 1 | $CEF6 | Up Down Right Right Up Left Right Down Left Up | Start | **Power refill**: each time the game is unpaused the ship gets the laser, more speed, shield hits and its satellites |
| 2 | $CF01 | A A Up B B Down A B | stage button, optional A, Start | **Invincible**, power refill and stage select |
| 3 | $CF09 | Left Up Right Down Up Right Left Down | stage button, optional A, Start | **Stage select** only |

Stage button (table $CF11):

| Button | Stage | | Button | Stage |
|---|---|---|---|---|
| Up | 2 | | Right | 5 |
| Left | 3 | | Select | 6 |
| Down | 4 | | B | 7 |

- An extra **A** after the stage button starts in the second part of the stage (`$4F` = 1).
- **B, A, Start** goes to state 4 instead ($CEB3), the ending.
- The buffer is cleared only when the title is set up ($CDF2), so one wrong button spoils the attempt until the title comes round again.
- Code 2 sets its flags before the stage button is checked, so code 2 and Start without a stage gives invincibility from stage 1.

Seen in MesenCE, on the title screen with PUSH START KEY:

- Code 1: after a pause the ship has the laser (`$8C` = 2), speed 2, 2 shield hits and four satellites.
- Code 2 with Right: stage 5, and the ship was still flying after 37 seconds without steering. Code 3 with Right: the same stage ended in GAME OVER.
- Code 3 with B, A, Start: the ending and the staff list.

- Code 3 with Right, A, Start: stage 5 starts in its second part (`$4F` = 1), a different place from the one without A.

### Secret: finishing the game makes you invincible

At the end of the ending ($CD86), if neither stage select (`$05AE`) nor a power code (`$05AF`) was used, `$037C` is set to 1. The next game is played
invincible, until Reset or power-off.

Seen in MesenCE: after the ending `$037C` was 1, and in the next game the ship was still flying after 38 seconds without steering. In a normal game the same wait ended in GAME OVER.
I reached the ending with code 3 and then cleared `$05AE` by hand, as if no code had been used.

### Reset

All RAM is cleared ($C3B3). No reset trick.
