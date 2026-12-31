# Rollerblade Racer (U)

Rollerblade Racer (USA).nes

- MD5: 123e96427d60d55bfb603a71f8bf57e0
- SHA1: a127826d4ebf9339be9b20f550537d24b336f2a2
- SHA256: 2c762551be66c4616fbbc6485ef355e40e877d35b657d2f071b34cbdff0bbafd

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FD58, RESET $FB03, IRQ $FCAE.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $FEE7. `$24`-`$27`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
