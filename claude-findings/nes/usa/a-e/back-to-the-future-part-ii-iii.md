# Back to the Future Part II & III (U)

Back to the Future Part II & III (USA).nes

- MD5: 7d8a7865abe7780889e1982791f5413a
- SHA1: ef76978ba4dd86a4b9bc930d625cbcf39d77a026
- SHA256: 53f77cd22fa8b3951ca6235c027a6185079a6541dc39437f44499b5dd5abf32f

## Secrets

### Begin with Part III

The game tells you this after you have finished Part II.

1. Wait until the title says PRESS START TO BEGIN GAME. Hold **B** and press **Select**.
2. A row of 23 mixed letters appears: POWISTHECUTEROXCALFPAIR. You must make **FLUXCAPACITORISTHEPOWER** of it.
3. **Left** and **Right** move the arrow. **A** picks up a letter. Now **Left** and **Right** carry it along, and the letters that it passes move aside. **A** puts it down.
4. When all letters are right, the title comes back by itself. Press **Start**. The story of Part III is told (MARTY HELP!), and Part III begins.

**Select** leaves the page without a password.

Confirmed: tried in the emulator up to the letter of Doc at the beginning of Part III.

### Leave a room at once

1. Go through a door into one of the rooms where you have to get an object.
2. Hold **B + Select** on controller 1.
3. The room ends at once and you are back outside. You do not get the object.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C788, RESET $C000, IRQ $C787.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $F8C6. Buttons in `$62`, `$63`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Skip in the opening

In the opening (wrong, see below) hold **B + Select**: `$68` is raised by 1 (bank 7 $DB55), which goes on to the next part or stage.

### Read again in the code (26 December 2026)

Correction: this is not in the opening. Bank 7 $DB1A is the routine that runs once per frame in the **object rooms**. $DE11 puts its address into `$6E`/`$6F` when a room is prepared ($DD5C, called from $C528 with the number of the room in `$03DC`, 0 to $2E). The outside world has another routine ($F036, set at $F000).

`$62` are the held buttons of controller 1; both B and Select must be down, others may be. `$68` + 1 ends the loop of the room ($C61E: `lda $67; ora $68`). `$67` and `$68` were set to 0 before. `$ED` (object found) stays 0. The check comes at the end of the frame and is skipped while bit 5 of `$060A` is set (the player is losing a life).

Bank 2 $BA48 to $BADC is a second tool of the makers: controller 2 changes a room number in `$046A` (Right + 1, Left - 10, Down - 1, ...), Select takes it (`$03DC`, `$68` + 1) and A ends the room with the object (`$ED` + 1, `$67` + 1). No call of this routine was found, so it cannot be used.

To test: enter any door, wait until you can move, hold B + Select: `$68` = 1 and the outside comes back.

Seen in MesenCE (26 December 2026): a room (a toy shop) was opened by hand instead of the first street ($C4FD changed to load 1 and jump to $C528). B + Select there: `$68` = 1 at once and the picture faded out. Without the buttons the room went on. One extra life was missing afterwards; whether the code costs a life in a normal game or only in this test is open.

### The password

- Title, bank 7 $CF5F: A or Start ends the title; B with Select leaves it another way, to the letter page (room number $80, $CF8E). The same page is used in the rooms to unscramble the name of an object.
- The letters are at `$0250`, the right order at `$0270` (bank 4 $B6AF). $B131 compares them in every frame while no letter is picked up. If they are the same, `$ED` = 1, and $CF9F keeps it in `$87`. With `$87` set, a new game begins in place $30 ($C1DC), which is Part III.
- The hint is at bank 1 $BAAF and after it, in the text at the end of Part II.

Seen in MesenCE (31 December 2026): all letters in order: `$87` = 1, then YOU CAME TO THE RESCUE, DEFEATED BIFF and MARTY HELP! Control run with two letters moved, left with Select: `$87` = 0, and the first street of Part II. Select alone on the title does nothing.
