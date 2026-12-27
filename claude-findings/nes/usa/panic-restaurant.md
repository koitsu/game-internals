# Panic Restaurant (U)

Panic Restaurant (USA).nes

- MD5: 3b542ed0abcc48beba412063123545bb
- SHA1: 6bb496fe99658397f44afc7a6ed9ff90a2323a2e
- SHA256: 16360786c85cfd24b263beb9a7a390ef3a0ea2de396b09f654f1441b5f6f99ab

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FA53, RESET $FF70, IRQ $F204.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $F841. `$00`, `$01`, `$1E`, `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
