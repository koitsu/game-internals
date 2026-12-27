# The Addams Family: Pugsley's Scavenger Hunt (U)

Addams Family, The - Pugsley's Scavenger Hunt (USA).nes

- MD5: 29cb63ee9d6ff211fa8f897730c02797
- SHA1: 68b052b56137ed9fec41223c1012daa1ab626fb2
- SHA256: 909da2d3a0ca190067f3a4844cbd45ac3a396a17acb24507149913cbae41616f

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C303, RESET $FF80, IRQ $C36C.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C155. `$D0`, `$D1`, `$CF`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. Every test is for one button, for a direction, or for any button at all.

### Reset

No reset trick seen.
