# Ms. Pac-Man (Tengen)

Ms. Pac-Man (USA) (Tengen) (Unl).nes

- MD5: b51d7226249e9ee3b42ea28b3df754b0
- SHA1: 394b4b310657acf1709be135a97894f295a9bc79
- SHA256: 4a0246a39d6f799c28c3aec8a7865a38c1c45090d06b4bdd633ef9069ea944e6

## Secrets

### Higher starting levels and level skip

Enter this **while the game is paused** (press **Start**), on the controller of the player whose turn it is. It has three parts:

1. **A, A, A, B, B, B, Up, Down, Left, Right**
2. **A, B, A, B, A, B, Up, Down, Left, Right**
3. **B, A, B, A, A, A, Up, Down, Left, Right**

| You enter | You get |
|---|---|
| part 1 | starting levels up to **30** on the options screen, instead of 7 |
| all three parts | starting levels up to **99**, and **Select** during play goes to the next level |

- After a wrong button start again from part 1. You may spread the code over several pauses.
- If you want only part 1, press no A, B or direction in a pause afterwards, or it is lost.
- After all three parts do not press **Down** in a pause any more. It switches off the level skip and the 99 levels.

Confirmed: tried in the emulator.

### Reversed controls

1. Pause the game.
2. Hold **B + Select**. Up and Down change places, and so do Left and Right.
3. **A + Select** in a pause makes it normal again.

It works for each controller separately.

Confirmed: tried in the emulator.

### Back to the title

1. Press **A + B + Select + Start** together on controller 1. The game ends and the title comes back.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $FB86, RESET $FEE0, IRQ $FBE1.

Status: **from code; the pause codes and the way back to the title were run in MesenCE.**

Pad routine: $A10A. `$A1` / `$A2` controllers 1 and 2 held, `$A5` / `$A6` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: higher starting levels and level skip

During a game press **Start to pause**. The sequence is entered **while the game is paused**, on the controller of the player whose turn it is. It has three parts of ten presses:

1. **A, A, A, B, B, B, Up, Down, Left, Right**
2. **A, B, A, B, A, B, Up, Down, Left, Right**
3. **B, A, B, A, A, A, Up, Down, Left, Right**

| Entered | Effect |
|---|---|
| part 1 | the options screen offers starting levels up to **30** instead of 7 |
| all three parts | starting levels up to **99**, and **Select during play skips to the next level** |

- A wrong press of A, B or a direction starts the sequence over. Start and Select are ignored, so it can be spread over several pauses. Presses while the game is running do not count.
- After part 1, do not press any more of these buttons while paused, or the count goes back to 0. The higher limit is worked out when the options
  screen opens.
- After all three parts the count no longer goes back to 0. But the comparison runs one step past its list: **pressing Down once more** then moves the count on, and the level
  skip and the limit of 99 are lost. The limit of 30 stays.

How it works: $8784 compares each new press with the list at $8766 and counts the matches in `$0121`. The options screen looks at the count at $F65C ($0A or more: 30, exactly $1E: 99),
and the play loop at $81BA (exactly $1E: Select ends the level).

Seen in MesenCE: part 1 lets the starting level go up to 30, all three parts up to 99. Without the code it goes from 7 back to 1. After all three parts Select ends the level at once.
One more press of Down moves the count to $1F, and Select then does nothing.

### Secret: reversed controls

While the game is paused:

- **B + Select** held: the directions are reversed. Up and Down change places, and so do Left and Right ($A136), as if the controller were held upside down.
- **A + Select** held: back to normal.

This works for each controller separately ($87A3, switches `$04F7` and `$04F8`).

Seen in MesenCE: with the switch on, Left goes right and Right goes left. Up + Right goes down, and Down + Left goes up.

### Secret: back to the title

**A + B + Select + Start** on controller 1 ends the game and goes back to the title at any time ($A229).

Seen in MesenCE: it works from a running game.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $F645, $F5D0 | Start | leave the title and demo |
| $F6B2 to $F833 | D-pad, A, B, Select, Start | options |
| $8499 | Start | pause |

### Reset

No button is read there.
