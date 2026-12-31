# Little Magic (J)

Little Magic (Japan).nes

- MD5: f9aa870e455a3506ac7176df4dceeff2
- SHA1: 25f26418c40aac4f4fdd6ffca6ff18a6537b9b84
- SHA256: 2d2ba405ad6f5da52c9e4b66b301f5ac058cf57a5950ee9d1745cb8b1718386a

## Secrets

### More choices on the settings screen

1. Hold **A and B on both controllers** while you switch the game on.
2. Keep holding them for about seven seconds, until the title picture appears. Then let go.

The settings screen of the two-player mode is also used in story mode, where the cursor can only go to the battle mode and END. With this trick the cursor can go to every line in every mode: the kind of match, the money of both players and the sound.
The first line also gets a fourth value that you cannot choose otherwise.

The emulator showed that the switch is set and that the cursor can reach the extra lines. To get to the screen quickly, the test opened it by changing memory, not by playing up to it. What the extra settings do in a story game was not tried.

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
