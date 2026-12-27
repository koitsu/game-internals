# Exciting Rally - World Rally Championship (J)

Exciting Rally - World Rally Championship (Japan).nes

- MD5: c5caaa2224fbaf1f6a40989d538074e3
- SHA1: 4026ddf92f01e08f9e4c3863769aebd153ff67cc
- SHA256: 846e18e6c49ff643509284969c0934954a80041e578dc3d48ab533e3805e35a0

## Secrets

No secret was found. ROUND SELECT and STAGE SELECT are ordinary: they are the titles of the screens on which you put together your own list of rally stages. You get there from the main menu.

Only the question about these words was read by hand; the rest of the game was only checked by a script.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C063, RESET $C000, IRQ $C0C0.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $ED6D. Buttons in `$35`, `$34`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The words ROUND SELECT and STAGE SELECT

The screen data at bank 6 $9181 is drawn at $9F54, called from $9E50. That code belongs to the fourth line of the main menu: the menu at $9D65 jumps through the tables $9F09/$9F0D, and the entry for line 3 is $9DB1. Start confirms, A adds a stage, B removes one. No button code is involved.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: ROUND SELECT, STAGE SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 6 $BF8A: "RIE "
