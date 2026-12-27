# Sanma no Meitantei (J)

Sanma no Meitantei (Japan).nes

- MD5: d7e8190c32e72c4e2445038d9d1b0b1c
- SHA1: 27b4bbb969d3f9b7ed6e8684f8bf065e2ba66566
- SHA256: e07c0a6a2142b251f95e2d1be8b379cbe2390ccbbf27cbb9b20b8f9a8e05cf88

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $C141, RESET $C082, IRQ $C082.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C457. `$17`-`$1C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
