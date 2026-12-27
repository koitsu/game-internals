# Mappy-Land (U)

Mappy-Land (USA).nes

- MD5: 7bc2bbbbc17fe4ddb3abfcf9dfece7c1
- SHA1: 3706dc076ebc81aa6926dc12185cc7dbefff798c
- SHA256: 9f94282f008bb443f0d77e29bec33334722ae6146ad60a1f09f787330550500a

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A check for **A + B** on controller 2 at the start of a game is left over, but it changes nothing.

## Technical details

Mapper 4, 8x16K PRG, 4x8K CHR. NMI through RAM ($062D), RESET $FFC0, IRQ $F064.

Status: **from code, not yet run.**

Pad routine: bank 6 $A69D. `$43` controller 1, `$44` controller 2, `$41` both together, `$42` / `$46` the values from the time before.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no working secret codes found

There is one hidden check, but it no longer does anything.

### Leftover: A + B on controller 2 when a game starts

When a new game starts, bank 6 $A0A1 looks for **A + B held on controller 2**. Both branches then store the same number, 2, in the lives
counter (`$50`):

| Held? | Code | Lives |
|---|---|---|
| yes | $A0A9 `lda #$02` | 2 |
| no | $A0AD `lda #$02` | 2 |

It was most likely a test code for extra lives, with the number put back to normal before release. Changing the byte at $A0AA would revive it.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $F919 to $F9FD | Start, Select | title menu |
| $EE85 to $EFB4 | D-pad | choose a line, the stage and the round on the menu screens |
| bank 6 $AA74 | Start | pause; during the demo, back to the title |
| bank 6 $B153 to $BAF5 | D-pad, A, B | play |

### Reset

The reset code looks for $51 $52 at `$0310` (bank 6 $A015). If they are there, the high score and the last stage reached are kept. Resets are not counted and
no button is read.
