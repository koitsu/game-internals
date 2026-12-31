# Ninja Gaiden II - The Dark Sword of Chaos (U)

Ninja Gaiden II - The Dark Sword of Chaos (USA).nes

- MD5: ed8de08e511d6f6a95e1cf58a57daab2
- SHA1: 269478947a5bc518551ab5d7b4687653006e243c
- SHA256: 9b7ebd1d6fd2a162a3f73eb2ddee5920e7eaa20343bcf9dd5cedee7687d935a0

## Secrets

### Three sound tests

1. On the title screen hold **A + B + Select + Up + Left**, and nothing else.
2. Press **Start**.

Which sound test you get depends on how often the title screen has gone back to the opening because you did nothing:

| Title screen ran out | What you get |
|---|---|
| never | a small Ryu and 29 pieces of music |
| once | a small Irene and the same music |
| two or three times | NINJA GAIDEN II MUSICRUISE: sounds 0 to 88, with names |

In all of them **Right** and **Left** choose, **B** plays and **Start** goes back to the title. In the first two **A** stops the music; in the third it probably fades it out.

Confirmed: tried in the emulator. (For the second and third, the number of times was set there by hand.)

### Leftover

A stage select of the developers is still in the game, but it cannot be reached.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $D4F3, RESET $FB62, IRQ $D277.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $C941, called in the NMI at $D5F5. `$12` held, `$13` new. Controller 2 is not read.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: three sound tests

On the title screen hold **A + B + Select + Up + Left**, then press **Start**. Nothing else may be held. Which one comes depends on how many times the title screen has
already timed out and gone back to the opening:

| Title timed out | What comes |
|---|---|
| never | hidden scene $10, which ends in a sound test for 29 pieces |
| once | hidden scene $11, with the same sound test |
| twice or three times | a different sound test, numbers 0 to 88, with a display of the four sound channels |

After that it starts from the top again. Skipping the opening with Start does not matter; only the title screen running out counts.

**Scenes $10 and $11** (bank 2 $B03D):

| Button | Effect |
|---|---|
| Right, Left | next or previous piece |
| B | play it |
| A | stop |
| Start | back to the title |

**The third one** ($DEBF):

| Button | Effect |
|---|---|
| Right or Up, Left or Down | next or previous number |
| B | play it |
| A | sends sound command 3, probably a fade-out |
| Start | back to the title |

How it works: $D732 compares the held buttons with $FA. The number of time-outs is in `$E0`, and its two lowest bits choose the scene. No other code selects scenes $10 and $11.

Seen in MesenCE: the first test shows a small Ryu, NINJA II and MUSIC-00. The second shows a small Irene instead. The third is headed
NINJA GAIDEN II MUSICRUISE, with names of the pieces such as CHAOSIUM SWORD. For the second and third I set the time-out counter `$E0` by hand.

### Leftover: stage select

$DC37 is a screen where A + Right and A + Left change a number and Start stores it as the current stage (`$7E`). **Nothing calls it**, so it cannot be reached.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $D738, $D792 | Start | begin, skip the opening |
| bank 2 $A196 | Start | skip a scene |
| $C8E1 | Start | continue after game over |
| $E248 | Start | pause |
| $C086 to $C1D3, $D803 to $D9E8 | D-pad, A, B | play |

### Reset

No button is read there. RAM is cleared.
