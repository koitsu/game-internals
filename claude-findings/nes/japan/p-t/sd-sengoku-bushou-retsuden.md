# SD Sengoku Bushou Retsuden (J)

SD Sengoku Bushou Retsuden (Japan).nes

- MD5: a35c2054e64f86d7c282d55147ef6d38
- SHA1: f2a77d9c6effb43d61e1bdcefbe7c89dccc53ab9
- SHA256: 250a7582c0616b2381b9c0956bcf51c3690ff1cab7daaff48203984e4fc5f22c

## Secrets

All codes are entered on the title menu (New game / Continue). Press the buttons one after another; nothing shows if they are right until the end. There are two groups with different beginnings.

The game does not compare a list of buttons but two check sums, so many other sequences work too. These are examples that were worked out from the code.

### See the ending

Press **Start, Start, Select, Select**, then **Left, Left, Left, Down, Down, Down, Down, Up**. The ending begins at once.

Confirmed: tried in the emulator.

### Strongest general

Press **Start, Start, Select, Select**, then **A, A, A, Left, B, Start, A, A**. Then choose your general as usual. By the code all values of your general and land become 100 or the maximum.

Partly confirmed: the emulator showed that the code is accepted. The values come from the code.

### Test menus

Press **Select, Select, Start** (7 times), then **Up, Down, Select, B, Left, Start, Right, A**. By the code the game then asks for numbers at several points, so that you can choose events and take money freely.

Partly confirmed: the emulator showed that the code is accepted. The menus were not seen.

### The name of a maker

Press **Select, Select, Start** (7 times), then **Left, Right, B, B, B, Down, Down, Start**. "K NAKAMURA" appears at the bottom of the title.

Confirmed: tried in the emulator.

### Unknown

Press **Select, Select, Start** (7 times), then **Start, Left, Start, Left, A, A, B, Left**. The emulator showed that the code is accepted. By the code one more message is shown later in the game; which one was not found out.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CCB9, RESET $FE00, IRQ $FF26.

Status: **read in the code; tried in MesenCE.**

`$46` held, `$4A` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 4 $8188 is the title menu. Start adds one to `$032E` while `$032B` is 0, later to `$032D`; Select adds one to `$032B` while `$032D` is 0. `$032B` = 2 with `$032D` = 7 opens the first entry ($8271), with `$032E` = 2 the second ($8338).

Each entry reads 8 buttons: `$0780` = sum of the button values, `$0782`/`$0783` = check sum: value XOR button, doubled, plus the old value.

| `$0780` | `$0783` `$0782` | Entry | Result |
|---|---|---|---|
| DB | 04 6C | 1 | text at $832E on the title |
| FF | 02 DC | 1 | `$03CF`: menus at bank 1 $8552 to $87B3 (a number 0 to $6E at $85A1, money at $8674), bank 4 $93B0 |
| 66 | 04 ED | 1 | `$0331`: message at bank 1 $87A5 |
| D2 | 02 3F | 2 | `$0330`: bank 7 $C6CA sets the values of the general to $64 or $FF |
| 1E | 02 00 | 2 | $C37F, the ending |

FF is the sum of all eight buttons, so each is pressed once in that code. Between 28 and 100 sequences of single buttons fit each line (`work/sdsengoku.py`).

### Test notes

Every sequence above gave the right sums. The name and the ending were seen; `$0330`, `$03CF` and `$0331` became 1.
