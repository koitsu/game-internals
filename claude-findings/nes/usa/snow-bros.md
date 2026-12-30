# Snow Bros. (U)

Snow Brothers (USA).nes

- MD5: a0b07c05c0013599b71294648162b6db
- SHA1: 3abd697c00f86badd73c59dca11d1d439936c31f
- SHA256: b2b9e54040d7eb594793b2045161cdd1068a3ac5f0db04c5180239172f5c33fb

## Secrets

### Time mode

Timed games with a short list of stages.

1. On the title screen press **Up** twice, **Right** 8 times, **Down** twice, **Left** 8 times.
2. Press **Start**. The screen TIME MODE SELECT opens.
3. Choose NOMAL (sic, the normal game), 2 MINUTES, 3 MINUTES or 5 MINUTES, and press **Start**.
4. Start the game from the title. A clock counts down on the screen.

| Choice | Stages |
|---|---|
| 2 MINUTES | 1, 7, 13, 29, 33, 51 |
| 3 MINUTES | 4, 6, 9, 25, 18, 21, 34, 33, 52 |
| 5 MINUTES | 5, 8, 9, 13, 18, 24, 22, 33, 25, 38, 41, 44, 46, 48, 53 |

If you press something wrong, press **B** and start the code again.

Confirmed: tried in the emulator with 2 MINUTES. The lists of stages come from reading the game's code.

### Leftover

Test screens of the developers are still in the game, but they cannot be reached.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C246, RESET $FFD8, IRQ $C0C0

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 7 $C715. Held $1B/$1C, new $1D/$1E, auto-repeat $1F/$20.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: hidden mode menu

On the title screen press:

**Up, Up, Right x8, Down, Down, Left x8**, then **Start** (or A).

This opens a hidden screen with four choices (0 to 3). Start or A accepts one and returns to the title. Choice 0 is the normal game. Choices 1, 2 and 3 each play a short fixed list of stages, with a different minute value for each:

| Choice | Minutes value | Stages (counting from 1) |
|---|---|---|
| 1 | 2 | 1, 7, 13, 29, 33, 51 |
| 2 | 3 | 4, 6, 9, 25, 18, 21, 34, 33, 52 |
| 3 | 5 | 5, 8, 9, 13, 18, 24, 22, 33, 25, 38, 41, 44, 46, 48, 53 |

That they are timed challenges is a reading of the code: the value is loaded into $80, next to $7F, and $A1D1-$A1FB turns the pair into minutes and two-digit seconds.

How it works:

- $A61F records each D-pad press in $06FC. **B clears the list**, so press B first if you slipped.
- On Start or A, $A5E5 compares the list with $A60A: 08 08, 01 x8, 04 04, 02 x8, FF. It must match from the first press to the last.
- A match sets screen number $0353 to 6. That screen ($9F88) stores the choice in $0754.
- $8026 uses $0754 to pick the minutes from $8108 and the stage list from $DBC1/$DBC5.

Seen in MesenCE: the screen is headed TIME MODE SELECT, and the four choices are called NOMAL (sic), 2 MINUTES, 3 MINUTES and 5 MINUTES.
With 2 MINUTES a clock counts down on the screen, so they are timed games.

### Leftover: debug stage select

Bank 6 $A41F-$A504 is a test screen: the D-pad picks the stage, controller 2 Up/Down changes $0754, A and B play sounds, and Select + B sets the demo flags. The screen table at $9F6A has no entry for it and nothing else calls it, so it cannot be reached with buttons. Another test screen (a background viewer, $A505) is entry 2 of the table, but only that screen itself sets number 2.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $A26A | Start, A | title |
| $A2D8 | D-pad, Start, A | 1 or 2 players |
| $A690 | Start | pause |
| bank 4 $82F0 | A | continue |
