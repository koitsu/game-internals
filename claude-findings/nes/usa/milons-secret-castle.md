# Milon's Secret Castle (U)

Milon's Secret Castle (USA).nes

- MD5: 25d4aeb8637c98e22d101b8aa29c7810
- SHA1: 7eaed2c7971ee529a9f02a1de17e03fc40486a2b
- SHA256: 3b0d27b90dd9f5015cb1d379a158c26bcab2c61630ecee875db0cbae906c50e6

## Secrets

### Continue

1. After a game over, on the title screen, hold **Left** and press **Start**. Do it before the demo starts.
2. The game goes on with the items and doors you had.

It works only after you have beaten a boss and picked up the ball it leaves behind (one for each boss). Reset loses everything.

Confirmed: tried in the emulator. (The boss, its ball and the continue were tried in separate runs, with some values set by hand.)

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $819F, RESET $8000, IRQ $FFF9.

Status: **from code; the continue was run in MesenCE.**

Pad routine: in the NMI, $81D9. Both controllers are ORed into `$08` (Select and Start of controller 2 are left out).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Which item makes the continue work

Read by hand later. Object kind $0A (bank 0 $BE98) moves, shoots ($BF77) and takes its values from the stage number `$B4`. When it is finished, $BEC9 to $BED2 turns it into item kind 3, the one that raises `$B6`. Picking it up at bank 1 $D0E9 also sets the bit of this stage in `$B7`, and bank 0 $8882 tests that bit. So there is one for each stage. Object $0A is the boss; this was seen later (end of this file).

### Secret: continue

After game over, on the title screen, **hold Left and press Start**. The game goes on with the items and doors you already had.
**It works only if you had picked up at least one item of the kind counted in `$B6`.** Press it before the title starts its demo, because the demo clears that count ($97E8).

The code is at $8A02. It is looked at only if `$B6` is not 0 ($89FE) and if `$87`, the place you had reached, allows it:

- `$87` = 1 with `$8C` = 1, which is the starting point: the game starts over but keeps the items.
- `$87` from 9 to 14 or above 16: the same.
- Everything else: you go on from there.

`$B6` goes up by one at $D0E9, when an item with number 3 in `$6C` is picked up. It is the ball that a beaten boss leaves. Before the test I took `$B6` for a
game over flag; that was wrong.

Reset loses everything, because it clears RAM first.

Seen in MesenCE: with `$B6` = 1 and one item flag (`$079A`) set by hand, Left + Start keeps both. Start alone clears them, and so does
Left + Start when `$B6` is 0.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $857A | Start | begin |
| $91A9 | Start | pause |
| $98F4, $A285 | Up | doors |
| $9933 to $A53C, $AF1A | D-pad, A, B | play |

### Reset

No button is read there.

Seen in MesenCE (26 December 2026): the first door was made to lead to the second boss room ($8786 with `$B4` = 2, by a change of the program in memory). The object in the first slot was kind $0A (`$06C1`): a large brown monster that shoots. Its defeat was started by hand (`$060C` = 1). It exploded, $BEC9 ran, `$06C1` became 3 and a ball fell to the floor. Walking into it ran $D0E9 and `$B6` went from 0 to 1.
