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

Press **Start, Start, Select, Select**, then **A, A, A, Left, B, Start, A, A**. Then choose your general as usual. The values of your general and land become 100 or the maximum.

Confirmed: tried in the emulator. Four values on the first page were 100.

### Test menus

Press **Select, Select, Start** (7 times), then **Up, Down, Select, B, Left, Start, Right, A**. Then start a new game.

Each of the six squares of the command menu opens another menu of six squares. Some of those squares are empty and normally do nothing. With this code they hold the test commands of the makers. Most of them first say これは てすとこまんど です (this is a test command). Counted from left to right, row by row:

| Menu | Square | What it does |
|---|---|---|
| 1 | 6 | a table of all colours |
| 2 | 5 | you go on as the next general |
| 3 | 3 | ends your turn at once |
| 3 | 5 | ends your turn, and an event with a text comes right after it |
| 5 | 3 | shows the pictures of all generals; Right and Left change the number, B ends it |
| 5 | 4 | nothing was seen |
| 6 | 4 | starts a random event (we saw a gamble with the monk Ikkyuu) |
| 6 | 5 | the GAME OVER picture |
| 6 | 6 | the ending |

Confirmed: tried in the emulator.

### The name of a maker

Press **Select, Select, Start** (7 times), then **Left, Right, B, B, B, Down, Down, Start**. "K NAKAMURA" appears at the bottom of the title.

Confirmed: tried in the emulator.

### Kenji Nakamura appears

1. Press **Select, Select, Start** (7 times), then **Start, Left, Start, Left, A, A, B, Left**.
2. Start a new game. In the command menu open the fifth square, and in the next menu choose the empty sixth square.

The game says なかむら けんじ とうじょう だお ("Kenji Nakamura is here!"). It is probably the same person as K NAKAMURA above. The other empty squares stay empty.

Confirmed: tried in the emulator. Without the code the square does nothing.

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
| FF | 02 DC | 1 | `$03CF`: test commands at bank 1 $8552 to $87B9, bank 4 $93B0 |
| 66 | 04 ED | 1 | `$0331`: message $16 at bank 1 $87A5 |
| D2 | 02 3F | 2 | `$0330`: bank 7 $C6CA sets the values of the general to $64 or $FF |
| 1E | 02 00 | 2 | $C37F, the ending |

FF is the sum of all eight buttons, so each is pressed once in that code. Between 28 and 100 sequences of single buttons fit each line (`work/sdsengoku.py`).

### Test notes

Every sequence above gave the right sums. The name and the ending were seen; `$0330`, `$03CF` and `$0331` became 1.

The commands start from two tables at bank 1 $811F (low bytes) and $8143 (high bytes), six for each menu; $855B is an `rts`. With `$03CF`: menu 1 square 6 $87B3, 2/5 $8619, 3/3 $855C, 3/5 $856A (`$6403` of the general = 1; this counter starts at 80, falls by 2 or more each time, and below 0 an event is chosen, bank 7 $D76B), 5/3 $85A1 (number 0 to $6E in `$03B9`), 5/4 $8552 (calls $C3D2), 6/4 $8651 (one result adds 100 to `$6200`, $8674), 6/5 $8580, 6/6 $8590. With `$0331`: 5/6 $87A5.

Seen in MesenCE (31 December 2026): a new game with each code, then each of these squares. Without a code menu 5 square 6 did nothing. The codes must be typed when the title menu is on the screen, so press Start once before if the opening is running.
