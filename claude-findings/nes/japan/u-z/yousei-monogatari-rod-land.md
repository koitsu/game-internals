# Yousei Monogatari - Rod Land (J)

Yousei Monogatari - Rod Land (Japan).nes

- MD5: 2bc1c371780210733471eff3c04b20ca
- SHA1: 5c2977be8206a7abcec0f81ec15cd2d71896502b
- SHA256: 12f7f325339c67006cf4d6b773f56771a8417fb040d566510996a1668a0e3360

## Secrets

### Choose the round

You need both controllers for the names.

1. On the title press **Left** on controller 1. The OPTIONS page opens.
2. On controller 1 press **Down** until your figure stands at ONE PLAYER NAME. Change RIT to **ICH**: **B** goes back in the alphabet, **A** goes forward, **Select** goes to the next letter.
3. On controller 2 press **Down** until the other figure stands at TWO PLAYER NAME. Change TAM to **EAT** in the same way, with the buttons of controller 2.
4. On controller 1 press **Up** four times, then **Right**. You are back on the title. Start the game with **A**.
5. In play press **Select**. A box says SECRET PASSWORD MODE, JUMP TO LEVEL.
6. **Up** and **Down** change the number, 1 to 35. **A** begins there.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C2A3, RESET $C16F, IRQ $C290.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $D89A. Buttons in `$24`, `$25`, `$04E6`, `$04E7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret name: ICHEAT gives a round select

Enter **ICHEAT** as the first name in the high-score list, then **hold Select** when the game starts again: you can choose the round.

- Bank 5 $AB22: Select must be held on either controller (`$06EE` / `$06EF`, bit $20). Then the name at `$0791` is compared with the table $AB1A "ICHEAT". The text "THIS GAME RESTART RODLAND" stands right before it.
- $AB46: **Up** raises and **Down** lowers the round in `$0300`, from 0 to $22 (shown as 1 to 35). A, B, Select or Start confirms. Values from $1F up belong to the second part.
- The ROM also has a SOUND TEST text (bank 4 $AB36). It is part of an ordinary list of menu lines with ONE PLAYER; no hidden button was found for it.

### Words in the program

These words were found as text: CHEAT, SECRET, SOUND TEST. They can be part of an ordinary menu; see above.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 5 $AB2D: "ICHEAT"
- bank 7 $C215: "QUAGMIREx"

### Read again: the names of the two players

- `$0791` is not the high-score list. `$0791`-`$0793` is the name of player 1 (at first RIT) and `$0794`-`$0796` the name of player 2 (TAM). Bank 7 $C253 writes them at the start, so writing ICHEAT into the memory too early is overwritten (that was the earlier try). They are changed in the menu at bank 4 $AF60-$B091 (line `$0574`,x = 6 and 7, texts ONE PLAYER NAME and TWO PLAYER NAME at $AB43).
- $AB20 is called from bank 7 $C7EF in every round of the main loop, so it works at any time in play. Select must be newly pressed (`$06EE`/`$06EF` hold new presses).
- Values of $1F and more are the four rounds 7, 15, 23 and 30 of the second part ($ABFB).

To test: `$0791`-`$0796` = 49 43 48 45 41 54 after the menu; in play press Select: the number appears, Up raises `$0300`.

Seen in MesenCE (26 December 2026): names ICH (controller 1) and EAT (controller 2) in OPTIONS. In round 1 Select opened the box SECRET PASSWORD MODE / JUMP TO LEVEL 01 / UP DOWN TO CHANGE / PRESS SELECT TO RUN. Up four times: 05 (`$0300` = 4), A: round 5 began. On the last letter controller 1 did not leave the name line with Down; that is why controller 2 was used for the second name.
