# Crisis Force (J)

Crisis Force (Japan).nes

- MD5: 527d20fc46583fb034e8e53789fc6c0c
- SHA1: 91030a8ffc22be284eb6f8ebaec4ca9418871d96
- SHA256: 4fa8fd7f3b64799ba5696dfdb9447d44c7a58cce022a2f9367825bfc42eeecdf

## Secrets

### 16 ships

1. On the title screen with PLAY SELECT press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**.
2. Press **Start**.
3. The game shows 9 spare ships instead of 2. That is as much as it can show; you have 16.

Confirmed: tried in the emulator.

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $EAFD, RESET $EA80, IRQ $ED77.

Status: **from code; the code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $EC57. `$F8` new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 16 ships

**On the mode select screen press Up, Up, Down, Down, Left, Right, Left, Right, B, A, then Start.**

Bank 4 $BF14 stores the presses in `$8A` and $BE50 compares the last ten with the list at $BE6B. If they match, `$38` becomes 16.
When a game starts, `$38` is copied to `$68`/`$69`, one value for each player (bank 7 $CB0A, and $D038 for a continue).

`$38` normally starts at 3, and the option screen lets you choose only 1 to 6 (bank 3 $BCDD). So it is the number of ships.

Seen in MesenCE: the mode select screen is the title with PLAY SELECT. `$38` becomes 16 when Start is pressed, and the display in the game shows 9
spare ships instead of 2.
