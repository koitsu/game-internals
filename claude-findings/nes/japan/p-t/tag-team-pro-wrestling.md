# Tag Team Pro-Wrestling (J)

Tag Team Pro-Wrestling (Japan).nes

- MD5: c88b966e5dbc29d50804e43685a91db6
- SHA1: 5fd48cde590453d96eafd06771d776b2c7dfa8e3
- SHA256: 03c7c9d54c25c26e9696f028747ae4cf2f6d4b2773e5ea992e2e534d408347f8

## Secrets

### Start at a later match

1. On the title screen press **Up, Right, Down, Left, Down, Right, Up, Left, A, B**. These must be the first ten buttons you press. A mark appears on the screen.
2. Each press of **A** now raises a number, up to 99.
3. Start a game for one player. You begin at the match with that number. For example, after four presses the game starts with ROUND 4.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $FFCD, RESET $FD43, IRQ $FD43.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 1 $FE78. `$15`, `$16`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: a counter up to 99 on the title screen

On the title screen press **Up, Right, Down, Left, Down, Right, Up, Left, A, B** (table $AD6C). They must be the first ten presses.
After that every press of **A** raises a number with two digits (`$B3` `$B2`), up to 99, and a mark appears on the screen. With one player the number is used at the start as `$84`/`$83` ($AE1F),
where the game also chooses the opponents by it. So you can **start at a later match**, from code only.

Seen in MesenCE (26 December 2026): four presses of A set `$83` = 4 and the game began with ROUND 4 instead of ROUND 1.
