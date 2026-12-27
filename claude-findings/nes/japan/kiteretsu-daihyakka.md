# Kiteretsu Daihyakka (J)

Kiteretsu Daihyakka (Japan).nes

- MD5: 1a04e7bdbe535bd0386199086af64c61
- SHA1: aa5a6dea2ded4103faf2c8f3dc9b6d89cf9aa8a8
- SHA256: 2ab18937140c7581e1e1d66d2af2a56ccb944d474879399ac810cceed730f2fe

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C23F, RESET $FFD5, IRQ $FFD0.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $D863. `$26`, `$27`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
