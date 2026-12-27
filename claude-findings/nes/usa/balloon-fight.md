# Balloon Fight (U)

Balloon Fight (USA).nes

- MD5: c58e5f600884aa7daadc1ea498f1df24
- SHA1: 49dd51d3dcdc7624b69798f472d4edc3874f3502
- SHA256: fa67d603ea17ef677e57b2d2e6b47c5d6de5721539f731a6a7062d22433fb3b3

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0 (NROM), PRG 1x16K, CHR 1x8K. NMI $C094, RESET $C000, IRQ $C0F7.

Status: **from code, not yet run.**

Pad routine $E768 (pad 1) / $E76A (pad X): held `$061C,x`, previous `$061E,x`, new presses in A.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

The pad routine has six callers. None compares input with a sequence or counts presses.

- Title $DAD5: Select changes the mode (`$3F`), Start begins.
- Demo $F31C: Select or Start leaves it.
- Game over $F378: Select or Start skips the wait.
- Pause $F477 / $F48C: Start.
- In play $E6FC: held buttons are copied to `$31,x`. Left/Right move; A and B flap.

### Reset

$C025 compares `$07FA-$07FC` with the text `HAL` ($C082). If it matches, the reset skips clearing the
score data, so high scores survive Reset. If not, RAM is cleared and `HAL` is written ($C06C).
This unlocks nothing, and there is no counter of Reset presses.
