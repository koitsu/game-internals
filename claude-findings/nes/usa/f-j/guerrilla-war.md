# Guerrilla War (U)

Guerrilla War (USA).nes

- MD5: 7ae22c37e75a529d26c25874b51642a2
- SHA1: e9bd81efa98d6dfe81e8529120fbf1a4e84af069
- SHA256: d42032b8fa954a22346c11439831eefe0c0ea1a1cb6fa4dd4029cef9878395af

## Secrets

### Choose the area and the difficulty

1. On the screen ONE PLAYER MODE / TWO PLAYERS MODE hold **A** or **B** and press **Start** on controller 1.
2. The screen COMMAND SELECTION opens:
   - **Up**, **Down** or **Select**: choose the line
   - **A** and **B**: change the area (1 to 9) or the level (EASY, NORMAL, HARD)
   - **Start**: begin

Confirmed: tried in the emulator.

### Join in, or come back after your last life

1. Hold **A + B**, and nothing else, on the controller of the player who is out.
2. The player appears next to the other one with new lives and a score of 0.

The other player must be alive and on the field. No limit on how often was found. It also lets a second player join a game for one player.

Confirmed: tried in the emulator. (For coming back, player 1 was put out of the game by hand.)

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C80D, RESET $C000, IRQ $C86B.

Status: **from code; the area and level select joining during play and coming back after the last life were run in MesenCE.**

Pad routine: bank 7 $F6CD. `$0C`/`$0D` held, `$14`/`$15` new, `$16`/`$17` new with auto-fire.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: choose the start area and the difficulty

**On the screen with ONE PLAYER MODE / TWO PLAYERS MODE hold A or B and press Start** (controller 1).

A second screen, COMMAND SELECTION, appears: START FROM 1ST AREA and EASY LEVEL.

- Up/Down/Select choose the line, A and B change the value, Start begins.
- Areas 1 to 9 and the levels EASY, NORMAL and HARD can be chosen.
- Code: bank 5 $A098. Start is pressed; if A or B is held it goes to $A0AC instead of starting the game.

Seen in MesenCE: one press of A changes 1ST AREA to 9TH AREA, and one changes EASY to HARD. The game begins in area 9.

### Secret 2: join or come back during play

**When a player is out of the game, hold A + B together (nothing else) on that player's controller.**

The player appears next to the other one with new lives (`$28`=5) and a score of 0. Bank 7 $CEB0, called for every player whose
state is 0, so it also lets a second player join a one-player game. The other player has to be alive and on the
field, and it does not work in the demo. The code has no limit on how often.

Seen in MesenCE: A + B on controller 2 brings the second player into a one-player game.
In a two-player game, player 1 was put out by hand (`$28` and `$0540` set to 0). With A + B he stands next to player 2 again with new lives; without it he stays away.

### Other checks

| Where | What it does |
|---|---|
| Bank 7 $C74E | Start pauses |
| Bank 7 $C32A | Continue question after the last life |
| Bank 5 $8288 | Any button skips the story pages |
| Bank 7 $C980 | Compares both pads with A+B+Up during the demo, but the branch goes to the next instruction either way. A leftover without effect |
| Bank 7 $F769 | Reads the Famicom microphone bit into `$18` |

### Reset

RESET compares three bytes at `$019B` to decide whether to keep the high score. No button check, no Reset counter.
