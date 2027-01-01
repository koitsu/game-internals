# Labyrinth (J)

Labyrinth (Japan).nes

- MD5: e7b1dfbdf752a1cce82bcd7fdf72b43d
- SHA1: 298030d745bdce135ca5512127c89a27bb44007c
- SHA256: e2c1aa19c6b7dd8230c8815efdc978baead583555cdb56403ecaefc3b9d9be4a

## Secrets

### A hidden way in the wall

There is one special piece of wall in the big field where the game starts. You can open it once in each game.

1. From the start go to the **top wall** of the field, to the right (33 steps of your own width to the right, 39 up). It is just above the left end of a wide building.
2. Stand right below the wall and press **Up** against it.

The wall opens and you can walk through. By the code you later get a bonus of 50 for it, when you touch the entrance of the labyrinth behind the wall. The entrance shows itself only now and then.

Confirmed: tried in the emulator, but we started the player near the wall and did not see the bonus.

### Bigger bonus for the same wall

The bonus can also be 10, 20, 30, 100 or 200. This works only after you have bumped into a certain kind of object, which is far away in this field. Then the wall opens only if you do one of these things in front of it:

- shoot 8 times with **A** (20), or press **B** 8 times (30)
- hold **Up** for about 8 seconds (100)
- be there when the clock shows exactly **12:00** (200). The clock starts just below 13:00 and runs down, so this is early in the game

Confirmed in the emulator: the wall opened in each of these four ways. (The bump into the object, the place of the player and the 12:00 on the clock were set there by hand.) The size of the bonus comes from the code.

### Leftover: a jump to 14 places

The game still has a code (A pressed 1 to 14 times, then B) that takes you to one of 14 places of the maze. Nothing in the game starts it, so you cannot use it.

Cannot be tried: nothing in the game starts it. This comes from reading the game's code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C15E, RESET $C001, IRQ $C000.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $D095. `$04B6` = held buttons of controller 1, `$0606` = those that changed. Controller 2 is not read.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### A pressed a number of times, then B

At one point of the game press **A from 1 to 14 times, then B**. Bank 7 $EE7C counts the presses of A in `$0777`; when B comes, $EE98 compares it with the table $EB64 (`40 FF`) and the count chooses one of 14 entries of the list at $EAD8, which $E65D then plays or shows. With no press of A, or more than 14, it starts again.

After `40 FF` the table goes on with B held and Down, Left, Down, Right, Down, Up, Down, Up, Left, Down, Right, Up, Right, Down, Left. The counter never gets past the first `FF`, so that long code is **unused** and does nothing.

### Other places with more than one button

- bank 7 $EE98: `lda 04B6; ldx 0778; cmp EB64,x; beq EEAE; ldx #00; stx 0777; stx 0778; jmp EEE8`
- bank 4 $B9F3: `lda (40),y; cmp 04B6; beq BA11; lda 0160; iny; sta (40),y; iny; lda 04B6`

### Read again: the A-and-B code is never called

No jump, call or table in the ROM leads to $EE7C / $EE7F, so the code above cannot be entered. The 14 entries at $EAD8 point to records of 8 numbers (for example 00 00 00 01 84 01 1A F7) that are copied to `$077A`: positions in the maze. So it was a jump to 14 places for the makers. They are not sounds.

### Hidden treasures

Bank 5 $8A84-$8B56, called from $8305 when `$0640` is $EE and the tile next to you in the direction you walk is of type 3. `$0759` becomes the kind of treasure:

| `$0759` | Condition | Worth (added to `$04CA` at bank 6 $8654) |
|---|---|---|
| 1 | low part of `$0646` is 8 or more | 10 |
| 2 | 8 shots with A (`$0604`) | 20 |
| 3 | 8 presses of B (`$0607`) | 30 |
| 4 | top bit of `$0646` clear | 50 |
| 5 | Up held for 8 steps of 64 frames (`$0761`) | 100 |
| 6 | the time `$04BE`:`$04BD` is exactly 12:00 | 200 |

Then `$0640` = $CE and the thing appears. What `$0646` counts was not worked out.

To test: in the maze next to such a wall hold Up for 8 to 9 seconds: `$0759` = 5, `$0640` = $CE.

### Read once more: one place in the whole game

- Object $83 is only in the map of the first area (`$0140` = 0), cell x=$31, y=$18; the special piece of wall (type 3) is at (31,17). The start is cell (10,3F). Bit 1 of `$0760` makes it work once per game (set at $EB8B, cleared at $904B).
- Order of the checks: 8 shots with A; then **bit 7 of `$0646` clear: kind 4 at once** (the normal case); low part of `$0646` 8 or more: kind 1; 8 times B; 12:00; Up held. Bit 7 is set when you bump into an object of type $26 ($8604, $8652), the low part counts the $26 objects you destroyed ($8DA4, $8E5D). A change of area sets it to 0.
- The bonus is not given at the wall but at bank 6 $8654, called from bank 5 $94B0 when the player touches object $84 at cell (1A,15), which comes with a chance of 1/16 each time it scrolls into view ($80CE). Then stage 1 begins.
- The list $EAD8 is used by the demo ($EB9B); only the way in with A and B ($EE7F) is dead.

Seen in MesenCE (26 December 2026): start moved to cell (28,18) by a changed program (PRG $1EBE2 = $20, $1EBE4 = $11). At `$0456` = $29 Up gave `$0640` = $CE and `$0759` = 4, and the player walked through the wall. One step further left nothing happened.

Seen in MesenCE (26 December 2026): with the changed start and bit 7 of `$0646` kept set by hand (as after bumping into an object of type $26). Standing below the wall, a short push Up did nothing. Then A 11 times: `$0759` = 2. B 10 times: 3. Up held for about 10 seconds: `$0761` counted to 8, `$0759` = 5. The clock set to 12:00 by hand: 6, with no button. Each time `$0640` became $CE and the wall opened. The bonus itself was not collected, and kind 1 (value 10) was not tried.

Read again on 31 December 2026: the other places are play, the menus, the pause (Select) and the demo. While `$0779` is not 0, bank 7 $D0CF mixes up the four directions with the list $D10D; that is part of the game. Reset ($C001) looks at no buttons. No other code was found.
