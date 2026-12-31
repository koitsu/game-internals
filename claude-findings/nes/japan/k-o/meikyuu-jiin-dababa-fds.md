# Meikyuu Jiin Dababa (disk)

Meikyuu Jiin Dababa (Japan).fds

- MD5: 1958859335b7a639684ab0a411468264
- SHA1: b7cb787ec7c22a5476551df289829a3726fb0b0a
- SHA256: 43ae94ccadb9ed0ad3e7a3d920e6de628c1c7804090420dd756832e578029cbb

## Secrets

### Watch the last scene again

1. Finish the game and wait until the ending says **PUSH START KEY**.
2. Hold exactly **A + B + Up**. The ending starts again from its beginning.
3. When you watch it for the third time or later, hold **Select** before PUSH START KEY appears. Below it a second line comes: **SEE YOU AGAIN**.

Confirmed: tried in the emulator. (The ending was reached there by hand, and so was the third time.)

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the disk system BIOS reads the controllers. `$F5` new, `$F7` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: watch the scene again

**At the end of the last scene (file 2, probably the ending) hold exactly A+B+Up** (file 2 $650F).

The scene starts again from the beginning. `$064A` counts how often you did it.

**From the second repeat on, hold Select when the scene reaches its last picture** ($64E0). The call `jsr $89A3` with $1F writes one more line (see below).

### Other checks

| Where | What it does |
|---|---|
| File 0 $811A | Title |
| File 0 $87D4 | Start pauses |
| File 0 $7EEC | Continue menu |
| File 7 $652C | A+Up is a normal way to control one enemy or object |

Seen in MesenCE (26 December 2026): the ending was loaded with the game's own routine ($8779, world number `$38` = 4, called by hand through the state table at $7DF7). At PUSH START KEY (`$0648` = 3) A+B+Up gave `$064A` = 1, and the scene began again; A+B did nothing. With `$064A` = 2 by hand and Select held, $64F0 ran and SEE YOU AGAIN stood below PUSH START KEY. It did not come without Select, nor with `$064A` = 1. So the call with $1F writes this text; whether there is a sound too was not checked. Start then saves the game.
