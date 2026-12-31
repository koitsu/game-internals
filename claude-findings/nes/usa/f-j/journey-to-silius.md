# Journey to Silius (U)

Journey to Silius (USA).nes

- MD5: 03779fc352a51b1594445e587f99afae
- SHA1: 90b34471e1cf8547060e926ed6e56a704769c23f
- SHA256: 12f5c5e413a2aa5bff75b5077e4477497d7e49aa432560c2e8c3fd3cc71910cc

## Secrets

### Sound test and up to 9 continues

1. When the title picture is complete, press **B exactly 33 times**.
2. Press **Start**. A hidden menu opens. **Select** goes to the next line:

| Line | What it does |
|---|---|
| SOUND | **A** and **B** change the number (0 to 7), **Start** plays it |
| CONTINUE | **A** and **B** change the number of continues (0 to 9; normally 3) |
| EXIT | **Start** goes back to the title |

3. Leave with EXIT and start the game. Your number of continues is kept.

If you press B too often, press any other button and count again from the beginning.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C151, RESET $FFF3.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $C7F2. `$0162`/`$0164` held; new buttons are worked out by $C86E and $C878.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test and number of continues

**On the title screen press B exactly 33 times, then Start.**

$B3F9 (bank 1) counts the presses in `$0301`. Start compares the count with $21 ($B40B). If it matches, a hidden menu opens
instead of the game.

- Any other button sets the count back to 0.
- 34 presses or more do not work. Press another button and start again.
- Presses only count once the title picture is complete.

The menu ($B449) has three lines. **Select** moves to the next line.

| Line | What it does |
|---|---|
| SOUND | A / B: number up / down (0-7). Start plays it |
| CONTINUE | A / B: number of continues up / down (0-9). The game normally gives 3 |
| EXIT | Start goes back to the title screen |

The number of continues is kept (`$BD`) when you go back and start the game. The names of the lines were read from the
text at bank 1 $B8E0.

Seen in MesenCE: 33 presses open the menu with SOUND, CONTINUE and EXIT. I set CONTINUE to 5, left with EXIT, started the game, and `$BD` was still 5.
With 34 presses the normal game starts.

### Other checks

| Where | What it does |
|---|---|
| $C1E2 | Start opens the weapon screen |
| $C30E | Select on either controller pauses |
| $DB18, $DBBD | Continue screen |

### Reset

No signature, no button check, no Reset counter.
