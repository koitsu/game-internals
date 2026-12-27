# Takeda Shingen (J)

Takeda Shingen (Japan).nes

- MD5: deb64316962000e1327594f65b31f6aa
- SHA1: 2a790e1a910fd2502e6d688568c9b8c7163d565e
- SHA256: 2cfa8710660af475db768077698b5628eb2e1f839b89a8bfa46d626047498d5d

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C165, RESET $C028, IRQ $C028.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C142. `$03`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
