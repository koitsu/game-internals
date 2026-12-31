# Famicom Yakyuu Ban (J)

Famicom Yakyuu Ban (Japan).nes

- MD5: b4fe6d53b0011a380233f193b275afe7
- SHA1: e8db00aa760ce6f789050fabbbbc188860b87347
- SHA256: 3d3338018bf6b8b4b6e170665445ae7db3c09795f47ac782b3f17a9af83602cd

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C333, RESET $FF80, IRQ $C389.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C1FF. `$1C`/`$1D`, `$16`/`$17`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
