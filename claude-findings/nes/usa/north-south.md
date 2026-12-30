# North & South (U)

North and South (USA).nes

- MD5: ba4432d93db06a25e131a0c3225c5930
- SHA1: a6eb07d7606bb7414f420244d14d7aa715a1b327
- SHA256: 0cabc479fa5fd579b2e5b3534c4017e3826d63f48a62e2b3104840ec52d82468

## Secrets

### Sound test

1. Switch on or press **Reset**. Wait for the opening screen with the horseman, until the licence text has scrolled away (about 14 seconds).
2. Press **Up, Up, Down, Down, Left, Right, Left, Right, B, A** on controller 1. Be quick: the screen stays only as long as its music plays.
3. A mixing desk with a keyboard appears. **Left** and **Right** choose a function, **A** or **B** carries it out:

| Place | Function | Quick button |
|---|---|---|
| 1 | leave | |
| 2 | previous number | **Down** |
| 3 | stop | |
| 4 | play | **Start** |
| 5 | next number | **Up** |

The numbers go from 0 to 32. **Select** changes the colours.

There is only one chance after each Reset. After a wrong button press Reset and begin again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ECC4, RESET $E800, IRQ $EB8C.

Status: **from code; the sound test was run in MesenCE.**

Pad routine: $EB90. `$F5` / `$F6` controllers 1 and 2 new, `$F7` / `$F8` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

On the **opening screen with the horseman, once the licence text has scrolled away** (about 14 seconds after power-on or Reset), on controller 1:

**Up, Up, Down, Down, Left, Right, Left, Right, B, A**

- The screen stays only as long as its music plays, so be quick.
- One wrong button and the code is dead until the next Reset.
- The screen does not come back later, so there is only one chance per Reset.

This opens a sound test with a row of five functions. Left and Right choose one, A or B carries it out:

| Position | Function | Direct button |
|---|---|---|
| 1 | leave | |
| 2 | previous number | Down |
| 3 | stop (chosen at the start) | |
| 4 | play | Start |
| 5 | next number | Up |

The numbers go from 0 to 32. **Select** changes the colours. The screen also shows the playing time and the volume of the sound channels.

How it works: $B7D2 in bank 6 compares each new press with the list at $B7FB, counts in `$7B00` and sets `$7B01` after a mistake. After the tenth press it calls the sound test at $A1DE, which nothing else was found to use.

Seen in MesenCE: presses made while the text is still scrolling are not looked at. After it the ten presses open a picture of a mixing desk with a
keyboard, and there is enough time for them. An earlier version of this file said "very first screen".

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 6 $82E7 | A, Start | leave the first screen |
| bank 6 $8E87, $91F8, $9591 | A, Start; controller 2 A | menus |
| $D04E | A, B, Select, Start | leave the demo |
| $D089 | Start | pause |
| bank 0 $88CD, bank 1 $8620, bank 2 $846D, bank 5 $8400, bank 6 $8828 | D-pad, A, B | play |

### Reset

No button is read there. RAM is cleared.
