# The Uncanny X-Men (U)

Uncanny X-Men, The (USA).nes

- MD5: 6031015ed2ade1e8227c6d4a5085c017
- SHA1: a699f61ef9b7fdb64bda091d77d68060663549d3
- SHA256: da923479d2ceb29536e5926a2723902d77ce621aae2198ebce2645ef36523be4

## Secrets

### The last level

1. Finish the other four levels.
2. On the screen where you choose the level hold **B + Select + Up**, on controller 1 or with Up on controller 2.
3. Press **Start** as well.

The hidden fifth and last level begins. Start alone begins the level you chose.

Confirmed: tried in the emulator.

### Leave the practice level

In **PRACTICE**, the first line of the list of levels, hold **A** and press **Start**. You are back at the list and can choose a real level.

Start alone only shows the page with the scores. In the other levels A + Start does the same as Start.

Confirmed: tried in the emulator with one player.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $CF10 (controller 1) and $CF65 (controller 2). Held buttons in `$37` and `$F4`, with Select and Start of both controllers in each; each controller alone in `$051D` and `$051E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Last level

On the screen where you choose the level hold **B + Select** and press **Start** (with `$8F` = 4): bank 7 $E150 sets the level `$63` to $14, the **last level**. Start alone starts the level you chose.

**Correction: you do have to finish the other four levels first.** The code at $E146 needs `$8F` = 4. The only place that raises `$8F` is $E981, where a level is marked as finished (`$050A,y` = 1). So B + Select + Start opens the hidden fifth and last level, which is not in the list, once the other four are done.

Tried in MesenCE (26 December 2026): in a new game (`$8F` = 0) the three buttons start a normal level. Writing 4 into `$8F` by hand did not bring up level $14 either, so the last level itself has not been seen.

### Other places with more than one button

- bank 7 $E12B: `lda 37; and #70; cmp #70; bne E13D; jsr CEE6; beq E146; jsr CF39; beq E146` (B + Select + Start)

### Read again: Up is needed too

The code at $E128 does two things. First B + Select + Start must be held ($70). Then $CEE6 and $CF39 read the D-pads of controller 1 and 2 and turn them into a number with the table at $CF29 (FF 02 06 FF 04 03 05 FF 00 01). Only **Up** gives 0, and only 0 goes on to $E146. That is why the earlier try with `$8F` = 4 written by hand did not work: Up was missing.

To test: `$8F` = 4 (four levels done), level screen, hold B + Select + Up, press Start: `$63` = $14.

Seen in MesenCE (26 December 2026): the four finished levels were set by hand (`$8F` = 4). B + Select + Up held, Start: `$63` = $14, then the two heroes were chosen and a level in a space station began.

### Leaving the practice level

Bank 7 $EA7A, called from the main loop at $E954. Start held by a hero who is alive goes to the page with the scores ($EAC1). Only when the level `$0503` is 5 (PRACTICE), A is looked at too: then the routine returns a value other than 0, and $E959 goes back to the list ($E915). The same is done for the second hero with `$051E`.

Seen in MesenCE (1 January 2027): A + Start in PRACTICE: the list of levels. Start alone: the page with the scores. A alone: a shot.

The other uses of the buttons are the menus, walking, hitting and Select for the special power.
