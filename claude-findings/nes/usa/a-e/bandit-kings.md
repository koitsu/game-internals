# Bandit Kings of Ancient China (U)

Bandit Kings of Ancient China (USA).nes

- MD5: 0674af730456699f9311ffab36fa9528
- SHA1: 26d36212984585d95e01d807fef1d4b49d85693e
- SHA256: 2959b80b3f8197186a4865178c25839c98cb7afe87d46f8ad723228b8b130dfd

## Secrets

### Look at the ground under the units in a battle

1. In a battle, when a unit asks for its orders, press **B** to close the list of orders. Let go.
2. Press **B** once more. All units vanish from the map, and you see the ground that they stand on.
3. Press any button: the units are back. Any other button than B in step 2 only brings the orders back.

Tried in the emulator, in a battle between two small armies that we put into the game's memory (not reached by playing).

### The Debug menu (cannot be opened)

The game's text contains a command named "Debug" at the end of the command list, but the list always ends one line before it, and no button brings it up. The menu behind it is still complete, with five lines in Japanese: highest stocks for the province, a check of the game's data, the hostility of the leaders, a game without players, and a jump to the last month of 1126. The Japanese version, [Suikoden - Tenmei no Chikai](../../japan/p-t/suikoden-tenmei-no-chikai.md), has the same menu; there it was seen in the emulator.

### Jump to the highest or lowest number

When the game asks for a number and shows the limits, such as (10-250)?:

1. Press **Left** while the cursor is on the first digit: the highest number that is allowed appears.
2. Press **Right** while the cursor is on the last digit: the lowest one appears.

Not confirmed: this comes from reading the game's program. The Japanese version has the same program for this; there it was tried in the emulator and works.

### Nothing else

All ten places where the program looks at the buttons were read. The rest are ordinary menus.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 988 routines.

Mapper 5 (MMC5), PRG 16x16K, CHR 16x8K. NMI $F641, RESET $F500, IRQ $FFD6.

Status: **from code; the look at the ground was tried in MesenCE, the rest was not run.**

### Result: no secret codes found. One leftover, unreachable "Debug" command

The game logic is Koei bytecode, run by an interpreter in bank 15 ($E42A function entry, $E46E loop).
`claude-findings/nes/koei/koei.py` disassembles it; it recognised every instruction in all the bytecode functions.

Pad routine $F98E: held `$6E`/`$6F` (pad 1 / pad 2).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.
System call 15 ($FC8B) gives the bytecode both pads merged, so either controller works everywhere.

#### Every place that reads the pad

| Code | Buttons handled |
|---|---|
| lists and menus: bank 0 $8625, bank 3 $AC83, bank 5 $949A, bank 8 $850C / $8661 / $89EC, bank 15 $CCFB | A, B, four directions |
| map cursor: bank 4 $B9E5, $BAE2 | A, B, four directions and diagonals |
| hero data pages: bank 3 $8A2E | B, four directions |
| left/right choices: bank 5 $8E6A, bank 15 $CE3B | Left, Right |
| bank 0 $81C1 | A |
| bank 5 $953E (PRG offset $15520) | B: battle map without the units, until the next press |
| $C190 and its callers | any button (wait, or skip) |

(Addresses are the disassembler's; some of these 8K banks run at the other of $8000 / $A000.)

No check names Select or Start; they count only as "any button". Nothing stores or compares a sequence.

#### The "Debug" command

The text of the main command menu (bank 8, file address $9B20) lists 17 commands: Fight, Service, Make, Move, Ally,
Travel, Solicit, Hunt, Heroes, Organize, Train, Feast, Rest, Give, View, Other, **Debug**.

It cannot be chosen: the only call that opens this menu (bank 0 $B5CD) passes a fixed count of 16, and the
menu routine (bank 8 $85F2) neither draws nor selects past the count. The caller still has a check for
choice 17 (PRG offset $035ED): it sets `$7AB4` to 0 and starts the program part at PRG offset $0E003, and with 0 there
that part opens the debug menu ($0E4C8, texts at $0FB40). Its five functions are all there: $0E051, $0E099, $0E42D, $0E49D
and $0E4B8. (It was written here before that they seemed to have been removed. That was wrong.)

### Reset

$F500 sets up the hardware and always goes on to $E000. No press counter or warm-boot signature was found.

### The number input

Script routine $CC89 (PRG offset $3CC89), called through $CDF4 for questions of the form "text(lowest-highest)?". Left at digit 0 writes the highest number, Right at the last digit the lowest. B gives up. A number outside the limits starts again at zero. From code only. It is the same routine as in [Suikoden](../../japan/p-t/suikoden-tenmei-no-chikai.md).

### The look at the ground

Battle orders, PRG offset $121C8: if the list (order 19) comes back with -1 (B), order 20 is run, which is $15520. It waits until the buttons are let go and for a new press, and only for exactly B it draws the ground over all units.

Tested with `claude-findings/nes/koei/koeibattle.py BK` in MesenCE (1 January 2027): the records of two regions with five people each were written into memory, the routines at $03102 and $12157 made and ran the battle, and the buttons were pressed on the pad. The first B closes the windows, the second B takes the units away, A brings back exactly the screen from before. A instead of the second B only brings the windows back.
