# Tetsudou Ou - Famicom Boardgame (J)

Tetsudou Ou - Famicom Boardgame (Japan).nes

- MD5: 4ce65cbd37e9d36c3cb7050bcba4a3fc
- SHA1: af8f624e1ca5bb40f2b5f9c927b713308807302f
- SHA256: 1ae4a08afe3680b94133af9106680ea9f1e886184e509c6cc91325212bf9160f

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8135, RESET $8000, IRQ $830B.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 0 $8419. `$13`, `$14`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
