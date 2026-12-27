# Golf Grand Slam (J)

Golf Grand Slam (Japan).nes

- MD5: e8405090595e08a2b3a3252862120593
- SHA1: df89f8c459dc528186c5d6e3bcfb359fbeae4c21
- SHA256: f4ccd15a0669851967a43b32f202f95f96a204667217dfd83f37845326670cd6

## Secrets

None found. The part of the program that uses the controller was read by hand: every place tests one ordinary button.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C005, RESET $FFD0, IRQ $C000.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: not found by the scan.

### Buttons, read by hand

Correction: the scan did not find the pad routine. It is at bank 7 $C368. It reads through the pointer `$0A`/`$0B`, which is $4016, or $4017 when it is player 2's turn. `$2E` = held, `$2F` = new presses, A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. `$8A` is the mask of buttons that the current menu accepts.

All uses in banks 6 and 7 (about 35) are ordinary tests of single buttons. No list of buttons, no counter, no combination.

### Result: not checked

The scan did not find where this game keeps the buttons, so nothing can be said about secret codes. The code has to be read by hand.
