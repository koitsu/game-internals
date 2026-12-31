# Golf Grand Slam (U)

Golf Grand Slam (USA).nes

- MD5: 5654c70984836397852d9974747a1b6b
- SHA1: c1a7d5879e2151dec86202ef03677ef7e0f932eb
- SHA256: 24e1f1976afdce2d2e48a1e1213d538abdf35fdd8395b28020de94c682ee4b8e

## Secrets

None that a player can reach. The part of the program that uses the controller was read by hand: every place tests one ordinary button.

The game still contains a small sound player (Start plays a sound, Select goes to the next one), but nothing in the program starts it.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C005, RESET $EFF1, IRQ $C000.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: not found by the scan.

### Buttons, read by hand

Correction: the scan did not find the pad routine. It is at bank 7 $C362, the same routine as in the Japanese version. It reads through the pointer `$0A`/`$0B` ($4016, or $4017 when it is player 2's turn). `$2E` = held, `$2F` = new presses, A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses are ordinary tests of single buttons.

### Leftover sound player

Bank 7 $FF38 and $FF56: Start plays the number from the list at $FF7E, Select takes the next entry (`$BF`). No call, jump or table that leads there was found.

### Result: not checked

The scan did not find where this game keeps the buttons, so nothing can be said about secret codes. The code has to be read by hand.
