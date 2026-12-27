# Rockman (J)

Rockman (Japan) (En).nes

- MD5: 31b6014705c24cc87dde2273278f1cd0
- SHA1: a62f997da28e2776dc4fe7b6a32f9179e971e4c0
- SHA256: 52809f9ff1bee18dbdb16749e026597cceabb46a960155e3f4776d618d9dbc9a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D4A8, RESET $C008, IRQ $C008.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $D599. `$18` new, `$14` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

This is the Japanese version of Mega Man.

### Result: no secret codes found

### Leftover

Bank 5 $95A2 tests a button with `and #$00`, which can never be true. The American version has the same line.
