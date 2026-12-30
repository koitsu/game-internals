# Hydlide (U)

Hydlide (USA).nes

- MD5: 505e5a242aad2c604136c773f8b92de3
- SHA1: f9767c7b90b2909fa1e90ade58153bcb911c107f
- SHA256: 80dfcd552a5ac3a2ce4576f1ba2004e18d7b8419eafc9c451dff725f8bd3072c

## Secrets

### Start with full strength

1. Enter the password **K9JGH7G3D2LJD9K6**.
2. The game starts with the LIFE, STR and MAGIC bars full. You have no items.

Confirmed: tried in the emulator.

### You cannot die

When your HP reach 0, they fill up again. It lasts until you are back at the title screen. The numbers below must match exactly. If you go over one, switch off or press Reset and begin again.

1. Leave the title screen alone until the demo starts. Do this **exactly twice**.
2. Start a game. Open the menu with **Select** and choose **GAME** (the last line; it only closes the menu). Do this **exactly 4 times**.
3. Die, to get back to the title screen quickly.
4. On the password screen enter a wrong password **exactly 3 times**. Two letters are enough. Each one takes you back to the title.
5. Enter **PSYOBLADERACCOON**.

Confirmed: tried in the emulator. (To see the HP fill up, some values were set there by hand.)

### The strong start with a hidden phrase

This gives the same as the first password, so it is only for the fun of it.

1. Let the demo start **exactly twice**.
2. In a game open the menu with **Select**, choose SPEED and set **HIGH SPEED**. Do this after the demos, because a demo switches it off.
3. Enter a wrong password **exactly 3 times**.
4. Enter **TNESERPTFOSEDNAT** ("TANDESOFTPRESENT" backwards).

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8003, RESET $8000.

Status: **from code; all three passwords were run in MesenCE, the two secrets with the whole preparation done by playing.**

Pad routine: $957E, controller 1 only. Each button gets its own byte, $FF while pressed:
`$B4` A, `$B5` B, `$B6` Select, `$B7` Start, `$B8` Up, `$B9` Down, `$BA` Left, `$BB` Right.

There are two special passwords. Each one works only after a strange preparation, which the password screen checks at
$AEBC with three counters:

| Counter | Counts | Raised at |
|---|---|---|
| `$2A` | wrong passwords | $B907 |
| `$2B` | times the opening demo has started because nobody touched the title screen | $ABD4 |
| `$2C` | times GAME was chosen in the Select menu | $A60D |

The numbers must match exactly. One too many and the password no longer works until the next power-on or Reset.

### Secret 1: you cannot die

1. Let the title screen run into the demo **twice**, no more and no less.
2. In a game, open the menu with Select and choose **GAME** (the last line, which only closes the menu) **4 times**.
3. On the password screen, enter a wrong password **3 times**.
4. Enter **PSYOBLADERACCOON**.

A new game starts with `$28` = $FF. When your HP reach 0, $AF46 looks at `$28` and, instead of the death scene, fills
your HP up to the maximum ($B082). It lasts until you are back at the title screen, which clears `$28`.

Seen in MesenCE: after steps 1 to 4 done by playing, the password is accepted and `$28` becomes $FF. Whenever a slime takes the HP to 0, they go back to
10 (the maximum) and play goes on. For that last check the counters were set by hand and the HP lowered to 1.

Practical notes: a password of only two letters counts as a wrong one, and each wrong password returns to the title. Dying is a quick way back
to the title after step 2; the counters are kept.

### Secret 2: start with full strength

1. Let the demo start exactly **twice**.
2. In a game, open the menu with Select, choose SPEED and set **HIGH SPEED**.
3. Enter a wrong password exactly **3 times**.
4. Enter **TNESERPTFOSEDNAT**, which is "TANDESOFTPRESENT" backwards.

The game swaps this text for an ordinary password stored in the ROM ($AF0D, table $B9B5) and loads it:
**K9JGH7G3D2LJD9K6**. Decoded by hand from $B694 it means HP 100, strength 100, the highest experience level (9, counted
from 0), no items, at the normal starting place.

**K9JGH7G3D2LJD9K6 is a valid password by itself**, so you can type it at any time with no preparation.

Seen in MesenCE, with the preparation done by playing: both passwords start the game with the LIFE, STR and MAGIC bars full. The EXP bar is empty, although the code gives the highest level.

- High speed must still be on when you type the password. The demo turns it off ($ABF2), so do the demos first.
- The number of times you chose GAME does not matter for this one.

### Other checks

| Where | What it does |
|---|---|
| $81FB, $B075, $B264, $B948 | Buttons skip or end a screen |
| $86F0 | Moving; A held = attack |
| $A2EB | Select opens the menu |
| $A831 | Start pauses |
| $AC14 | Title menu |
| $AD22-$AE22 | Password keyboard |

### Reset

No button check and no Reset counter found.
