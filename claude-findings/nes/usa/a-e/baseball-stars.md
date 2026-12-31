# Baseball Stars (U)

Baseball Stars (USA).nes

- MD5: 0f102f4dce163bfa2381b0ea201c3376
- SHA1: 290aa75dcdd8c7bde995107cca200cb03c314875
- SHA256: b4f8e66953cff6e8a5cab2e95f06c21a39bc9a280b641b15cb93238f0ed12bcb

## Secrets

### A team of star players, by a riddle

What you get: a new team that is far better than any other new team. Its first pitcher has 70 points; in a normal new team he has 33.

1. In the main menu choose **MAKE TEAM**. A screen asks for the strength of your team, with eight boxes.
2. Before anything else press **Down, Right, Left, Down, Down, Right** on the D-pad. One wrong move spoils it. You are now on the box with the **?**.
3. Press **A**. Instead of a team name the game asks **WHEN ISNT IT?**
4. Change the name into the answer: **WHEN** in the first line, **IT IS.** in the second line, with the point, and spaces after it. **Left/Right** choose a letter, **Up/Down** jump by five, **A** writes it. The arrow signs move without changing a letter, **SP** is a space.
5. Choose **END**. If the answer is right, the game asks for a name again (SHARKS TEAM 1). This is the real name of your team: change it or choose **END**.
6. Choose a logo and say **YES**.

Confirmed: tried in the emulator.

### A team of women, by another riddle

What you get: a new team whose players are women. They are not stronger than the players of a normal new team.

1. In the main menu choose **MAKE TEAM**.
2. On the screen with the eight boxes come to the box **VETERANS** exactly four times: press **Right, Down**, then **Up, Down** three times.
3. Press **A**. The game asks **WHAT IS A WREN?**
4. Write **A BIRD.** in the first line, with the point, and only spaces after it and in the whole second line. Choose **END**.
5. If the answer is right, the game asks for a name again (TURTLES TEAM 1). This is the real name of your team. Choose **END**, a logo and **YES**.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CFB3, RESET $CC69, IRQ $D026.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $D15C. new `$91`/`$92`, held `$8F`/`$90`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: two special teams, by a riddle

When you make a new team you first choose one of eight boxes with the D-pad, and get a suggested team name (BLASTERS, ROCKETS, BEARS, SCOUTS, STRIKERS, TURTLES, FALCONS, SHARKS).

**Special team 1**

1. On that screen, before anything else, move **Down, Right, Left, Down, Down, Right** ($9C38, table $9C5A). One wrong move spoils it.
   The suggested name changes to the question **WHEN / ISNT IT?** ($9978, text at $9A07 and $9A47).
2. The answer is the new name. Change it so that it reads exactly **WHEN** on the first line and **IT IS.** on the second (text at $9EF8), and finish.
   The new players get **6 in all six abilities** ($A491, table $93B8 + $40). A normal team type has mostly 2 and 3 with some 4, 5 and 7; the "balanced" team has 3 everywhere.

**Special team 2**

1. On the same screen, move so that you come to the **6th box exactly 4 times** ($9C24 counts in `$0499`). The suggested name changes to the question **WHAT IS / A WREN?**
2. The answer is again the new name: enter **A BIRD.** and finish ($9F31). The 18 players then get fixed values, all different, written at $A21A. I did not work out what these values stand for.

From code, not yet run.

Seen in MesenCE (26 December 2026), special team 1: the question WHEN ISNT IT? came, WHEN / IT IS. was accepted, and the box then showed SHARKS / TEAM 1 for the real name. The first pitcher (PIT-A1) of that team has 70 points of at most 78 and $80,000: stamina 15, speed 15, left curve 8, right curve 14, drop 5, prestige 13. The same pitcher of a normal new team (first box, BLASTERS) has 33 points and $16,000: 10, 13, 1, 3, 4, 2. On the name screen the letters end with , . + - ? SP (space), right arrow, left arrow, END. Special team 2 was not run.

Seen in MesenCE (26 December 2026): Special team 2: `$0499` went from 1 to 4 on VETERANS, the question WHAT IS A WREN? came and A BIRD. was accepted. Two of its pitchers were looked at. Both have the portrait of a woman (PIT-A1 of a normal new team has the portrait of a man): PIT-A1 has 31 points of at most 78 and $16,000, PIT-D1 21 points of at most 55 and $8,000. So the fixed values at $A21A most likely choose the portraits. The other 16 players were not looked at. The letter bar is A to Z, 0 to 9, four more signs ($ is one of them), then , . + - ? SP, right arrow, left arrow, END.
