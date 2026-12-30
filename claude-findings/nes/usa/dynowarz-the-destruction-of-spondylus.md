# Dynowarz - The Destruction of Spondylus (U)

Dynowarz - The Destruction of Spondylus (USA).nes

- MD5: c18de1d08066f83a00d6e2f3742746c8
- SHA1: 0de1afef6453bea0f8b69294e1524195d5666758
- SHA256: 6553ca07d273aca1b84c772a5291a4e887e3c8717046051bf24398e63d53756f

## Secrets

### Special passwords

1. On the title menu choose PASS WORD.
2. Enter one of these numbers: **Left** and **Right** move, **Up** and **Down** change a digit.
3. Press **Start**.

| Password | What it does |
|---|---|
| **0916** | Level select. Press **Up** or **Down** to choose level 1 to 29, then **Start**. No number is shown, so count your presses |
| **1965** | Sound test. **B** goes to the next of 35 sounds, **A** plays it, **Start** leaves. The title screen looks the same as before |
| **9425** | Shows the ending. Press **Reset** afterwards |
| **8708** | Weapon cheat, see below |
| **7777** | **Up** and **Down** change the robot dinosaur on the title screen into others, **Start** leaves |

**Weapon cheat:**

1. Enter **8708**. You are back at the title. If you like, enter a stage password now.
2. Start a game and pause it.
3. Press **Up** or **Down** to change the power of your weapon (3 levels). A higher level means more shots at once.

It stays on until Reset.

Confirmed: tried in the emulator.

### Normal stage passwords

Choose PASS WORD on the title menu, enter the number and press **Start**. The levels are counted as in the level select above. The screen shows the stage (ST).

| Password | Starts at level | Shown as |
|---|---|---|
| 8547 | 1 | ST 1 |
| 5431 | 6 | ST 2 |
| 9892 | 10 | ST 3 |
| 6315 | 14 | ST 4 |
| 7452 | 18 | ST 5 |
| 1697 | 22 | ST 6 |
| 6425 | 26 | ST 7 |

Confirmed: tried in the emulator. All seven were tried.

## Technical details

Mapper 1 (MMC1), PRG 8x16K, CHR 16x8K. NMI `$C982`, RESET `$C05B`, IRQ `$C981`.

Status: **from code; all five special passwords were run in MesenCE.**

Pad routine `$CA25` (controller 1 only): held `$12`, new `$D6`.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: five special passwords

Choose PASS WORD on the title menu. Left/Right move between the four digits, Up/Down change them, and
Start confirms. The checker is bank 3 `$87CF`-`$885D`, with 12 passwords in the table at `$8862`. Seven are normal stage
passwords. The last five are hidden functions:

| Password | What it does | Code |
|---|---|---|
| **0916** | Level select: Up/Down pick level 1-29, Start plays it | `$88E2` |
| **1965** | Sound test: B picks the next of 35 sounds, A plays it, Start leaves | `$8899` |
| **9425** | Plays the ending. It never returns, so press Reset afterwards | `$8C55` |
| **8708** | Weapon cheat, see below | `$8815` |
| **7777** | Graphics test: Up/Down step a title screen object through 7 animation sets, Start leaves | `$8929` |

**8708** sets `$0480` = 1 and goes back to the title. Start a game, pause it, and press Up or Down: each press moves the
weapon power (`$D5`) to the next of its 3 levels (`$C727`-`$C757`). For at least two of the weapons a higher level means more shots at once: 1, 2 or 3 (`$D7C3`),
or 2, 3 or 4 (`$D866`). It stays on until Reset. A stage password can be
entered after it, because nothing else writes `$0480`.

**0916** shows no number on the screen, so count the presses of Up. Seen in MesenCE: 9 presses and Start begin a level marked ST 3,
28 presses one marked ST 7.

**1965** shows nothing either: the title screen simply stays. Seen in MesenCE: each press of B adds 1 to the sound number `$049E`, and after each press of A the
data sent to the sound chip changes, compared with a run in which only B was pressed. This was checked for sounds 1 to 6, from that data and not by ear. The user listened to the other 29: they are all music or sound effects from the game.

**9425** as seen in MesenCE: the staff list and THE END.

**8708** as seen in MesenCE: in the pause each press of Up moves `$D5` on: 0, 1, 2, 0.

**7777** as seen in MesenCE: the object is the robot dinosaur at the right of the title screen. Up/Down changes it into
seven different ones, among them upright, four-legged and winged ones.

### Normal stage passwords

From the table at `$8892`:

### Other checks

| Where | What |
|---|---|
| `$80AF`-`$813B` | Title menu: Select or Up/Down, then Start |
| `$C844` | Start pauses |
| `$FBC1` | Select, normal play on certain levels |
| `$8A33` | Any button skips the screen |

### Reset

RAM is always cleared, so there is no Reset trick.

Seen in MesenCE (26 December 2026): all seven stage passwords were typed. They set the level `$84` to $01, $06, $0A, $0E, $12, $16 and $1A, and the screen shows ST 1 to ST 7. The made-up number 1234 is not accepted.
