# Aigina no Yogen - Balubalouk no Densetsu Yori (J)

Aigina no Yogen - Balubalouk no Densetsu Yori (Japan).nes

- MD5: e4547969c0bd227b2b39463e7c58326d
- SHA1: 5bf36c36e6f3b37650b8aaff585b1b9966920b3e
- SHA256: f446c02a006b8ad803100c9b4a8433fbace03822b3126325630838011cc43d8b

## Secrets

### How to pick things up

This is a normal control of the game, but it is easy to miss. The manual may explain it; we cannot tell.

1. Stand on the thing.
2. Hold **Down** and press **A**.

**Down** alone and **A** alone do nothing. Among the things are a crown, a ring, two pieces of jewellery and a harp; they appear at the top of the screen when you have them. They seem to open places on the map.

Confirmed in the emulator. (The five things were put next to the player there by hand.)

### Other secrets

No secret button code was found in the parts of the code that check the buttons.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C055, RESET $C000, IRQ $C055.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C2CF. `$2D`; `$2E` for controller 2.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Picking things up: Down + A

Bank 6 $9E9B compares the place of the player with the list of things at `$0340` (six bytes each: number, y, x, screen, place on the screen). If the player stands on one,
$9ED1 asks for bits $21 of `$2D`, which are Down + A. This is asked for all things with a number below $40. The numbers $27 to $2B set the flags `$59` to `$5D`,
which are read at entrances on the map (bank 6 $BA55-$BA94).
An earlier version of this file said Right + Select, because it read the bits in the usual order.

Seen in MesenCE (26 December 2026): in the first cave each thing from $27 to $2B was written into `$0340` at the player's place. Down + A set its flag to 1 and showed it at the top of the screen. Down alone, A alone, Right + Select, Right and Select did nothing.

### Result: no secret codes

There is no table of buttons and no counter of correct presses.

### Reset

RESET checks `$B0` for 5. No button is involved.
