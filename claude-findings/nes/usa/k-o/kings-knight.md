# King's Knight (U)

King's Knight (USA).nes

- MD5: ff2b1ffc7e28fe36c035c8a3b4b16b7f
- SHA1: d0b6680f41119a135276df8fe9d1620bd3fc5c3c
- SHA256: 52aaaa54685a1fe6fb148f837d868139900d25e62491b96b35e5cc778b3a63a1

## Secrets

### A much better hidden room

1. In the stage of the **fourth knight**, hold **Select** while you enter the hidden cave.
2. You get another room than usual: a wide path full of power-ups (11 arrows that give back life, and two better items), with no enemies until the boss at the end.

Confirmed: tried in the emulator. (The cave was entered there by changing the game's memory. What comes after the boss was not checked.)

### Choose which knights to play again

1. Play the stages of all four knights once.
2. On the title screen press **Select** instead of Start.
3. Choose a knight with **Up** and **Down**, and press **A** to play that stage again.
4. Press **Start**. Stages you did not choose are skipped. If you choose none, you go straight to the last stage.

It still works after Reset, but not after switching off.

Confirmed: tried in the emulator. (That the four stages had been played was set there by hand.)

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $BEB3, RESET $8E52.

Status: **from code; the replay choice and the hidden room were run in MesenCE.**

Pad routine: $BEF9, controller 1 only, `$25`.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: choose which knights to play again

First play the stages of all four knights once. Then, on the title screen, press **Select** instead of Start ($86B9).
A screen comes up ($87BB) where you choose:

| Button | What it does |
|---|---|
| Up / Down | choose a knight |
| A | mark that knight's stage to be played again (`$5F,x`) |
| Start | begin |

Stages you did not mark are skipped. If you mark none, you go straight to the last stage. If all the knights are dead, the game
returns to the title.

Before the four stages have been played, Select does nothing: `$0520` is 1 after power-on and becomes 0 at $8969. It survives
Reset, but not power-off.

Seen in MesenCE with `$0520` = 0 set by hand: Select on the title opens a list of the four knights with their levels. Marking one and pressing Start
begins that knight's stage. With `$0520` = 1 Select does nothing.

### Secret: the other hidden room

In the **fourth knight's stage**, hold **Select** while you enter the hidden cave. You get room 9 instead of room 8 ($8C44): **a wide path full of
power-ups, with no enemies until the boss.** It is much better than the normal room.

| | Room 8 (normal) | Room 9 (Select held) |
|---|---|---|
| Up arrows (each gives back 1 of the 12 parts of the life bar, $9CBA) | 2 | 11 |
| Other items | none seen | one that makes your shots stronger (`$9B`, $9CD6), and one of the four pieces kept in `$9F` ($9CF9) |
| On the way | gravestones, dragon heads, fire, enemies | nothing |
| End | not reached | a winged enemy next to the stairs that lead out |

The arrows lie open on the path. The code is the same for both rooms; only the map differs.

Seen in MesenCE, with the cave entered by a memory change instead of finding it. The items were counted from the map data in memory while the room
scrolled by. The knight only stood still, and died at the winged enemy; I did not check what happens after the stairs.
In room 8 the knight died before the end, so there may be more items further on.

### Other checks

B casts magic ($829D).

### Reset

RESET compares 8 bytes at `$078D` with a table ($8EA4). If they match, the progress and scores are kept. There is no Reset
counter and no button check.
