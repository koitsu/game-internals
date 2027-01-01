# Thunderbirds (U)

Thunderbirds (USA).nes

- MD5: d291869d4d6ccf2c59e8fae7b5bcda05
- SHA1: 155108009fbf581e5dbb115a64dc29a4fa47f87d
- SHA256: 35f7b23437340133ead7dbcbf9a9bd3f6d82cf2ff1150e0e63908c453b353bbb

## Secrets

### The makers' menu: CONFIGURATION MODE

1. Hold **Up + Left** on controller 1 and switch the console on (or press Reset). Keep holding for about a second. The screen stays black.
2. Let go. Now press **A**, then **B**, then **Select**, one after the other. Any other button starts the normal game.

A menu appears:

| Line | What it is |
|---|---|
| STAGE | where the game begins |
| RANK | EASY, NORMAL or HARD |
| DATE | the number of days, normally 60 |
| ENERGY | 00 to 255 |
| MUSIC, SOUND | a number to listen to, with **A** |
| EXIT | press **A** here to begin |

**Up** and **Down** choose a line, **Left** and **Right** change it. This version does not show which line you are on, so count your presses.

Some numbers for STAGE: 01 a page with all letters, 04 the normal start, 07 the title, 08 the password page, 09 the map of the world, 10, 13 and 17 a mission (10 and 17 after a short talk).

Confirmed: tried in the emulator; the STAGE numbers were tried in the Japanese version. Without Up + Left at power-on the same buttons do nothing special. What ENERGY changes was not found out, and MUSIC and SOUND are from the code only.

### Skip a stage

1. Press **Start** to pause.
2. Hold **A + B + Select + Up + Left** and press **Start**.
3. The mission is over at once, as if you had finished it.

Confirmed: tried in the emulator in the first flying stage.

The Japanese version has both codes too.

### Stop the story

Hold **B + Select**, and nothing else, during the talks and story pictures. By the code they stand still until you let go. From the code only, not tried.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C7A9, RESET $C600, IRQ $C85B.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $CAB5. Buttons in `$7D`, `$7E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip in the pause

Pause the game and hold **A + B + Select + Up + Left** (`$EA`), then press Start: bit 7 of `$87` is set. The stage ends the same way as when it is finished. The Japanese version has the same code.

Seen in MesenCE (26 December 2026): in the first flying stage, pause and press Start with A + B + Select + Up + Left held. `$87` became $C0 and the mission was over at once: the game went back to the base with the pilots.

### CONFIGURATION MODE

- Right after Reset bank 7 $C6A7 looks at the held buttons `$7E`. If they are exactly $0A (Up + Left), it waits for three new presses in `$7D`: $80 (A), $40 (B), $20 (Select). Then `$83` = 0 instead of 4.
- `$83` is the number of the script that the game begins with (bank 7 $CFB9). Script 0 is the menu. Its lines change `$83` (STAGE), `$A6` (RANK), `$016C` (DATE), `$0169` (ENERGY), `$0153` (MUSIC) and `$0154` (SOUND).
- Bank 7 $CFED and $D03B: while `$7E` = $60 (B + Select) the wait routine of the scripts never ends.

Seen in MesenCE (31 December 2026): Up + Left at Reset, then A, B, Select: `$83` = 0 and the menu. Control run with the same three buttons but without Up + Left: the normal opening.

### Passwords

The three numbers are only decoded into flags of the missions and checked (script in bank 6); no special password is compared there.
