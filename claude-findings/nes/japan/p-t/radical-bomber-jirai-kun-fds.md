# Radical Bomber!! Jirai-kun (J) (disk)

Radical Bomber!! Jirai-kun (Japan) (Disk Writer).fds

- MD5: a02ffe34465994d143de3c51c5f7fcde
- SHA1: a896836cff997341f767f9f6f72d205809d82356
- SHA256: 3b6dbeb35bd0bb6ada0ddc4d63976557982a1b910072c697c013641e45155b53

## Secrets

### Empty the whole map in the map editor

1. In the first menu choose こんすとらくしょん (construction) and then まっぷえでぃっと (map edit).
2. Press **Select** to go to the row of tools at the bottom, choose まっぷ (map) and press **A**. A small picture of the whole map appears.
3. Press **B + Select** together, only briefly.
4. The game asks まっぷくりあ (clear the map?). **A** empties the map, **B** leaves it as it is.

Confirmed: tried in the emulator.

### Let the computer play for you

1. In a match hold **Select + Start** before your turn begins, until your menu would open.
2. The computer now plays your turns. Do the same at the start of a later turn to take over again.

It must be held when the turn begins. Later in the turn it does nothing.

Confirmed: tried in the emulator with the first player. Taking over again comes from reading the code.

### All five players by computer

Hold **A + Right** on **controller 2** when a turn begins. From then on the computer plays for everybody, and you can watch.

Confirmed: tried in the emulator.

### See the hidden bombs on the map

1. In your turn choose まっぷ (map).
2. Hold **B + Up** on **controller 2**. The bombs that were laid are marked with a small 5.

This is useful for the chasers, who do not know where the bombs are.

Confirmed: tried in the emulator, with a bomb put on the map by hand. Without controller 2 it was not shown.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the disk system BIOS reads the controllers. `$F7` / `$F8` = held buttons of controller 1 / 2, `$F5` = new buttons of controller 1.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Clear the map

On the map page of the editor **B + Select** (file 18 $9DF9) calls $A829, which asks whether the map shall be cleared; A goes on to $A872 and clears it. If B is still held when the question appears, it closes again at once.
An earlier version of this file said that this ends the game. That was wrong. The check in file 15 ($8B93) was not looked at.

### Other places with more than one button

- file 15 $8B93: `lda F7; cmp #60; beq 8BAF; lda F7; and #10; beq 8B79; lda 51; cmp #1E` (B + Select)
- file 18 $9DF9: `lda F7; cmp #60; bne 9E05; jsr A829; jmp 9E0E; lda F7; and #80; beq 9DF3` (B + Select)

Seen in MesenCE (26 December 2026): in the map editor, on the page まっぷ, B + Select ran $A829 and the question まっぷくりあ (map clear) with A はい (yes) and B いいえ (no) appeared. After A ($A872) the map was empty. In the game itself the buttons did nothing.

### In a match

File 20 $891D, at the start of every turn: $8A14 looks at controller 2 and $A47F at controller 1.

- `$51` holds one bit for each of the five players: 1 = the computer plays. A + Right on controller 2 puts $1F there. Select + Start on controller 1 (`$F7` = $30) turns the bit of the player in `$44` over (table $A4C2). The result goes to `$50`.
- A + Left on controller 2 writes two NOPs over `dec $39` at $9A85. `$39` only turns the order in which the figures are drawn, so this gives a player nothing.
- $998A, map page: the places at `$0430` are 16 bytes each. The first five are the players, the next five ($0480 on) the bombs. A bomb is drawn, with the number 5, only while `$F8` = $48 (B + Up on controller 2).

Seen in MesenCE (31 December 2026): match against the computer, begun at disk side B. A + Right held on controller 2 while the match loaded: `$51` = $1F, and the first player moved without any button. A + Left: $9A85 = EA EA, nothing to see. Select + Start held on controller 1: `$51` = 1, the first player moved alone. Control run: `$51` = 0, and the game waited at the menu. The same buttons in the middle of a turn did nothing. Map page with one bomb put into $0480 by hand: with B + Up on controller 2 $9990 ran 46 times and a mark stood on the bomb's place; without it, 0 times and no mark.
