# Zombie Nation (U)

Zombie Nation (USA).nes

- MD5: 86b97f846b1eed035aeef669d00b8728
- SHA1: ea63840b39029b57e249be2a83624d0b9dc94ea7
- SHA256: c75280da6bbbffd0674bf20b4569841e29cc653bbd4d7e4fc04a5431c222e577

## Secrets

### Refill your health

1. Press **Start** to pause.
2. Press **Up, Up, Down, Down, Left, Right, Left, Right**.
3. Press **Start** again. Your health is full.

You have one use at the start, and one more for every stage or boss part you clear. Do not try it when you have none left: then you also lose the next one.

Confirmed: tried in the emulator.

### Invincibility: press Reset 77 times

1. Switch the console on. Then press **Reset exactly 77 times**.
2. Start a game and use the code above in a pause.
3. Your health is now refilled all the time, for the rest of this game.

Confirmed: tried in the emulator.

### Choose the round: press Reset 25 times

1. Switch the console on. Then press **Reset exactly 25 times**.
2. On the title screen, while its music plays, press **Up, Up, Down, Down, Left, Right, Left, Right**.
3. Press **Start**. The menu SPECIAL ROUND SELECT opens.
4. **Up** and **Down** choose a line (round 1 to 8, boss 1 to 4, edit mode, ending), **Left** and **Right** the number. **Start** goes there.

The game sometimes misreads a button. So it is a good idea to enter the code twice before you press Start. Do not press Reset again, because that changes the count.

In edit mode the **D-pad** moves the view. If you hold **A + B** while you start edit mode, you see the pictures of the game; only Reset leaves that.

Confirmed: tried in the emulator.

### Sound test

1. Hold exactly **A + B + Up** on controller 1 while you switch the console on or press **Reset**, until the sound test opens.
2. **Left** and **Right** change the column, **Up** and **Down** the number.
3. **B** plays the first column, **A** the second. **Start** leaves.

Confirmed in the emulator: it opens and shows the names of the pieces.

### Self-test of the cartridge

1. Hold **A + B + Up + Left** on **controller 2** while you switch the console on or press **Reset**.
2. The screen CHECK SUMS appears. Any button on controller 1 leaves it.

It changes nothing in the game.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8 x 16K PRG, bank 7 fixed at $C000. Status: **from code; all five secrets were run in MesenCE.**

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$BE/$BF` = held P1/P2, `$C0/$C1` = newly pressed P1/P2.

### The two building blocks

**Reset counter.** $F9F3 does `inc $010F`, then $F3BF compares $0100-$010E with a 15-byte
signature at $F3DD. RESET ($FD2A) leaves $0100-$011F alone, so the counter survives Reset.
At power-on the signature is missing and the counter becomes 0. So `$010F` = number of
Resets since power-on.

**Button code.** $FAA1 stores P1's new presses in $05D0-$05D7 (newest first) and compares
them with the table at $FACC. In the order entered:

> **Up Up Down Down Left Right Left Right**

A match sets `$D3` = $FF. It is checked on the title screen ($E8E2) and while paused
($FA97). $FAC4 clears it (new game, before the title, after use).

### Secrets

1. **Health refill.** Pause, enter the code, unpause. $ED88 sets health `$17` to $7F (full).
   - Uses are counted in `$053D`: 1 at the start of a game ($EA91), +1 for each stage or boss
     section cleared ($EDC4).
   - Trying it with none left does nothing and leaves the counter at $FF, so the next one
     earned is lost.
   - Seen in MesenCE: the first use fills the health, the second does nothing.

2. **Invincibility.** Press Reset exactly **77** times ($4D) after power-on, start a game,
   then enter the pause code. $ED8C then skips both the use count and the clearing of `$D3`,
   so health is refilled every frame for the rest of that game.
   - Seen in MesenCE: with 77 Resets the health went back to full each time I lowered it, and the use counter did not change.
     With 76 and 78 Resets the code worked once only, and the player died soon after.

3. **Hidden "special round select" menu.** Press Reset exactly **25** times ($19) after
   power-on, enter the code on the title screen while its music is playing, then press Start.
   $E95E-$E969 sets `$0539`, and $EA13 opens the menu at bank 6 $9D1F.
   - Lines: round 1-8, boss 1-4, edit mode, ending. Up/Down picks the line, Left/Right the
     number, Start goes.
   - Edit mode ($EF31): the D-pad moves the view freely.
   - With edit mode selected, holding A+B while pressing Start ($9DBB) opens a tile viewer
     (Up/Down change the tile bank). It has no exit; press Reset.
   - Seen in MesenCE: the menu is headed SPECIAL ROUND SELECT. Round 3, boss 2, edit mode and ending all start. The tile viewer opens too. With 24 or 26 Resets the same code leads to the normal game.
   - If the menu does not open, Reset is no help, because it changes the count. Type the code **again before pressing Start**. In my
     test the game misread one press on the title screen, and the second try worked. The title music may disturb the controller reading;
     I did not check that.

4. **Sound test.** Hold exactly **A+B+Up** on pad 1 as the intro begins (hold it from
   power-on or Reset). Check at $E617, screen at $D9E4. Left/Right change column, Up/Down
   change the number, B plays the first column (`$72`), A the second (`$73`), Start exits.

5. **ROM checksum screen.** Hold **A+B+Up+Left** on pad **2** at power-on or Reset. Check at
   $FA63, screen at bank 6 $A2A3 ("chr check sum"). Any pad 1 button leaves.
   - Seen in MesenCE: CHECK SUMS, CHA 8070, PRG CBB4. The sound test (4) opens as well and shows the names of the pieces.

### Unused code

- $DF13: slow motion while pad 2 holds any button. No caller found.
- $E829: a second A+B way into the sound test. No caller found.

### Not covered

Secrets that do not depend on buttons or Reset.
