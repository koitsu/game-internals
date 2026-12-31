# Goonies, The (J)

Goonies (Japan).nes

- MD5: 1d49ed7fe21a6b42e07e58d710356509
- SHA1: e0c48b7bdb174467561a74ac69fea55af7b2ca28
- SHA256: c6ff0322bdc5c0b0fe75ad468eded052465baa3a03309be5536fe89770bb05d6

## Secrets

### Continue after Game Over

You go on in the same room with new lives. Your score goes back to 0.

1. After you lose the last life, wait for the game-over screen.
2. Hold **Up + A** and press **Start**.

**Start** alone begins a new game, and **Select** goes back to the title.

Confirmed: tried in the emulator.

### Hidden bonus objects

Invisible spots are spread over the stages. Something appears there only if you touch the spot **while you hold the right buttons**. The buttons depend on the stage, and on how often you have finished the game:

| Stage | First time (and 3rd, 5th ...) | Second time (and 4th, 6th ...) |
|---|---|---|
| 1 | **B** | **B + Down** |
| 2 | **Down** | **Down + Left** |
| 3 | **Right** | **Down + Right** |
| 4 | **Up** | **Up + Right** |
| 5 | **B + Down** | **B + Down + Left** |
| 6 | **Left** | **Up + Left** |
| 7 | **B**, and only with a certain item | the same |
| 8 | **Down** | **Down + Left** |
| 9 | **B** | **B + Right** |

You get one of these: a diamond (500 points), a bag (200 points) or a figure that flies across the screen (1000 points). Each spot works once.

**The first spot** is in the first room: go to the middle floor, to the far left, below the skull door, and hold **B**. You get the diamond.

In stage 7 you need the item that lets you shoot with **B**, with at least one shot left (from the code). Where the other spots are is not known. The [disk version](goonies-fds.md) has the same secrets.

Confirmed for the first spot: tried in the emulator. The other stages come from reading the game's code.

## Technical details

Mapper 87, 2x16K PRG, 2x8K CHR. NMI $808F, RESET $8011, IRQ $8114.

Status: **from code; the continue and the first hidden spot were run in MesenCE.**

Pad routine: $837D. `$05` new, `$07` held; both controllers are joined together.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: continue

After the last life is lost, while the game-over screen is shown, hold **Up + A** and press **Start** ($82CC).

The game goes on with a score of 0 and fresh lives. Start alone begins a new game, Select goes back to the title.

Seen in MesenCE: with the code the game goes on in the same room (`$80`), with 2 spare lives and a score of 0. Start alone goes back to the
first room. For the test I set the lives, the timer and the room number by hand.

### Secret 2: hidden objects need a held button

Invisible spots are spread over the stages. Something appears there only if the player touches the spot **while holding the right buttons**. The buttons depend on the stage and on how often the game has been finished ($D01F, tables $D082 and $D08C):

| Stage number (`$A3`) | 1st, 3rd ... round | 2nd, 4th ... round |
|---|---|---|
| 1 | B | B + Down |
| 2 | Down | Down + Left |
| 3 | Right | Down + Right |
| 4 | Up | Up + Right |
| 5 | B + Down | B + Down + Left |
| 6 | Left | Up + Left |
| 7 | B, and only with the item counted in `$05F2` | same |
| 8 | Down | Down + Left |
| 9 | B | B + Right |

Other buttons held at the same time do not matter. Each spot works once. The game counts `$A3` up from 1 in the order you play the stages, and after stage 9 the
next round begins ($8337).

What appears depends on the kind of spot ($B6E2):

| Kind (type number) | What you get |
|---|---|
| 00-07 | a diamond, 500 points |
| 08-0F | a bag, 200 points |
| 10-17 | a figure that flies across the screen, 1000 points |

**The first one is in the first room:** on the middle floor at the far left, below the skull door. Hold B there for the diamond.

Seen in MesenCE, with the player moved there by hand: with B held the diamond appears and the score goes up by 500; without B nothing happens. For the other two
kinds I changed the type of that spot in the emulator's memory. I did not list where the other spots are.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $83B3 | Start, Select | title |
| $99EC | Start | pause |
| $9967 | Start, Select | leave the demo |

### Reset

No button is read there. RAM is checked for old values only to keep the high score.
