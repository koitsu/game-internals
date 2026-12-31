# Final Fantasy (U)

Final Fantasy (USA).nes

- MD5: a475798cbd5787b3b9736f238b8032c1
- SHA1: e8f34d93576048528be4cb736f292edb431083e0
- SHA256: 2f5d5ff2e22fb31c64d92dc783af443f94340b365595cd6b8d77e8c9b3a54820

## Secrets

### Sliding puzzle on the ship

1. Board the ship and stop it.
2. Hold **A** and press **B 55 times**.
3. A sliding puzzle with 15 tiles appears. The **D-pad** moves the cursor, **A** slides tiles, **B** gives up.
4. Put the tiles in order to win **100 G**. You can do this again and again.

If you lose count, open and close the menu and begin again.

Confirmed in the emulator: the puzzle appears. Nobody has solved it there, so the prize comes from reading the game's code.

### Map of the whole world

1. On the world map hold **B** and press **Select**.
2. **A** or **B** closes the map.

It works from the start of the game.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. RESET $FE2E.

Status: **from code; the puzzle and the map were run in MesenCE; the puzzle was not solved.**

Pad routine: bank 15 $D7C2. `$20` is held: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
Instead of "new" bits it counts presses: `$24` A, `$25` B, `$22` Select, `$23` Start. Controller 2 is never read.

### Secret 1: sliding tile puzzle on the ship

**Board the ship, stop it, hold A and press B 55 times.** A 15-tile sliding puzzle appears.

```
C267  lda $25         ; number of B presses
C269  cmp #$37        ; 55
C26B  bne $C29A
C26D  inc $25
C26F  lda $42
C271  cmp #$04        ; on the ship
C273  bne $C29A
C275  lda $20
C277  and #$C0
C279  cmp #$C0        ; A and B both held
C27B  bne $C29A
...
C28A  jsr $AE10       ; the puzzle (bank 13)
C28D  bcc $C292       ; not solved
C28F  jsr $C8A4       ; solved: add 100 gold
```

- A only has to be down at the 55th press of B. Presses count only while the ship is standing still.
- The count returns to 0 when the world map is loaded again, for example after a menu or battle.
- If you go past 55, the count must wrap round (256 presses), so it is quicker to open and close the menu.
- In the puzzle the D-pad moves the cursor, A slides tiles and B gives up. With the tiles in order the prize is
  **100 G** ($C8A4 adds $64), and it can be repeated.

Seen in MesenCE: the puzzle appears at the 55th press. For the test I set the ship (`$42` = 4) by hand. I did not solve it.

### Secret 2: world map

**On the world map, hold B and press Select** to see a map of the whole world (bank 15 $C1A6, bank 9 $BC00).
A or B closes it. Select without B opens the party order screen instead. It works from the start of the game.

Seen in MesenCE: the map appears, and A closes it.

### Other checks

| Where | What it does |
|---|---|
| Bank 14 $A1B5 | Title: Up/Down choose Continue or New Game, Left/Right change the message speed |
| Bank 14 $9D15 | Choosing classes and names: nothing special is compared with the names |

### Reset

`$F9` holds $4D after the first start. When it is there, Reset skips the opening story ($C05D).
There is no Reset counter and no button check.
