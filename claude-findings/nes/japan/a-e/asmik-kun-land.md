# Asmik-kun Land (J)

Asmik-kun Land (Japan).nes

- MD5: 1accf8d9981641638741f14c3aadc540
- SHA1: d1901fd76cda65ef68812bdb592fd20d897f139a
- SHA256: 1042898be7f2f889e50c5503eaaea1d6a1143c91dec3b32b66d48757b9e2399a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C103, RESET $FFD0, IRQ $C106.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C34F. `$24`, `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
