# Racer Mini Yonku - Japan Cup (J)

Racer Mini Yonku - Japan Cup (Japan).nes

- MD5: 3f14d67f5ff085afda543fe323ce0623
- SHA1: 7f0b0ef1a281fed30fafe4f526afb7c24f05cd23
- SHA256: 21013722cab63145aadaf9dab913713f6f22a272e9a8c81cea9372cf0c9fff23

## Secrets

### Hidden race modes for several players

1. When the opening races are running press **Start**. The title comes.
2. Within a few seconds press one of these. The last button starts the mode:
   - **A, Up, Left, B, Down, Right, Start**
   - **Left, Down, A, Right, Up, B, Start**
3. The game asks (in Japanese) how many people want to race. **A** goes on.
4. You choose players and computer players. The first code gives 4 racers in the first list. The second code offers more lines in one menu.

One wrong button ends the attempt.

Confirmed: tried in the emulator.

## Technical details

Mapper 25, 8x16K PRG, 16x8K CHR. NMI $FC4A, RESET $FC0B, IRQ $FCEA.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FEE1. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: two title codes

On the title screen press one of these; the last button is Start (bank 7 $F45E, table $F498):

| Buttons | `$F0` |
|---|---|
| A, Up, Left, B, Down, Right, Start | 2 |
| Left, Down, A, Right, Up, B, Start | 0 |

Normally `$F0` is 1. With either code the game starts with `$66` = 3 and `$5E` = 2 instead of 0 and 0 ($C6CB), and `$F0` is copied to `$64`.
From code only I cannot say what the player notices; it may be a later start in the game.

One wrong button starts the code over.

Tried in MesenCE (26 December 2026) without success: both codes on the title screen left `$F0` at 0, and the next Start began a normal game. When they have to be entered is not known.

### Read again

The code is read at $F41E in title state `$19` only when the title is completely shown; in the states before, Start or Select skip the picture. New presses `$F5`, progress `$D9`/`$DA`. A wrong press sets `$F0` = 1 (the normal value); before the first press `$F0` is 0. In the earlier try `$F0` stayed 0, so no press had reached this routine: it was too early.

$C6CB: an even `$F0` gives `$66` = 3 and `$5E` = 2; $C720 copies `$F0` to `$64`. The mode `$5E` = 2 has the menu at bank 2 $B8E0-$B97E: cursor `$87`, 4 lines for `$F0` = 2, 6 lines for `$F0` = 0.

To test: after a code with Start as its last button: `$66` = 3, `$5E` = 2, `$64` = 2 (first code) or 0 (second code).

Seen in MesenCE (26 December 2026): both codes 100 frames after the Start that brought the title: `$66` = 3, `$5E` = 2, `$64` = 2 or 0. The question "how many play the play race?" came, then four racers (1P, C2P, C3P, C4P) and the questions whether to change the player and the car. The race itself was not started, and no difference between the two codes was seen up to there.
