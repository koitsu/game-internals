# Advanced Dungeons & Dragons - Hillsfar (J)

Advanced Dungeons & Dragons - Hillsfar (Japan).nes

- MD5: 8d1ad307fcdcfa3b337aba0f6d7f7bd1
- SHA1: 5b212ee25c75449e39fa97f982cc44a3068c358d
- SHA256: 839c7e73d0b6a01bb5582f3ba1f8300cd1da443dcec97c1b7ce66c70d5bfd8be

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FFD8, IRQ $FFD8.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $CF4A. `$3A`/`$3B`, copy of pad 1 `$3C`, microphone `$4C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. The combinations that exist are ordinary moves, such as Left or Right with A in the arena part ($8ABA, bank 11).
The microphone of controller 2 is read into `$4C`, but nothing uses it.

### Reset

No reset trick found.
