# Ai Sensei no Oshiete - Watashi no Hoshi (J)

Ai Sensei no Oshiete - Watashi no Hoshi (Japan).nes

- MD5: efa3dc32206a489b5b9d074f900b2ecb
- SHA1: 35be0cca23eccad1ccc437b8d3fc1a06d81f03e9
- SHA256: 25272a77adf2ae52088f5642e47f8d28925fed66f4dc0fa4a7f37af2ce9c3569

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 32, 16x16K PRG, 16x8K CHR. NMI $E8DF, RESET $E536, IRQ $EA37.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $C36E. `$39`, `$3A`, `$3B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. The game hardly uses the buttons by itself: they go through a small number of menu routines.

### Reset

No reset trick.
