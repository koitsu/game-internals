# Little Magic (J)

Little Magic (Japan).nes

- MD5: f9aa870e455a3506ac7176df4dceeff2
- SHA1: 25f26418c40aac4f4fdd6ffca6ff18a6537b9b84
- SHA256: 2d2ba405ad6f5da52c9e4b66b301f5ac058cf57a5950ee9d1745cb8b1718386a

## Secrets

### More choices on the settings screen

1. Hold **A and B on both controllers** while you switch the game on.
2. Keep holding them for about seven seconds, until the title picture appears. Then let go.

The settings screen of the two-player mode is also in story mode: open the menu, choose **ETC** (その他), then **設定**. There the cursor can normally only go to the battle mode and END. With this trick the cursor can go to every line in every mode: the kind of match, the money of both players and the sound.
The first line also gets a fourth value that you cannot choose otherwise: **CPU たい CPU**, the computer against itself.

### Let the computer play against itself

1. Do the trick above.
2. Start a game and choose **対戦モード**, then a scenario.
3. On the settings screen go up to the first line and press **A** until it says **CPU たい CPU**.
4. Go to **END** and press **A**. Now both sides play without you.

This works in story mode too, on the screen 設定: the computer then moves your side of the story. When a fight begins, the game waits until you choose オート or マニュアル. You can also raise your money on this screen.

The emulator showed the switch, the fourth value (without the trick there are only three) and a game in which the computer also played for player 1. In that last test the fourth value was written into memory. In story mode everything was done with the buttons alone: the money of player 1 went from 200 to 210 on the screen, and after CPU たい CPU the computer ended turn 1 and moved the units of player 1 in turn 2 without a button, until the first fight. Without the trick the game waited in turn 1.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C171, RESET $FF8E, IRQ $C1A9.

Status: **read in the code; tried in MesenCE.**

Buttons: `$2D`/`$2E` held, `$33`/`$34` new, `$32` new of the current player. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- 16K bank 4 $8796 (runs at $A796): after the company screens, `$2D` AND `$2E` (held buttons of both controllers) must be exactly C0; then `$0303` = 1.
- Bank 4 $9309 (runs at $B309): the cursor `$21` may only stop at 3 and 7, unless `$0303` or `$6D80` (two-player modes) is not 0.
- Bank 4 $9342: the limit for `$6D84` comes from a table with `$0303` as index: 3 or 4 (bytes at bank 4 $93F9).
- Bank 5 $87BB: with `$0303` = 1, Select held during a short wait sets `$6D84` to 0. The mask table (bank 5 $87DB) is 00 without the switch.
- The screen is game state 17 (hex) in `$43`; the menu table at bank 7 $DB8F leads to it.

### Seen in MesenCE

`$0303` = 01 with the buttons held, 00 without. State 17 was forced by writing `$43`. With the switch the cursor went 7, 6, 5, 1, 0, 4, 3; without it only 7 and 3.

Seen in MesenCE (31 December 2026): in 対戦モード the first line changes with A: 1P たい 2P (`$6D84` = 0), 1P たい CPU (1), CPU たい 2P (2) and, only with `$0303` = 1, CPU たい CPU (3). With `$6D84` = 3 written on the settings screen the first side bought units and ended its turn with no button pressed. With 1 the game waited for player 1 for more than 1500 frames.

Bank 5 $B0EC puts bit 0 of `$6D84` in `$6D93` (player 2 is the computer) and bit 1 in `$6D92` (player 1 is the computer).

Seen in MesenCE (31 December 2026): story mode 魔道士の陰謀, 設定 opened with the buttons (`$43` = 17). With `$0303` = 1 A on the line よさん changed `$6D85`; A on the first line gave `$6D84` = 3. After END the other side had its turn at once; in turn 2 the units of player 1 moved with no button pressed. At the first fight $B0EC set `$6D92` and `$6D93` to 1, and the choice オート / マニュアル stood still for more than 1200 frames. With the trick but `$6D84` = 1, and without the trick, turn 1 was still there after 2800 and 3900 frames.
