# RPG Jinsei Game (J)

RPG Jinsei Game (Japan).nes

- MD5: 3dea44b562c0f139cdf072d966b6c675
- SHA1: 3661fcb745d70eadfed31add868ab803dd81eddb
- SHA256: 7a44f1e658900a3530122ed69be3cc160f9982696d80664bdbec3eef8a04260c

## Secrets

All five codes are entered on the title screen (TAKARA PRESENTS). Press the buttons one after another, in this order, and finish with **A**. If you make a mistake, press A and start again after a reset.

### Sound test

Select 8 times, Up 3 times, B 3 times, Down once, then **A**.

A screen for music (BGM) and sound effects (SE) appears.

### Message from the programmer

Down 8 times, B 6 times, Left 3 times, Select 9 times, then **A**.

A portrait appears, with a message that names the programmer and gives the date August 1992. On this screen press **Select, Up, Down**: a second name appears, the one who gave support. **A** goes on to the game.

### No chance meetings

Right 5 times, Left 3 times, Select twice, Up 3 times, then **A**. Then press **A** once more to go on.

The things that happen by chance while you walk around, for example catching a cold, no longer happen. If you press any other button instead of the second A, the code is switched off again.

Confirmed: tried in the emulator with the same walk through the first town.

### Message test

Up twice, Select 3 times, Down 7 times, Right 3 times, then **A**.

You can show every text of the game by its number. Left and Right choose the digit, Up and Down change it, **A** shows the text, **B** leaves.

### Epilogue

B twice, Up 7 times, Select 5 times, Left 4 times, then **A**.

The game shows the closing scenes of its characters, one after another, beginning with one who is still looking for a job.

## Technical details

Mapper 118, 16x16K PRG, 16x8K CHR. NMI $E04E, RESET $E473, IRQ $E1BE.

Status: **read in the code; tried in MesenCE.**

Buttons: `$68` controller 1, `$69` controller 2. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 11 $9036 (runs at $B036), called at $802B: up to four pairs of (button, number of presses) are counted in `$77`-`$7E`. A ends the input.
- $905A compares them with the lists that the table at $9097 points to. Each entry is a list and a routine:

| List | Bytes | Routine | Effect |
|---|---|---|---|
| $B0AD | 04 08 10 03 02 03 20 01 | $B0D5 | sound test ($B36C) |
| $B0B5 | 20 08 02 06 40 03 04 09 | $B0E1 | message of the programmer ($B58E) |
| $B0BD | 80 05 40 03 04 02 10 03 | $B0ED | `$0793` = 1 |
| $B0C5 | 10 02 04 03 20 07 80 03 | $B106 | message test ($B13C) |
| $B0CD | 02 02 10 07 04 05 40 04 | $B112 | epilogue ($B69C) |

- Bank 15 $E99E: the routine that starts a meeting by chance (counter `$0792`, random number `$46`) returns at once while `$0793` is not 0. Bank 9 $B027 and $B34E also look at `$0793`.
- Bank 11 $95FA: in the message, Select, Up and Down must come in this order (`$B9` counts), then the text at $B67E is drawn.

### Seen in MesenCE

All five codes were typed on the title screen and gave the screens above. `$0793` = 01 after the third code and the second A.

Seen in MesenCE (31 December 2026): the third code was typed and a new game was started. The routine $E99E was called 882 times while walking and never counted a step (`$0792` = 0). Without the code the same walk gave a meeting after 23 counted steps ("I feel cold... have I caught a cold?").
