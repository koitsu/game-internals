# Digital Devil Monogatari - Megami Tensei II (J)

Digital Devil Story - Megami Tensei II (Japan) (Rev 1).nes

- MD5: 6c4c978c393c25d339ff92033a3c9574
- SHA1: ee3bf7b6eff07316df1b4c7ee0fcb2c4989961c1
- SHA256: 0df2aa1e2434e4ba4ea68e0b051ff1873255eba7bc03196fb575e4658e2b2f81

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $F8BC, RESET $F800, IRQ $FE37.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $FCBF.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

All checks are for single buttons in menus and in play. Bank 9 $9BC5 compares with a list of the eight buttons; it only finds
out which button you pressed.
