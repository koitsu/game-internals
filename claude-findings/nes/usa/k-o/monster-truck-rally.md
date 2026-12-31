# Monster Truck Rally (U)

Monster Truck Rally (USA).nes

- MD5: 3cfd9a95ff0720de970a13992bf742df
- SHA1: 8666e79f10d415cb4797c9b12d8c2a5750cb046a
- SHA256: d84cb9234382b032c500aca3246b97d23460a976b20a580ac6b259451a904b00

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C00B, RESET $B9A7, IRQ $B9A7.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 1 $DBD4. held `$02`, new `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.

The numbers 1 and 2 at $9C13 belong to the order of the races, not to a button code.
