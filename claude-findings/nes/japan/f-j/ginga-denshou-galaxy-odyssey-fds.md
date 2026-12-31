# Ginga Denshou - Galaxy Odyssey (J) (disk)

Ginga Denshou - Galaxy Odyssey (Japan).fds

- MD5: 9b93834739bfdf9b536c461892588085
- SHA1: a69c12b4ea58eea91088ccc88517e651d4bdc4b9
- SHA256: 454a16e8671f433f5fec86dba067666fead7976122b6890605db4e315e11b513

## Secrets

### Use two items at once

1. In the menu in the ship choose the second line, the items. You need at least two different kinds.
2. Put the cursor on the first item, hold **Up** and then press **A**. A second cursor appears. (If you press A first, that item is used alone.)
3. Choose the second item with **Left** and **Right**.
4. Press **A**. Both items are used together, and they do something that neither of them does alone.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden selector

File 19 $6358: with **A + Up** held you can change two numbers, `$03B5` and `$03B6`. It looks like a selector for sound or colours. On which screen it works is not known.

### Other places with more than one button

- file 19 $6358: `lda F7; and #88; cmp #88; bne 636C; lda 03B5; sta 03B6; inc 03B6; jmp 63C5` (A + Up)

### Read again in the code (26 December 2026)

**It is not a selector for sound or colours.** File 19 (at $6000) is the menu in the ship. Its second line is the list of the items (loop $61FC, $6353). `$03B5` is the first cursor and `$03B6` the second one (0 = not there). The held buttons `$F7` must have A and Up ($88).

The table at $655C (`00 01 02 / 00 03 04 / 03 01 05 / 04 05 02`) gives the effect. Its first row is for one item alone: effects 0, 1, 2. Two different items give the effects 3, 4 and 5, with their own routines ($65B0, $65D1, $65F6). The numbers of items are `$03CB`-`$03CD`. What the three effects do was not worked out.

To test: item line, at least 1 in two of `$03CB`-`$03CD`; A held, Up: `$03B6` not 0. Left/Right, A: both counts go down.

Seen in MesenCE (26 December 2026): two of each item were set by hand. Up held, then A: `$03B6` = 1 and a second arrow. Right, A: the first and the second item both went from 2 to 1 and the gold went from 0 to 100. With A first the item was used alone. The other pairs were not tried.
