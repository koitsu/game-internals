# Star Trek - The Next Generation (U)

Star Trek - The Next Generation (USA).nes

- MD5: 2ad7b0be4966553c95031725f35051d9
- SHA1: 501eeeb0415414253fe160717e675991f53dd52b
- SHA256: e4cf275b17a25a872b73d80550339c705bd2b62f3d3b6537859c1d65d07ff432

## Secrets

### Cheat mode: password OVERRIDE

1. Choose PASSWORD on the menu and enter **OVERRIDE**. **Up** and **Down** change a letter, **Left** and **Right** move.
2. Press **A**. A sound plays and the letters stay.
3. Press **B** to go back, then choose START GAME.

You can now do two things:

- **Choose the mission:** while Picard explains a mission, press **Up** to get another one. Repeat it as often as you like.
- **Win the Borg mission at once:** once you are at the planet, hold exactly **A + B + Select**.

The Borg mission begins with "Investigate report of an unidentified ship near planet ...". You get it only at the highest rank. To start with that rank, enter the password **VASH** after OVERRIDE. Then press **Up** during the explanation until it appears.

Confirmed: tried in the emulator. (For the Borg mission, the mission and the rank were set there by hand.)

### Sound test: password WHOOSH

1. Enter the password **WHOOSH** and press **A**.
2. Stay on this screen and use **controller 2**:
   - **Up** and **Down**: number of the music (0 to 20), **B** plays it
   - **Left** and **Right**: number of the sound effect (0 to 44), **A** plays it
   - **Select**: stops the music

Confirmed: tried in the emulator.

### Passwords for the ranks

From the lowest rank to the highest: **LORE, SELA, SAREK, SOONG, VASH**.

Confirmed: LORE and VASH were tried in the emulator. The others come from reading the game's code.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C11F, RESET $FFF1, IRQ $C19E

Status: **from code; both secret passwords, two of the rank passwords and both cheats were run in MesenCE.**

Pad routine: bank 7 $C43E. Held $0423/$0424.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret password: OVERRIDE (cheat mode)

**Choose PASSWORD on the menu, enter OVERRIDE and press A.** A sound plays and the letters stay. Press B to go back, then START GAME. Up and Down
change a letter, Left and Right move the cursor.

The password screen compares your entry with seven words at bank 6 $BF8E (compare at $BEEE). OVERRIDE clears `$0592` ($BEB2), which is 2 after
power-on ($E2E4). That turns on:

| Where | Buttons | What it does |
|---|---|---|
| While Picard explains the mission | **Up** | You get another mission instead. Can be repeated (bank 0 $9589) |
| In the Borg mission, once you are at the planet | hold exactly **A + B + Select** | You win the mission at once ($DCBF) |

The Borg mission is the one that begins "Investigate report of an unidentified ship near planet ...". It is mission 1 of 20 and is only given out
at the highest of the five ranks (lists at bank 0 $A300). Enter VASH after OVERRIDE to start at that rank. Then press Up during the explanation until
it appears.

Normally this mission needs step 5 (`$07C5` = 5), which the game sets once `$06FB` has reached 100 (bank 0 $9716). `$06F8,x` is the damage
of ship `x` (each hit adds to it, and a ship is destroyed when it reaches its limit `$066C,x`, bank 7 $DFAC-$DFCC), so `$06FB` is the damage of ship 3, the
Borg ship: slot 3 holds the first ship at a location (loader $D419), and for mission 1 the list at bank 0 $9F76 puts there the ship with the record at $EFD0. Its own routine is
$DC95, the one with the A+B+Select check, and its limit is 250. So **you have to bring the Borg ship to 100 of its 250 damage**. For ships handled at $E01D it goes down again by itself, by 1 every second frame, so you have to hit fast. The buttons set the goal to 7
directly ($E1BC, $DD6F), and $E407 accepts that as success.

With OVERRIDE one display also draws the same number (`$07CD`) with other characters, 16 further on in the character set (bank 0 $9984). The value itself does not change.

Seen in MesenCE: after OVERRIDE, Up on the explanation gave a different mission each time; without it Up does nothing. At the planet, holding A+B+Select
led to "Earth has been saved from the massive onslaught of the Borg" and "Your mission has been completed successfully". Without the buttons, or without
OVERRIDE, nothing happened. For this the mission and the rank were set by a change in the emulator's memory instead of waiting for them.

### Secret password: WHOOSH (sound test)

**Enter WHOOSH as the password and press A.** Then use **controller 2** on the same screen ($BD04). Two numbers appear next to the password:

| Controller 2 | What it does |
|---|---|
| Up / Down | first number, the music, 0 to 20 |
| B | plays that music |
| Left / Right | second number, the sound effect, 0 to 44 |
| A | plays that sound effect |
| Select | stops the music |

Seen in MesenCE: Right shows 00 01, then Up makes it 01 01.

### Normal passwords

The other five words are the ones the game gives you with a new rank: LORE, SELA, SAREK, SOONG, VASH, from the lowest rank (`$07BF` = 0) to the highest (4).

Seen in MesenCE: LORE and VASH start a game with rank 0 and 4. The game itself shows VASH together with "Rank: Captain".

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $D0E4 | Start | pause |
| bank 0 $B685, bank 5 $BA3C | D-pad, A, B | bridge menus |
| bank 6 $BD09 | controller 2 | a second player can work part of the ship |
| bank 0 $B9F4 and others | Select | leaves a screen |
