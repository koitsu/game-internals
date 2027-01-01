# Tiny Toon Adventures 2 - Montana Land e Youkoso (J)

Tiny Toon Adventures 2 - Montana Land e Youkoso (Japan).nes

- MD5: 571c842fd5ac3dd06a77340ccaf326be
- SHA1: 0640883c75fa0565aa34fb8b239d03ef87afef10
- SHA256: 84558d3df00c68d380f641ae291ff77281d15b275c2af14024ae4a4698fffad4

## Secrets

No secret that you can use was found. The game has a stage select, but nothing in the finished game opens it.

The button tests of the whole game were read in the code. Nothing was tried in the emulator. No secret was found in the [American version](../../usa/p-t/tiny-toon-adventures-2-trouble-in-wackyland.md) either.

## Technical details

Mapper 85, 8x16K PRG, 16x8K CHR. NMI $FE83, RESET $FE16, IRQ $FA5B.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $FFD3. Buttons in `$00` (as read), `$50` (new presses) and `$F8` (held).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The stage select cannot be reached

STAGE SELECT is step 1 of mode 3 (bank 7 $CD73; drawing $CD52; text 9 at bank 1 $81B2). Step 0 ($CD49) goes straight on to the next mode, and nothing calls $CD52.

### Read in the code

All tests of `$50` and `$F8` want a single button or one of several. No test of controller 2 (`$51`, `$F9`) was found. `$04A0` and `$0470`, which the script took for buttons, are positions. `$0708` is a counter.
