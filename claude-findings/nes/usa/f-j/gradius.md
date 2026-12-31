# Gradius (U)

Gradius (USA).nes

- MD5: 7daa3b0ae39f19ebabcc129072c1ca72
- SHA1: 92645fe142861c3d3fda209bb906ad2b0e353988
- SHA256: 38c44e0e6f531a2779271f10cd4daa08ee2616c59c49d476b6f4e9dc482bf5f3

## Secrets

### Power-ups

1. During play press **Start** to pause.
2. Press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**.
3. Press **Start** to go on. You have one speed-up, missiles, two options and the shield. Double and laser are not included.

- It works once. Each time you destroy the big ship at the end of a stage, you can use it once more.
- After a wrong button start the code again.
- With two players, each player uses their own controller during their turn.

Confirmed: tried in the emulator. (For the second use, the big ship was called up and destroyed there by hand.)

### Continue

1. While GAME OVER is on the screen (only 2 seconds), press **Down, Up, B, A, B, A, B, A, B, A**.
2. The game goes on with three lives and a score of 0.

With two players, use the controller of the player whose game is over.

Confirmed: tried in the emulator.

### Self-test of the cartridge

1. Hold **A + B** while you switch the console on or press **Reset**.
2. The screen says KONAMI ONE and GRADIUS ONE. Then the game starts normally.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $806A, RESET $8010.

Status: **from code; all three secrets were run in MesenCE.**

Pad routine: $81BF. `$05`/`$06` new, `$07`/`$08` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: power-up code

**Pause with Start, press Up, Up, Down, Down, Left, Right, Left, Right, B, A, then Start to go on.**

You get one speed-up, missiles, two options and the shield ($9C5E). Double and laser are not included.

- $9AFF runs this only while paused, with the table at $9793: 08 08 04 04 02 01 02 01 40 80.
- A wrong button sends you back to the first step.
- It works once. `$3B` (one for each player) then goes below zero and blocks it. Destroying the big ship at the end of
  a stage (bank 0 $B914 to $B981, 10000 points) adds one more use.
- With two players, the player whose turn it is enters it on their own controller.

Seen in MesenCE: the ship gets the two options, the missiles and the shield. A second try in the next pause does nothing (`$3B` = $FF). Destroying the ship raises `$3B` to 0, and then the
code works again. For this test I called up the ship and broke its core by changing memory.

### Secret 2: continue

**While GAME OVER is on the screen (120 frames, 2 seconds) press Down, Up, B, A, B, A, B, A, B, A.**

You go on with three lives and the score at 0 ($971B). The code is at $975B, table $9789: 04 08 40 80 40 80 40 80 40 80.
With two players, use the controller of the player whose game is over.

Seen in MesenCE: the game goes on with three lives. Without the code the title comes back. I set the lives to 0 by hand.

### Secret 3: ROM self-test

**Hold A + B while the console is switched on or Reset is pressed.**

$8513 then adds up the program ROM and the graphics ROM, compares both sums with those at $85D9 and shows a result for
each. After that the game starts normally.

Seen in MesenCE: the screen says KONAMI ONE and GRADIUS ONE.

### Other checks

| Where | What it does |
|---|---|
| $821A | Title: Select chooses one or two players, Start begins |
| $9B1B | Start pauses |
| $9C79 | Demo: Select or Start ends it |
| $A01F-$A102 | Flying, shooting, taking a power-up |

### Reset

RESET keeps page 7 (high score) if `$07F0`-`$07FF` hold $F0-$FF. Apart from the self-test there is no button check and no Reset
counter.
