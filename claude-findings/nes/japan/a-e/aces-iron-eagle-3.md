# Aces - Iron Eagle 3 (J)

Aces - Iron Eagle III (Japan).nes

- MD5: a24d5e2a10c811f8a5bad4ae37cca9a0
- SHA1: 13b9e7ee332793c0ef4c35c4b6d0f9a1039c33df
- SHA256: 2c5073211c51afd0bab2ac12dcb5c3ad9d610f9c82693f76733e315054ab023e

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $E0F8, RESET $E03F, IRQ $E137.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $D4B7. held `$A2`, new `$A3`, released `$A4`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.

### Other checks

| Where | Buttons | What they do |
|---|---|---|
| in flight ($8000, bank 0) | A+B together | fire the special weapon, while some are left (`$0384`) |
| in flight ($A17C, bank 8) | Start | pause |

`$A2`-`$A4` are the bits of controller 1. A second controller reader at $A023 in bank 10 is never called.

### Reset

No signature in RAM and no reset trick.
