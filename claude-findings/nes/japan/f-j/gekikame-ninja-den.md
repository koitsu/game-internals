# Gekikame Ninja Den (J)

Gekikame Ninja Den (Japan).nes

- MD5: 596d216dca7493c0d599b86a51ab46dc
- SHA1: c4413d0f878515957e8458a60002a8b3cc680a2f
- SHA256: c19508560ea8ef3880f16eb383329adc3f936a8f832c4ed715f91994dd447939

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C3A3, RESET $FFD8, IRQ $C412.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C518. `$30`/`$F5` new, `$32`/`$F7` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Teenage Mutant Ninja Turtles.

### Result: no secret codes found

| Where | What it does |
|---|---|
| $C5FF, $CDFF | Start |
| $CDBC | Select |
