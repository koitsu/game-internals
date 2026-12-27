# Tiny Toon Adventures 2 - Montana Land e Youkoso (J)

Tiny Toon Adventures 2 - Montana Land e Youkoso (Japan).nes

- MD5: 571c842fd5ac3dd06a77340ccaf326be
- SHA1: 0640883c75fa0565aa34fb8b239d03ef87afef10
- SHA256: 84558d3df00c68d380f641ae291ff77281d15b275c2af14024ae4a4698fffad4

## Secrets

No secret that you can use was found. The game has a stage select, but nothing in the finished game opens it.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 85, 8x16K PRG, 16x8K CHR. NMI $FE83, RESET $FE16, IRQ $FA5B.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $FFD3. Buttons in `$04A0`, `$0470`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### The stage select cannot be reached

STAGE SELECT is step 1 of mode 3 (bank 7 $CD73; drawing $CD52; text 9 at bank 1 $81B2). Step 0 ($CD49) goes straight on to the next mode, and nothing calls $CD52.
