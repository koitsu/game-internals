# Megaman VI (U)

Mega Man 6 (USA).nes

- MD5: 7a3fbab64ed19a5d5e08c38654af37aa
- SHA1: 9eedad7d8cb76c20d16aaf59959ac6a7bb2b3424
- SHA256: 6791433fd1c639d3f281522d7ab7d1e80bd01f1cdf99bad42cdf9d25b730f6d8

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A menu of the developers (pictures and colours) is still in the game, but nothing opens it.

## Technical details

Mapper 4, 32x16K PRG, CHR RAM. NMI $C000, RESET $FF70, IRQ $C14C.

Status: **from code, not yet run.**

Pad routine: $C711. `$40` / `$41` controllers 1 and 2 held, `$42` / `$43` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no working secret codes found

A developer menu is still in the ROM, but nothing opens it.

### Leftover: developer menu

It is in 16K bank 20, written to run at $A000. Nothing in the game calls $A000 or $A005 there: the only jump to $A000 is the menu's own exit.

- $A005: first screen with two choices, picked with Left or Right and A. B leaves.
- $A064: a viewer with six lines of numbers for animations, background and palettes. Up and Down choose the line, A and B enter it and change values,
  Start restarts the current animation, Select resets the console.
- $A2FA: a palette editor, meant to open with **B on controller 2** during play. The D-pad chooses and changes colours, A picks one, Start returns to the game. This
  routine is not called either, and it is the only code that reads controller 2.

### Passwords

Checked at $F3CC. The entered dots are compared as a whole with a layout table and give the beaten bosses and items. No pattern is singled out.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $CEB9 | Start, A, Up, Down | title menu |
| $F13A, $F2FA, $F391 | D-pad, A, Start | stage select and password |
| bank 28 $80CE to $924D | all | play |
| bank 28 $9397 to $9521 | D-pad, A, Start | weapon menu |
| $C73F | any | end the demo |

### Reset

No button is read there.
