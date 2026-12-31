# Win, Lose or Draw (U)

Win, Lose or Draw (USA).nes

- MD5: cfacbe8ea58761e19d1922644164231c
- SHA1: e9eea8bfe08563618f359c0fee16ddb9b4609704
- SHA256: 58dc31354eac101359b5ddc5afc96d8c0fe89ca43488c599d40fcf28a6387ad9

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $EC40, RESET $FF00, IRQ $EDA7.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $EC7D. `$B4`-`$D7`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
