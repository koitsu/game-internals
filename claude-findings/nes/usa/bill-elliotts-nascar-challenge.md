# Bill Elliott's NASCAR Challenge (U)

Bill Elliott's NASCAR Challenge (USA).nes

- MD5: 30a2ef8cb47be656088c101a26bf8166
- SHA1: 58c88df1d7c49f1df0aed2016952a8df4eac52aa
- SHA256: 8eb6381431117412400cabf3dfa5882a600db65751251e067f18f3fe74cb59f0

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E1AE, RESET $E000, IRQ $E3B4.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $E417. `$03A6`, `$03A7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.

### Reset

RESET compares `$1D`-`$24` with eight fixed bytes ($E05C) to tell a reset from switching on. No button is involved.
