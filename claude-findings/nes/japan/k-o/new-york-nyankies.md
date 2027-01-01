# New York Nyankies (J)

New York Nyankies (Japan).nes

- MD5: 6be3479b8b5dcdebbdf68bd2f7a8e4fe
- SHA1: 56b4df374bdb385c33ddd456d86e0e4230617936
- SHA256: 9e8edbb2e585263d0692d9bb7de7e1a6742107520202e53318ccfe5409963cef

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

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F885, RESET $F800, IRQ $F503.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $FCCB. `$44` / `$45` = held buttons of controller 1 / 2, `$48` = new (controller 1).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden screen and stage choice

- Hold **A + B + Select + Up + Left** (`$44` = $EA) while `$0431` = 3 and press nothing new: bank 3 $8388 jumps to a screen of its own at $A69E. What it shows was not worked out.
- Bank 7 $FDF0: when you press **Start** with **A + B + Down** held, `$0423` becomes 1; with **A + B + Up** held it becomes 10 (`$041F` = 6). This sets the stage or channel to the first or to a late one.

The American version, Rockin' Kats, has the same code.

Tried in MesenCE (26 December 2026) without success: A + B + Select + Up + Left and A + B + Up + Start on the channel screen did nothing. `$0431` was 0 there and the hidden screen needs 3, so it belongs to another moment.

### Other places with more than one button

- bank 3 $8388: `lda 44; cmp #EA; bne 8398; lda 0431; cmp #03; bne 8398; jmp A69E; jsr A700` (A + B + Select + Up + Left)
- bank 7 $FDF0: `lda 44; and #CC; cmp #C4; beq FE0B; cmp #C8; beq FDFD; rts; lda #01` (A + B + Down)

### Read again: pause and bonus game

- The $FDF0 check belongs to the end of the pause: Start is pressed a second time while the other buttons are held. The section above has Up and Down the wrong way round: with **Down** (held AND $CC = $C4) `$0423` = $0A and `$041F` = 6; with **Up** ($C8) `$0423` = 1 and `$041F` = 0. `$0423` is the energy and `$041F` the lives, not a stage or channel.
- The check in bank 3 really runs at $A388 (8K bank at $A000). It belongs to a bonus game with a turning arm: `$0431` is the direction of the arm, 0 to 7, and changes by itself; the check needs 3. Held `$44` = $EA and no new A or B in `$48`; $FF is put into `$44` just before the turn, so buttons that are already held are not new. $A69E is not a screen of its own: the hero walks to the right (`$0434` + 3 up to $F2) and `$0108`/`$0109` = $FF, which ends the round.

An earlier try on the channel screen could not work: both belong to other moments.

To test: in a stage Start, hold A + B + Down, Start: `$0423` = $0A, `$041F` = 6. Bonus game: `$0431` = 3 with `$44` = $EA: `$0434` counts up to $F2.

Seen in MesenCE (26 December 2026): first stage, Start, A + B + Down held, Start: `$0423` = $0A, `$041F` = 6, and the screen shows 06 lives and full hearts. Before: 2 lives.

Seen in MesenCE (26 December 2026): the bonus games were opened without money by a change in the emulator (ROM offset $B538, $FF to 0, the check for enough money). With the five buttons held `$0431` = 3 and `$0434` counted to $F2, the hero walked off, and both turns were shown as lost (total 0). With Right instead of Left the arm went on turning.

### All items

Bank 6 $8260, in the row of items: when A or Select is new, $82B0 looks at controller 2: `$45` AND $C4 = $C4 (A + B + Down) sets the low four bits of `$0105`, one for each item, and plays sound $33. The [American version](../../usa/p-t/rockin-kats.md) has the same code.

Seen in MesenCE (31 December 2026): first stage, Select, A + B + Down held on controller 2, Select: `$0105` = $0F. Control run without controller 2: `$0105` = 0.

Read again on 31 December 2026: the other places with `$44`, `$45` and `$48` are walking, fighting, the menus and the bonus games. Controller 2 is used only for the items.
