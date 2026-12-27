# Advanced Dungeons & Dragons - Dragons of Flame (J)

Advanced Dungeons & Dragons - Dragons of Flame (Japan).nes

- MD5: 7ac846792ac2e46b30c10a6219efc7ab
- SHA1: 926ee7592f45fd204a371f78600e7f37272e5143
- SHA256: ff9ca5fea895c846b8f38b1ac159fb689673d47a8208c38ec68c96a240c1c615

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C363, RESET $C000, IRQ $C000.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $CE0A. `$03A3` (held), previous `$03A4`. Controller 1 only.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. The game tests A, B, Select, Start and the directions one at a time ($86BB-$8780, bank 1).

### Reset

No signature in RAM and no reset trick.
