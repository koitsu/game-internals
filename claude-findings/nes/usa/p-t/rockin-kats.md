# Rockin' Kats (U)

Rockin' Kats (USA).nes

- MD5: 0163786b14088f5a1c5d23cf0b1e4ede
- SHA1: 18903cccfcb6a60f015147af99c3ad4a18e9e66e
- SHA256: cb41c211d3b4573dc30e19401d45c2a8b31a4095ccf28bdc26965333efad0c15

## Secrets

### Full energy and 6 lives (in the pause)

1. In a stage press **Start** to pause.
2. Hold **A + B + Down** and press **Start** again.

You go on with full energy (10) and 6 lives. With **A + B + Up** instead of Down it does the opposite: energy 1 and no lives.

Confirmed: tried in the emulator.

### All four extra items

1. In a stage press **Select**. The row with your items appears.
2. Hold **A + B + Down** on **controller 2**.
3. Press **Select** (or **A**) on controller 1.

Open the row again: all four extra items are there.

Confirmed: tried in the emulator with Select. Without the buttons on controller 2 nothing was added.

### Walk away from the roulette

1. On the screen with the channels choose **B** (the bonus games) and take the roulette. It costs 50.
2. Hold **A + B + Select + Up + Left** before the wheel comes, and keep them held.
3. When the hero on the arm points to one certain side, he lets go and walks off to the right.

This wins nothing: the turn counts as lost. Keep the buttons held and the second turn ends in the same way.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F885, RESET $F800, IRQ $F50C.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $FCE6. `$44` / `$45` = held buttons of controller 1 / 2, `$48` = new (controller 1).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden screen and stage choice

- Hold **A + B + Select + Up + Left** (`$44` = $EA) while `$0431` = 3 and press nothing new: bank 3 $8374 jumps to a screen of its own at $A68A. What it shows was not worked out.
- Bank 7 $FE0B: when you press **Start** with **A + B + Up** held, `$0423` becomes 10 (`$041F` = 6); with **A + B + Down** held it becomes 1. This sets the stage or channel to a late one or to the first.

The Japanese version, New York Nyankies, has the same code.

Tried in MesenCE (26 December 2026) without success: all three combinations on the screen "WHICH CHANNEL WILL YOU CHOOSE?" did nothing. `$0431` was 0 there and the hidden screen needs 3, so it belongs to another moment.

### Other places with more than one button

- bank 3 $8374: `lda 44; cmp #EA; bne 8384; lda 0431; cmp #03; bne 8384; jmp A68A; jsr A6EC` (A + B + Select + Up + Left)
- bank 7 $FE0B: `lda 44; and #CC; cmp #C4; beq FE26; cmp #C8; beq FE18; rts; lda #01` (A + B + Down)

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; see above.

### Read again: pause and bonus game

- The $FE0B check belongs to the end of the pause: Start is pressed a second time while the other buttons are held. The section above has Up and Down the wrong way round: with **Down** (held AND $CC = $C4) `$0423` = $0A and `$041F` = 6; with **Up** ($C8) `$0423` = 1 and `$041F` = 0. `$0423` is the energy and `$041F` the lives, not a stage or channel.
- The check in bank 3 really runs at $A374 (8K bank at $A000). It belongs to a bonus game with a turning arm: `$0431` is the direction of the arm, 0 to 7, and changes by itself; the check needs 3. Held `$44` = $EA and no new A or B in `$48`; $FF is put into `$44` just before the turn, so buttons that are already held are not new. $A68A is not a screen of its own: the hero walks to the right (`$0434` + 3 up to $F2) and `$0108`/`$0109` = $FF, which ends the round.

An earlier try on the channel screen could not work: both belong to other moments.

To test: in a stage Start, hold A + B + Down, Start: `$0423` = $0A, `$041F` = 6. Bonus game: `$0431` = 3 with `$44` = $EA: `$0434` counts up to $F2.

Seen in MesenCE (26 December 2026): first stage, Start, A + B + Down held, Start: `$0423` = $0A, `$041F` = 6, and the screen shows 06 lives and full hearts. Before: 2 lives and 5 hearts; `$0423` was set to 5 by hand. With Up instead of Down: `$0423` = 1, `$041F` = 0, half a heart and 00 lives.

Seen in MesenCE (26 December 2026): the bonus games were opened without money by a change in the emulator (ROM offset $B523, $FF to 0, the check for enough money). With the five buttons held `$0431` = 3 and `$0434` counted to $F2, the hero walked off, and both turns were shown as lost (total 0). With Right instead of Left the arm went on turning.

### All items

Bank 6 $8260, in the row of items: when A or Select is new, $82B0 looks at controller 2: `$45` AND $C4 = $C4 (A + B + Down) sets the low four bits of `$0105`, one for each item, and plays sound $33. The [Japanese version](../../japan/k-o/new-york-nyankies.md) has the same code.

Seen in MesenCE (31 December 2026): first stage, Select, A + B + Down held on controller 2, Select: `$0105` = $0F, and the row showed five things. Control run without controller 2: `$0105` = 0.
