# Remote Control (U)

Remote Control (USA).nes

- MD5: d06faf6defb86ef170a508621c2c45fd
- SHA1: f756705faaf6ef246acc9dc768106fb7b8b34a5b
- SHA256: 676569b755176e1bad3973f376ed387f60cb314d55f3e2aa32693217afb05d3f

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FD64, RESET $FF00, IRQ $EC22.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $ECBC. `$95`-`$9D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
