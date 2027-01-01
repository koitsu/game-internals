# Mahjong Taikai (J)

Mahjong Taikai (Japan).nes

- MD5: 6a619ceb31985bddae2f1fe6f018c776
- SHA1: 899e85df933ee2d9764b77aaabc3af0bd4da42d9
- SHA256: 0d095920c47ed3b743ea5354d460e6a83de4aaf1d4ca0b9f0c9c24d14beea80e

## Secrets

### The makers' test mode

1. Plug in a second controller.
2. On the title screen (or while the title is built up) hold **A + B + Down** on controller 2 and press **Select** on controller 1.
3. The normal menu opens, and nothing tells you that it worked. Start a game as always. It begins with the last hand of the game.

Now **Select** and **Start** on controller 1 do things that they do not do in a normal game:

- **Change your tiles:** when it is your turn, press **Select**. The word つみこみ (cheating with the tiles) appears. Choose a tile with **Left** and **Right**, turn it into another one with **Up** and **Down**, and press **Select** again to go on.
- **See the tiles of the others:** press **B** for the small menu, then **Select**. All hands are now open. The same again hides them.
- **Play the hand again:** press **B** for the small menu, then **Start**. The hand begins again with the same tiles.

Confirmed: tried in the emulator. Without the buttons on controller 2, with A + B only, and with Start instead of Select, the test mode stays off, and Select and Start do nothing in the game.

### After the ending

By the code, the test mode also does something at the very end: normally the game stops at the last picture for ever. In the test mode every player gets 9,990 in money, and A goes on with the game.

Not confirmed: from the code only.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $DA0F, RESET $F621, IRQ $F530.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $F551. Buttons in `$F9`, `$FA`, `$FB`, `$FC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Both comparisons belong to the names of the players in the save RAM.

### The test mode

- The title waits in $F5C6 for a new button of controller 1 (`$FC`). Bank 7 $D7F4: if it is $20 (Select), $F579 reads controller 2, and if that is exactly $C4 (A + B + Down), `$65` becomes $FF. Any other way out of the title sets it to 0.
- Bank 6 $8A96: with `$65`, `$13` (number of the hand) starts at 7 instead of 0. $8AD1 compares it with `$17` = 8, so this is the last hand.
- Bank 6 $97B7 (your turn) and $9839 (when you can only throw away the new tile): Select calls $9B65 or $9BC2, where the tile is changed.
- Bank 6 $AC7C (menu): Select turns `$61` over ($ACFA) and draws the three other hands; Start jumps to $8DB7, the start of the hand.
- Bank 7 $D8A3 (after the ending): without `$65` an endless loop. With it, `$7066`/`$7076` of 16 players become $2706 (9990), `$7060` = 100, and the game waits for A.

Seen in MesenCE (31 December 2026): `$65` = FF with the code, 00 with Select alone, with A + B, and with Start. With it `$13` = 7, a tile changed, `$61` = FF and the hand at the top open, and the same hand again after Start in the menu. Control run without the code: `$13` = 0, no change from the same buttons.
