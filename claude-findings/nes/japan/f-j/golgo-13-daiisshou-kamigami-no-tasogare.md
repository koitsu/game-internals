# Golgo 13 - Daiisshou - Kamigami no Tasogare (J)

Golgo 13 - Daiisshou - Kamigami no Tasogare (Japan).nes

- MD5: 381d71d5ae9f5da6d48b8836a810952f
- SHA1: 40f3232a261d5706ce83900b56d372ede41a1c0b
- SHA256: e4ecead80d93509c5593380f9d62ba4906c82e26c702f0ab8636b6033b52c8b3

## Secrets

### Choose the act (two controllers)

1. Wait for the fourth picture of the opening, **Golgo 13's eyes** (about 42 seconds after switching on), and press **Start** there. The title screen opens.
2. On controller 2 hold **A + B + Up + Left**.
3. On controller 1 hold **A + B + Up** and press **Start**. Keep everything held on both controllers.
4. A number appears. **Up** and **Down** on controller 1 change it, **A** starts there.

Confirmed: tried in the emulator. (32 was tried.)

### Karaoke in the pause

1. Pause the game with **Start** in a stage where the pause shows Golgo 13's eyes, for example under water (number 40 of the act select). Where he walks through a street, Start does not open this screen.
2. The lines of a song appear one after the other. Sing into the **microphone** of controller 2. The song takes a little less than four minutes.
3. At the end you get points: **30 てん** means 30 points. Two noises are one point, and 100 is the most. With fewer than 20 noises there are no points.

In the American version this part is switched off.

Confirmed: tried in the emulator. 60 noises gave 30 points, and without a noise no points came. The most and the least number come from reading the code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C081, RESET $C000, IRQ $C081.

Status: **from code, compared with the American version, and run in MesenCE.**

Pad routine: the controllers are read at bank 1 $811B, bank 7 $C2F9. Buttons in `$010B`, `$08`, `$71`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Pad routine details and the act numbers: see the [American version](../../usa/f-j/golgo-13-top-secret-episode.md). The check is at the same place, bank 7 $FD7E: `$012A` = 3, controller 1 $1B, controller 2 $53.

Microphone: bank 1 $8101 counts changes of bit 2 of $4016 in `$0552` (up to 200) on every second frame. $83D8 sets the time `$0550`/`$0551` to $34/$34. When it runs out, $8084 calls $85BB: with `$0552` at 20 or more it prepares a number and text pointer $92AB. The American version calls an empty routine there. The code does not run during the opening (counted in the emulator).

Seen in MesenCE (26 December 2026): act select: number 32 shown, and A began at another place.

Seen in MesenCE (30 December 2026): act select, number 40 (`$14` = 5), Start: bank 7 $E620 opens the screen with `$FB` = 1 while `$14` is 3 to 6. 60 noises of 8 frames: `$0552` = $3C, $85BB and $85F0 ran at the end of the song and the text was 30 てん. Without noise $85BB ran, but not $85F0. $92AB is no text pointer: $92 and $AB are the two letters てん, put behind the number, which is `$0552` / 2. Numbers 32 and 38 have `$14` = 7 and no such screen.
