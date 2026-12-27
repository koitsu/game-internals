# Yo! Noid (U)

Yo! Noid (USA).nes

- MD5: ee97efea1216ce2247ea519af65b04ef
- SHA1: 58b861ed6f3a6b242ea156d28d0088a0c4ba0fd9
- SHA256: 0a2e61032b67b33cf07a5907fc3988a19e0d2d7df0f0c6d3549342a878d02098

## Secrets

No secret button code was found in the parts of the code that check the buttons.

A test screen of the developers is left in the game, right after the title, but the game always skips it. It appeared in the emulator only after the game's memory was changed by hand.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C33B, RESET $FFD1, IRQ $C413

Status: **from code; the leftover test screen was run in MesenCE.**

Pad routine: bank 7 $C4CF. New $65/$66, held $67/$68.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Leftover: test screen after the title

Bank 7 $DAEF is a small settings screen that is still in the game:

| Button | What it does |
|---|---|
| A, B | raises or lowers a number from 0 to 15 ($C4) |
| Up, Down | turns a second setting on or off ($C3) |
| Start | goes on |

It is step 3 of the opening ($D8EC), right after the title. The title moves the step counter up by two instead of one ($DA33), so this screen is always skipped. What the two values change in the game was not followed to the end.

Seen in MesenCE with the step counter `$71` set to 3 by hand: a page showing the letters and other tiles, partly garbled. A and B change `$C4`, Up
changes `$C3`, and Start goes on to the map.

### Leftover: demo recorder

Bank 7 $E48B stores button presses at $05A0. I found no call to it.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $D9FA | Start | title |
| $DACF, $DADE | Up, Down, Select | start or continue |
| $E1D1 | Start | pause |
| $E635 | Start or Select | leaves the demo |
| bank 5 $B645-$B69B | D-pad, A | picks a card in the pizza contest |
