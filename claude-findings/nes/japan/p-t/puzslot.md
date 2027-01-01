# Puzslot (J)

Puzslot (Japan).nes

- MD5: 71a1e83a46701ad26839c35b61fbe8ae
- SHA1: 8d0fcbeadd4524d5f648b88c2bf47506025d466a
- SHA256: e59a6d5e4291d6840a9c28c96b76b774bd713fd5ff0e325381522e814c365881

## Secrets

### No picture pages, and another ending picture

1. On the title leave the cursor on the first choice. Do not touch Left or Right.
2. Press **B five times**, then **A three times**. Let go of the button completely each time. You have about 19 seconds.
3. Hold **Up** and press **Start**. (Start without Up switches the code off again.)

After rounds 10 and 20 the game goes straight on, without the page with a picture. After round 30 the ending shows another picture: a warrior in blue armour who says "I must go now for the next quest. Farewell everybody."

Confirmed: tried in the emulator after rounds 10 and 30. (The end of those rounds was set by hand there. After round 20 is from the code only.)

### Start at a later round

1. Do steps 1 and 2 above.
2. Hold **Down** and press **Start**.
3. In the menu go to **ROUND**. **Right** now jumps from 1 to 5. By the code the list is 1, 5, 10, 15, 20 and 25.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E7ED, RESET $FFC4, IRQ $FFD8.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 4 $8AB9. `$0333` / `$0334` = held buttons of controller 1 / 2; `$0335` and `$06EB` hold the button until it is let go.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code: B five times, A three times

Press **B five times and then A three times** (bank 4 $A0E5, table $A0F9; directions do not count). `$079B` becomes 1. This is used in three modes:

- bank 7 $C41E and $CEA0: something at the end of a round happens only with the code on and `$07A5` set,
- $C89B: on the menu it reacts to one more direction (value 4 in the low bits of `$0333`) and then sets `$07A9`,
- $CB21: position $1E of the menu can be chosen only with the code on.

(An early guess that this opens an extra entry in the menu was wrong, see the end of this file.)

### Other places with more than one button

- bank 4 $A0E5: `lda A0F9,x; cmp 0333; bne A0F8; inc 0E; lda 0E; cmp #08; bmi A0F8; inc 079B`

### Read again: Up or Down with Start

An earlier try had no visible effect because a normal Start clears `$079B` again ($C8AC).

- The code is read in the title loop $C81C through bank 4 $A0CE. The counter `$0E` is also the cursor, so it must be 0 at the beginning. `$0335` must be 0 again between two presses. The title runs out after $0488 rounds (`$0301`:`$0300`) and clears `$079B`.
- **Up + Start**: `$079B` stays 1. $CB30 then sets `$06E0` = 4 (a fourth picture) after round 30. $C411 and $CEA0 go on to $C424 / $CEB3 when `$079B` is set and `$07A5` = 0; what that does was not worked out.
- **Down + Start**: `$07A9` = 1 and `$079B` = 0. $A267 adds 5 to the table index; `$041D`/`$041E` get the first round (1, 5, 10, 15, 20, 25, chosen by `$20`).

To test: title, B x5, A x3: `$079B` = 1. Up + Start: `$079B` still 1 in the game. Down + Start: `$07A9` = 1.

Seen in MesenCE (26 December 2026): `$079B` = 1 after the eight buttons, `$07A9` = 1 after Down + Start, and ROUND went from 1 to 5 with one press of Right. Up + Start: `$079B` was still 1 in the menu; the extra rounds were not reached.

Seen in MesenCE (26 December 2026): the end of a round was started by hand (`$041E` = the round, `$05EC` = 1, the other timers from `$05E1` on = 0), then Start.

- Round 30 (`$041E` = $1E): with the code `$06E0` = 4 and the picture of the warrior, without it `$06E0` = 3 and a girl ("Bitter days have gone and it won't be back eternally"). The staff names come after both. So there are no rounds after 30.
- Round 10: with the code the next round starts at once (`$06E0` = 0, $CB2D jumps to $CA7A), without it a picture page comes first (`$06E0` = 1).
- GAME OVER on round 1 looked the same with and without the code: CONTINUE, CREDIT 5, END.

Read again on 31 December 2026: the other places are the menus, moving the pieces, and B for a shot (bank 7 $EFFA, both players). Reset looks at no buttons. No other code was found.
