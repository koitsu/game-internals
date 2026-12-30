# Wrecking Crew (J) (disk)

Wrecking Crew (Japan) (Disk Writer).fds

- MD5: 10c9a2e2defb9364ba902e2b767aa36f
- SHA1: 312662fc1b5c4fcf3baa4097dd2a35472149e592
- SHA256: 7ac9adb2d08197c9b5eedc3a758b9657f56d5ff8a27c8f7842ffbd4602b07017

## Secrets

### Fill the whole board in DESIGN

In the editor for your own stages, controller 2 fills the board with one piece.

1. On the title choose **DESIGN**, then DESIGN again in the menu.
2. On **controller 2** hold exactly one of these pairs. Let go before the next one.

- **A + Right**: empty
- **B + Down**: grey walls
- **A + Up**: bombs
- **A + B**: the empty board of the beginning
- **A + Down**, **A + Left**, **B + Right**, **B + Left**: four other pieces
- **B + Up**: loads the stage of the game whose number is set, so that you can change it

Not tried yet: this comes from reading the game's code. It works in the cartridge version.

### A longer demo

While the demo of the title plays, hold exactly **A + B** on controller 1. On controller 2 hold **Up** from the beginning, then change to **Down** after about 16 seconds, to **Left** 6 seconds later and to **Right** 14 seconds after that. The demo then goes on instead of ending early.

Not tried yet: this comes from reading the game's code.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code.** Nothing was run.

Buttons: `$18`/`$19` held, `$1A`/`$1B` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- DESIGN: $9438-$94B7; `$49` waits for the buttons to be let go.
- Demo: $8740 compares `$18` with $C0 and `$19` with a table of four directions, each time in one single frame, about 957, 1329, 2187 and 2547 frames after the demo begins.
