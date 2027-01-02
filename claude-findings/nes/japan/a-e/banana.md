# Banana (J)

Banana (Japan).nes

- MD5: aafe2417bf8a69f02471afc2c7b480cc
- SHA1: 04033de2bd71cd5f73904e8faa5a32b134685daf
- SHA256: d7c9054b665899a9ff4e02ec3d8d6865fbf5a758bb76d9f4ffbbe83a7c9b3f0e

## Secrets

These three codes are not buttons alone: the game looks at **how your last game ended**. They stay on until you switch the console off; Reset does not end them.

"Give up" means: press **A + B** together on controller 1. You lose one of your 3 lives, and the stage begins again. Wait until it is back before you go on.

### Go to any stage

You play stage 1 four times and end it with 3, 2, 1 and 0 lives left. Each time take exactly three steps, all **Down**, before you end it.

1. Start **stage 1**. Press **Down 3 times**. Hold **A + B on controller 2**, press **Reset**, and keep them held until the title is there.
2. Start stage 1, give up **once**, Down 3 times, and the same Reset with A + B on controller 2.
3. Start stage 1, give up **twice**, Down 3 times, and the same Reset again.
4. Start stage 1, give up **twice**, Down 3 times, and give up a third time. Let go of everything. Then hold **A + B on controller 2** until the title is there.

The letters on the title are now light blue. Controller 2 can do this:

- In a stage, **Up** finishes it at once, with all the points. **Down** goes back to the stage before.
- On the title, hold **A + B on controller 2** and press **Right** or **Left**: the number of the stage changes by 1 instead of 5.

Confirmed: tried in the emulator.

### 8 lives and 255 of every tool

1. On the title press **Up 20 times**: STAGE 101. Start.
2. Do not take a single step. Give up **twice**, so that one life is left, and press **Reset**.
3. Choose **stage 101** again and start. Without a step give up **three times**, and press a button.

The letters on the title are now pink. Hold **A + B on controller 2** when you press Start: you have 8 lives instead of 3, and 255 of every tool instead of none.

Do not press Reset in stage 101 with 2 or 3 lives left and no step taken. That spoils the code until you switch off.

Confirmed: tried in the emulator.

### Finish a stage with three buttons

1. On the title press **Up 9 times**: STAGE 46. Start.
2. Without a single step give up **three times**, and press a button. Nothing shows that it worked.
3. Now, in any stage, press **A + B + Up on controller 2** at the same moment: the stage is finished, with all the points.

After the last stage, 105, the game now goes back to the title and leaves out the ending. To see the ending, hold **Up on controller 2** when you leave the page with the points.

Confirmed: tried in the emulator. For the ending the number of the stage was set by hand.

### A visitor

Once until you switch off, a small white figure with wings can walk through the stage. You must be on your last life, have freed both of your friends so that they follow you, have used no tool, and fall down at least 9 squares.

Seen in the emulator, but only with these things set by hand, so the steps are from the code.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $FE06, RESET $FE72, IRQ $FE20.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 1 $F8FF, called with BRK and the number $14. The program gets controller 1 in X and controller 2 in Y. Bank 1 $F23A reads the cassette recorder, not a controller.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Compared name

Bank 0 $B42C compares 16 loaded bytes in `$0500` with the text "BANANA DES..." ($B4A0); if they differ it shows LOAD ERROR. This is the check that loaded data belongs to this game, not a code.

### The codes

Every way back to the title goes through bank 1 $C3D5: Reset, the end of a game, the end of the demo. If `$AB`/`$AC` are not $D5/$70 (after power-on), all marks are cleared; otherwise the last game is looked at. `$23` = stage - 1, `$2A` = lives left, `$95` to `$98` = steps, `$90` = points, `$9A` = finished stages, `$47` = direction of the last step.

- **$C3E9**: controller 2 exactly $C0, `$23`, `$9A`, `$90` = 0, `$47` = $C4 (down), `$95` = 3, `$96` to `$98` = 0. Then `$2A` = 0, 1, 2, 3 adds $08, $02, $80, $10 to `$AA`. When all four are there ($9A), $40 is added. So the order does not matter.
- **$C42C**: `$23` = $64, no finished stage, points or steps. `$2A` = 0 adds $08 to `$A6`, 1 adds $80, anything else $FF. Exactly $88 makes `$A7` = $FF.
- **$C45E**: `$23` = $2D, no finished stage, points, steps or lives: `$A3` = $FF.

What they do:

- `$AA` bit 6: title $C53C and $C55C (+1 and -1), stage $D775 (Up on controller 2) and $D77D (Down), colour $3C at $C33A.
- `$A7`: $C5BF (`$2A` = 8, `$2C` to `$2F` = $FF), the same for the tools when you try your own stage (bank 0 $B3C5), colour $35. Also $C638: A + B on both controllers at the moment when the demo begins clears `$A5`, so you could probably play the demo stage yourself. Not seen: in three tries the demo ran as always.
- `$A3`: $D78B (controller 2 exactly $C8). $CDB5: after stage 105 the ending comes only if controller 2 is exactly $08.

Seen in MesenCE (1 January 2027):

- First code: `$AA` = $10, $90, $92, $DA. Title 1, 2, 3, then 8 with Right alone; back with Left. Up on controller 2: page STAGE 2, 0 steps, 970 step points. Down, with `$AA` = $DA set by hand, in stage 11: `$23` went from $0A to $08, and the points page adds 1, so stage 10 comes next. Control, the same start without A + B on controller 2: `$AA` = 0, Up and Down did nothing.
- Second: `$A6` = $80, then $88, `$A7` = $FF, `$2A` = 8, `$2C` to `$2F` = $FF. Control without the code: 3 and 0. With a Reset at 2 lives `$A6` = $FF, and it no longer worked.
- Third: `$A3` = $FF, A + B + Up: page STAGE 1 with 0 steps. Control: nothing. With `$23` = $68 set by hand: the title, and with Up held the ending.

### The visitor

Bank 0 $BA11, after a step: `$A8` bit 7 = 0, `$A9` (squares fallen) at least 9, `$2A` = 1, `$24` and 7 = 6, `$9B` and `$9C` = 0, stage below 101. In MesenCE (1 January 2027) `$24`, `$2A` and `$A9` were set by hand. It changes nothing in the game. That bits 1 and 2 of `$24` are the two friends is our reading of $D5C0 and $E58E.

### The other button tests

Play and design compare one button, or A or B with a direction ($D78F to $D7C9). A + B gives up ($D73B). Bank 1 $F591, listed here before as A + Select + Start, is only the drawing of a number.
