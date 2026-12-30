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

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F7`, `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Clear the map

On the map page of the editor **B + Select** (file 18 $9DF9) calls $A829, which asks whether the map shall be cleared; A goes on to $A872 and clears it. If B is still held when the question appears, it closes again at once.
An earlier version of this file said that this ends the game. That was wrong. The check in file 15 ($8B93) was not looked at.

### Other places with more than one button

- file 15 $8B93: `lda F7; cmp #60; beq 8BAF; lda F7; and #10; beq 8B79; lda 51; cmp #1E` (B + Select)
- file 18 $9DF9: `lda F7; cmp #60; bne 9E05; jsr A829; jmp 9E0E; lda F7; and #80; beq 9DF3` (B + Select)

Seen in MesenCE (26 December 2026): in the map editor, on the page まっぷ, B + Select ran $A829 and the question まっぷくりあ (map clear) with A はい (yes) and B いいえ (no) appeared. After A ($A872) the map was empty. In the game itself the buttons did nothing.
