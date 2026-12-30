# Pipe Dream (U)

Pipe Dream (USA).nes

- MD5: 323415a267789af39c244878e4f5a898
- SHA1: d021411612b1c3dbd59a7e02416fc5d519a89674
- SHA256: ceabbfe6bec2db032d376bdf081c9daa176181fefa7ca8f3fdd1820e1be79f2c

## Secrets

### Pass every level, and stop the flooz

1. During play press **Start** to pause, and **keep holding Start**.
2. Still holding it, press **A, B, B, A**.
3. Let go of everything. Press any button to go on.

Now:

- You always go on to the next level, even if your pipe was too short. (Not in the third game type.)
- **B** stops the flooz. Lay pipe for as long as you like.
- **Select** starts it again, at the fast speed.

It stays on for the next levels, and even after Reset, until you switch off. If you let go of Start too early, try again in the next pause.

Confirmed: tried in the emulator. (The exception for the third game type comes from reading the game's code.)

### Give up the game

1. Press **A + B + Select** together.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8FEA, RESET $8000, IRQ $912B.

Status: **from code; the pause code was run in MesenCE.**

Pad routine: $916F, reads until two reads agree. Pad 1 `$0E`, pad 2 `$0F`, current `$10`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: pass every level, and stop the flooz

During play, press Start to pause and **keep holding Start**. While it is held, press **A, B, B, A**. Then let
go of everything and press any button to continue.

The pause screen only listens for the code while something is still held, so letting go of Start ends the
chance until the next pause.

```
CC77  ldx #$00
CC79  lda $10 / beq $CC95  ; nothing held: code is over
CC7D  and $CCE5,x          ; 80 40 40 80
CC80  beq $CC79
CC82  ...                  ; wait for that button to be let go
CC89  inx / cpx #$04 / bcc $CC79
CC8E  lda #$01 / sta $06B9
```

What `$06B9` does:

- **You always go on to the next level**, even when the pipe was too short (`$E120`).
- **B stops the flooz** (`$C460` sets `$06B9` to $FF, and `$E063` then skips the flow). Lay pipe for as long
  as you like.
- **Select** starts it again, at the fast speed.

It stays on for the following levels. The third game type does not get the free pass, because `$E119` checks for it
first. The flag is only cleared on a cold start ($C02B), so it survives the Reset button.

Seen in MesenCE: after the code, B stopped the flooz: it had not started 25 seconds later, when a game without the code was already over. Select started it. With no pipe laid,
level 1-2 followed; without the code level 1-1 has to be played again. The code also survives Reset: B still stopped the flooz in the next game.

### Other checks

| Where | What |
|---|---|
| $C3FE | A+B+Select together gives up the game |
| $C480 | Select makes the flooz run fast |
| $83CB (bank 0) | menu; the starting level is chosen openly |
| $CE8A | name entry for the high scores; no name is special |

### Reset

`$0492`-`$0494` = 0E 5C D5 marks a warm start: the high scores are kept and the copyright screen is skipped.
No Reset counter.

Seen in MesenCE (26 December 2026): the buttons end the game and the high score list appears.
