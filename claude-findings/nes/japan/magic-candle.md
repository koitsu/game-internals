# The Magic Candle (J)

Magic Candle, The (Japan).nes

- MD5: 65147ae34864f6c3c4c0f2cdba36cf4e
- SHA1: c390bf49a18dfb5e4667f2e5a63b849be311f1ec
- SHA256: 3616c71c80294e911998b9b6e86c69b718e8642563917f12e7e9783b06a5cb55

## Secrets

### Sound test

You need two controllers, and it helps to have a friend.

1. Hold **A, B, Select, Start, Up and Right** on controller 1, and **A, B, Up and Right** on controller 2, all at once.
2. Switch the game on or press Reset, and keep holding until SOUND TEST appears.
3. Controller 1: **Right** and **Left** choose the music, **A** plays it. Controller 2 does the same for the sound effects.
4. Press **Start** or **Select** on controller 1 to leave.

Confirmed: tried in the emulator.

### Start in a later part of the game

1. Open and leave the sound test as above. Controller 2 now works as a test controller.
2. On the title choose START and enter a name.
3. Put the cursor on おわり (end). Hold one of these on controller 2 and press **A** on controller 1:

| Controller 2 | You start in |
|---|---|
| **A** | chapter 1 |
| **B** | chapter 2 |
| **Right** | chapter 3 |
| **Left** | chapter 4 |
| **Up** | the part after chapter 4 |
| nothing | the prologue, as usual |

Confirmed: tried in the emulator.

### 1,000 gold for each press

1. Open and leave the sound test as above, then start or continue a game.
2. While you walk around, press **A** on controller 2. You get 1,000 gold.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C003, RESET $FFB0, IRQ $C072.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 15 $C07F. Buttons in `$06`, `$07`, `$83`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: sound test and test controller

- At start-up bank 13 $B331 (called from bank 15 $C600 by way of $B276) checks `$06` = $F9 and `$07` = $C9. Then `$D7` = 1 and the sound test starts (text $B49F; music up to $1A, sounds up to $1C).
- With `$D7` = 1, bank 13 $ABC2 (called at bank 15 $C682) looks at controller 2 when a new game starts: A, B, Right, Left, Up give `$6E3E` = 1, 2, 3, 4, 6.
- While walking: A on controller 2 opens a window (bank 15 $C8FF). B skips something at $C935, probably the fights, but this is not certain.

To test: watch `$D7` and `$6E3E`.

Seen in MesenCE (26 December 2026): THE MAGIC CANDLE 1991.10.26 / SOUND TEST opened; `$D7` = 1.

Seen in MesenCE (26 December 2026): `$6E3E` = 1, 2, 3, 4 and 6 with A, B, Right, Left and Up on controller 2, 5 without; the title of the chapter and then another place on the map came each time (chapters 2 and 3 with level 5). In chapter 1 one press of A on controller 2 while standing on the map changed GOLD from 40 to 1040. So $C8FF does not open a window, as was written above. More than one press and a continued game were not tried.
