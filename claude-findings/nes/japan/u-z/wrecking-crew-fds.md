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

Confirmed: A + Right, B + Down, A + Up and A + B were tried in the emulator. The others come from reading the code.

### A longer demo

1. Leave the title alone until the demo begins, and count from its first screen, MARIO START!
2. Now hold exactly **A + B** on controller 1 and **Up** on controller 2.
3. On controller 2 change to **Down** after 26 seconds, to **Left** after 35 seconds and to **Right** after 46 seconds. Let go after 55 seconds.

The demo then goes on about half a minute longer instead of going back to the title.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **read in the code; tried in MesenCE.**

Buttons: `$18`/`$19` held, `$1A`/`$1B` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- DESIGN: $9438-$94B7; `$49` waits for the buttons to be let go.
- Demo: $8740 compares `$18` with $C0 and `$19` with a table of four directions, each time in one single frame, about 1368, 1746, 2612 and 2977 frames after the screen MARIO START! appears.

Seen in MesenCE (31 December 2026): B + Down gave grey walls, A + Right an empty board, A + Up bombs and A + B the board of the beginning. In the demo, with the buttons held as above, $8756 ran four times.
