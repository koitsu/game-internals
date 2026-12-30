# B-Wings (J)

B-Wings (Japan).nes

- MD5: 75bed5e623febf824bb3b26e1310cb63
- SHA1: 249e145b777fe8a629c8be9fc01ee72462fa9b9e
- SHA256: 0b53887825a148bd8cb50c3e08117cff10f66616dcc0bebf98493b1bc629d125

## Secrets

### Stage select and 7 wing changes

1. Go to the title screen with the menu 1 PLAYER / 2 PLAYER / CONTINUE. Use controller 1.
2. Hold **Up** and press **A**.
3. Hold **Right** and press **A**.
4. Hold **Down** and press **A**.
5. Hold **Left** and press **A**.
6. Now choose what you get:
   - Hold **Right** and press **B**: stage select.
   - Hold **Down** and press **B**: 7 wing changes.
   - Hold **Left** and press **B**: both.

A sound plays when it worked. Hold no other buttons when you press A or B. After a wrong A or B, start again from step 2.

**Choosing the stage:** the stage number stands on the title screen in place of CONTINUE. Change it with **Up** and **Down** (1 to 30). Then choose that line with **Select** and press **Start**. The two PLAYER lines start at stage 1 as usual.

**Changing the wing:** pause with **Start**, press **Select** until the wing you want is shown, and press **Start**. You can do this 7 times.

Both stay on until you press Reset or switch off.

Confirmed: tried in the emulator.

## Technical details

Mapper 185, PRG 32K at $8000, CHR 8K. NMI $81C6, RESET $8000, IRQ $81FB.

Status: **from code; the title screen code was run in MesenCE.**

### Pad routine

`$80DF`, in NMI. Held `$13` (pad 1), `$14` (pad 2).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$D1` = new presses (Select/Start always from pad 1, the rest from the current player `$D8`).
`$D2` = inverse of the held buttons.

### Secret: title-screen code (`$B5C5`-`$B627`)

On the title screen with the 1 PLAYER / 2 PLAYER / CONTINUE menu, controller 1.

**Step 1.** Hold each direction and press A, in this order (clockwise from Up):

**Up+A, Right+A, Down+A, Left+A**

**Step 2.** Then hold one direction and press B to choose what you get:

| Press | Effect | Flag |
|---|---|---|
| **Right+B** | stage select | `$0558` |
| **Down+B** | start with 7 wing changes | `$0559` |
| **Left+B** | both | both |

How it is read:

```
B5C5  ldy $055A / beq $B5EC    ; steps left, starts at 4
B5CA  lda $D1 / and #$C0       ; only a new A or B press is tested
B5D0  lda $D2 / cmp $B5E7,y    ; must equal the stored step exactly
B5D7  dec $055A                ; right: next step
B5DD  lda #4 / sta $055A       ; wrong: start again
```

`$B5E8` = 7D 7B 7E 77, used from the last to the first. Inverted that is 88, 81, 84, 82.
The final step compares with BE (Right+B), BB (Down+B) and BD (Left+B).

- No other button may be held at the moment A or B is pressed.
- A wrong A or B press resets the sequence. Pressing directions alone does no harm.
- A sound plays when a step 2 choice is accepted.
- The title waits about 1024 frames without a correct or wrong step before it moves on, and
  restarts the count each time.

#### Using the stage select

Up/Down (`$B566`) change the stage, 1-30, shown on screen. **Then choose CONTINUE with Select and
press Start.** The two PLAYER GAME entries set the stage back to 1 (`$B541`); CONTINUE does not.

Once the stage select is on, the title no longer reads the code (`$B561`). To have both, use
Left+B, or do Down+B first.

#### Using the wing changes

`$0541` counts them. **Pause with Start, press Select to step through the wings (11 choices,
`$CF` = 0-10), then press Start** to take the one shown. Each change uses one. Normally the count
starts at 0 and rises only from a pickup (`$A2DD`).

Both flags last until Reset or power off.

Seen in MesenCE: after Right+B the word CONTINUE is replaced by the stage number. Three presses of Up show STAGE 28, and the game begins there.
After Down+B `$0541` is 7, and 6 after one change on the pause screen. Left+B sets both flags.

### Other button checks

| Where | Buttons | Purpose |
|---|---|---|
| $B4D1, $B531 | Start/Select | opening, title menu |
| $B130-$B1CD | Up/Down, A | choose the wing before a stage |
| $B358-$B37D | Start/Select | pause |
| $AE3B | A/B/Select/Start | skip the end screen |
| $8505, $86E2, $86EF, $972A, $9FA6 | directions, A, B | play |

CONTINUE itself is a normal menu entry and needs no code.

### Reset

Clears pages 0, 5 and 6. `$04E0`=$25 marks a warm start and keeps the high score. No press
counter, no Reset trick.
