# The Adventures of Rad Gravity (U)

Adventures of Rad Gravity, The (USA).nes

- MD5: c1c4ec5b61cd533c45a477c45cbfa7f4
- SHA1: 2457e899ac869f204418ac4544df3892c103ae5b
- SHA256: 50ede7c02c77753233f1729b20e12cf2829576be709e360feba6b344d00fa5f2

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $C0EF, IRQ $C0EF.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 6 $A448. held `$16`, previous `$17`, new `$18`. Controller 1 only.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.

The password screen ($9540-$9758) accepts a password only if its check sum is right ($9957). I found no fixed words that are accepted as an exception.

In places where gravity is turned round (`$C3` negative) the program exchanges Up and Down. This is part of the game.

### Reset

No signature in RAM and no reset trick.
