# Thunderbirds (J)

Thunderbirds (Japan).nes

- MD5: f2bc3114b0b319c6e244dc4d57c0edbd
- SHA1: c0253d05858c80c0acc92931b8287c39d3d15824
- SHA256: 5a4703dc92f0eb9fa8e22dfdba4aef2547638e34471646284338d6d3b00736f5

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

**Up** and **Down** choose a line, **Left** and **Right** change it.

Some numbers for STAGE: 01 a page with all letters, 04 the normal start, 07 the title, 08 the password page, 09 the map of the world, 10, 13 and 17 a mission (10 and 17 after a short talk).

Confirmed: tried in the emulator; the STAGE numbers were tried in the Japanese version. Without Up + Left at power-on the same buttons do nothing special. What ENERGY changes was not found out, and MUSIC and SOUND are from the code only.

### Skip a stage

1. In a stage press **Start** to pause.
2. Hold **A + B + Select + Up + Left** and press **Start**. The stage should end.

Tried in the emulator: the game accepts the combination in the first flying stage. The end of the stage itself was not seen here, but in the American version the mission ended at once.

The American version has both codes too.

### Stop the story

Hold **B + Select**, and nothing else, during the talks and story pictures. By the code they stand still until you let go. From the code only, not tried.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D1A9, RESET $D000, IRQ $D240.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $D498. Buttons in `$7D`, `$7E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip in the pause

Pause the game and hold **A + B + Select + Up + Left** (`$7E` = $EA), then press Start: bank 7 $DDC0 sets bit 7 of `$87`. The stage ends the same way as at bank 3 $A1E5, which sets the same bit.

Seen in MesenCE (26 December 2026): the combination in the pause of the first flying stage sets bit 7 of `$87` ($80), as in the American version, where the mission then ended at once. The end of the stage itself was not seen here.

### CONFIGURATION MODE

- Right after Reset bank 7 $D0A7 looks at the held buttons `$7E`. If they are exactly $0A (Up + Left), it waits for three new presses in `$7D`: $80 (A), $40 (B), $20 (Select). Then `$83` = 0 instead of 4.
- `$83` is the number of the script that the game begins with (bank 7 $D929). Script 0 is the menu. Its lines change `$83` (STAGE), `$A6` (RANK), `$016C` (DATE), `$0169` (ENERGY), `$0153` (MUSIC) and `$0154` (SOUND).
- Bank 7 $D95D and $D9AB: while `$7E` = $60 (B + Select) the wait routine of the scripts never ends.

Seen in MesenCE (31 December 2026): Up + Left at Reset, then A, B, Select: `$83` = 0 and the menu. STAGE 02, 03, 05 to 18 were started with A on EXIT; 02, 03 and 05 showed a black screen for the first 1000 frames.

### Passwords

The three numbers are only decoded into flags of the missions and checked (script in bank 6); no special password is compared there.
