# Summer Carnival '92 - Recca (J)

Summer Carnival '92 - Recca (Japan) (En).nes

- MD5: d1977209742b71a93e4ebc1afa0063dc
- SHA1: 7e8506e047699bdef04a77c2cf50335be8133121
- SHA256: b4197f6d0bb517d5144bfe799e1c03c9ff07048b72884a4487821f1711a59d25

## Secrets

### Sound test

1. On the title menu, press **Select** until the marker is on TIME ATTACK.
2. Press **Select** once more and keep it down. The marker is now on NORMAL GAME.
3. Press **Start** and keep holding **Select** for about two seconds, until the sound test opens. **Start** leaves it.

Confirmed: tried in the emulator.

### Start in a later stage

1. Open the sound test as above, but do not let go of **Start** when it opens. (A new press of Start leaves the test.)
2. Hold **A and B** as well and press **Select** several times. Each time, the stage number goes up by one (up to 12).
3. Leave with **Start** and begin a game.

Confirmed: tried in the emulator.

### Hidden game: ZANKI ATTACK

1. On the title menu put the marker on SCORE ATTACK (press **Select** once).
2. Press **Up, A, B, Select and Start** all at the same moment and keep holding them for about two seconds. You begin with 49 ships in reserve.

Confirmed: tried in the emulator.

### Change the score for extra lives

1. Hold **Select** while you switch the game on or press Reset, and keep holding while the opening appears. CHANGE LIMIT opens.
2. Change the score with the **d-pad**. **Start** leaves.
Confirmed: CHANGE LIMIT was opened in the emulator. The change itself was only read in the code.

### You never lose a ship

1. Open CHANGE LIMIT as above: hold **Select** while you switch on. When the screen is there, let go.
2. Press **Up, A, B, Select and Start** together and hold them for about two seconds, until the screen has gone.
3. On the title menu begin a game. You still explode when you are hit, but the number of ships never goes down. It lasts until you switch off or press Reset.

Confirmed: tried in the emulator. The ship was hit seven times and no ship was lost; without the buttons the game was over in the same time.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $DC80, RESET $FF96, IRQ $E603.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $E586. Buttons in `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets on the title menu

New presses are in `$1F`, held buttons in `$20`. Title menu: `$2F`, tables bank 7 $DBA7.

- Bank 7 $D44D, `$2F` on NORMAL GAME: Select held: sound test ($D453, bank 6 $A467). `$20` = $F8 (Up+A+B+Select+Start): `$FD` = 6, ZANKI ATTACK.
- Sound test, bank 6 $A562: A+B+Start held and Select new: `$01B5` goes up by one (0 to 11, table $85B2). Bank 4 $82E7 uses it for the stage script (table $82F9). From 4 on the title also changes ($DB59). The game sets the same variable when it is beaten (bank 4 $8293).
- Power-on, bank 7 $D412: Select held: CHANGE LIMIT (bank 6 $A050), `$07FB`/`$07FC`.
- The same buttons as for ZANKI ATTACK held on leaving: `$07FD` = $F8. Bank 7 $FA48 then skips a decrease of `$86`, which is the number of ships.

To test: watch `$FD`, `$01B5`, `$07FB`/`$07FC` and `$07FD`.

Seen in MesenCE (26 December 2026): the check at $D44D runs about 60 frames after Start, so the buttons must stay down. Sound test: a screen in Japanese (なぐざっと さまあかあにばる さうんどてすと). With Start, A and B held and Select pressed four more times `$01B5` = 4 and the number 05 was drawn; the game was not started from there. ZANKI ATTACK: `$FD` = 6, STAGE 1, 49 ships. With Select held through a Reset CHANGE LIMIT 0010000 opened; the change and the last function were not tried.

Seen in MesenCE (31 December 2026): CHANGE LIMIT left with all five buttons held: `$20` = $F8 at $D42D, `$07FD` = $F8. NORMAL GAME without touching the controller: $FA48 ran 7 times in 3,000 frames, the decrease at $FA52 never; `$86` stayed 4 for 5,300 frames (first boss). Without the buttons `$86` was $FF after 3,100 frames and the RESULT screen came. `$07FB` and `$07FC` were not changed in this test.
