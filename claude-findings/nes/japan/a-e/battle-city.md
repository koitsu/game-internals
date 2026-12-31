# Battle City (J)

BattleCity (Japan).nes

- MD5: ab8ee82f19d5266c5868405d6ed6cb7b
- SHA1: 941ad7ca825e3f86407472113aad00520cb45783
- SHA256: 166ec235b062aa337045832843e2916f96f12dcf08972ad747016dbe77db761c

## Secrets

### Message from the programmer

1. On the title screen choose CONSTRUCTION and press **Start**. Press **Start** again to come back. Do this **7 times**.
2. Back on the title screen, hold **Down** on controller 1 and press **A 8 times** on controller 2.
3. Hold **Right** on controller 1 and press **B 12 times** on controller 2.
4. Press **Start** on controller 1.

You see the text "THIS PROGRAM WAS WRITTEN BY OPEN-REACH WHO LOVES NORIKO". Then the game goes on with the menu line you had chosen.

Steps 2 and 3 can be done in any order.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $D400, RESET $C070.

Status: **from code; the message was run in MesenCE.**

Pad routine: $D689. `$06` / `$07` controllers 1 and 2 held, `$08` / `$09` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: message from the programmer

1. On the title screen choose CONSTRUCTION and press Start; press Start again to come back. Do this **7 times**.
2. Back on the title screen, hold **Down on controller 1** and press **A 8 times on controller 2**.
3. Hold **Right on controller 1** and press **B 12 times on controller 2**.
4. Press **Start on controller 1**.

A screen appears with "THIS PROGRAM WAS WRITTEN BY OPEN-REACH WHO LOVES NORIKO". Then the chosen menu item starts as usual.

How it works: `$4B` counts the visits to the construction screen ($C154) and `$4A` is a number that steps 2 and 3 change ($CA04, $CA17): plus $10 for each A, minus 1 for each B. $CA43 wants `$4B` = 7 and `$4A` = $74,
which is 8 x $10 - 12. Steps 2 and 3 can be done in any order. `$4A` goes back to 0 whenever the title screen starts again.

Seen in MesenCE: the text is written letter by letter and ends with a row of dots. Then CONSTRUCTION, which was chosen, opened.

### Leftover: number editor

$C755 shows a byte of memory and its address; Select, A and B change the address. Nothing was found that calls it.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $C102 to $C147 | D-pad, A, B, Start | construction screen |
| $C179 to $C1AA | A, B, Start | stage choice, 1 to 35 |
| $C20C | Start | pause |
| $C420, $C627, $C7B6 | Select, Start | skip the demo, the high-score screen and the scrolling title |

### Reset

No button is read there.
