# Bandit Kings of Ancient China (U)

Bandit Kings of Ancient China (USA).nes

- MD5: 0674af730456699f9311ffab36fa9528
- SHA1: 26d36212984585d95e01d807fef1d4b49d85693e
- SHA256: 2959b80b3f8197186a4865178c25839c98cb7afe87d46f8ad723228b8b130dfd

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The game's text contains a command named "Debug" at the end of the command list, but it cannot be chosen, and what it did seems to have been removed.

## Technical details

Mapper 5 (MMC5), PRG 16x16K, CHR 16x8K. NMI $F641, RESET $F500, IRQ $FFD6.

Status: **from code, not yet run.**

### Result: no secret codes found. One leftover, unreachable "Debug" command

The game logic is Koei bytecode, run by an interpreter in bank 15 ($E42A function entry, $E46E loop).
`tools/koeivm.py` disassembles it; it recognised every instruction in all the bytecode functions.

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
| bank 0 $81C1 / bank 5 $953E | A / B |
| $C190 and its callers | any button (wait, or skip) |

(Addresses are the disassembler's; some of these 8K banks run at the other of $8000 / $A000.)

No check names Select or Start; they count only as "any button". Nothing stores or compares a sequence.

#### The "Debug" command

The text of the main command menu (bank 8, file address $9B20) lists 17 commands: Fight, Service, Make, Move, Ally,
Travel, Solicit, Hunt, Heroes, Organize, Train, Feast, Rest, Give, View, Other, **Debug**.

It cannot be chosen: the only call that opens this menu (bank 0 $B5CD) passes a fixed count of 16, and the
menu routine (bank 8 $85F2) neither draws nor selects past the count. The caller still has a check for
choice 17 ($B5ED), but it only skips the normal command handler, so the debug function itself
appears to have been removed.

### Reset

$F500 sets up the hardware and always goes on to $E000. No press counter or warm-boot signature was found.
