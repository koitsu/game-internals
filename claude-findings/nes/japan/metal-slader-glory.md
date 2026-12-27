# Metal Slader Glory (J)

Metal Slader Glory (Japan).nes

- MD5: 776140a96b14cb35f2ac545b1a7dcb55
- SHA1: cd35ea69d481aebd9ebeb6dd61a8226db9122a50
- SHA256: 936126ea727bce3e58ca3f511ffcdae71db0c9b376ced74f70d179f88dec3dd2

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

At certain moments of the story **Select** changes the background colour.

A pause and slow-motion tool of the developers is still in the game, but nothing was found that switches it on.

## Technical details

Mapper 5, 32x16K PRG, 64x8K CHR. NMI $E9C3, RESET $E94E, IRQ $F978.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 31 $E7BD. `$062F` new, `$062D` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

The game is driven by scripts.

| Where | What it does |
|---|---|
| Bank 31 $C539 | When a script allows it (`$A5` = 8), Select changes the background colour, up to 32 times |

### Leftover: pause and slow motion

Bank 31 $E156-$E19D: with bit 0 of `$A4` set, Start pauses and the directions run the game in slow motion. I found nothing that sets
the bit.
