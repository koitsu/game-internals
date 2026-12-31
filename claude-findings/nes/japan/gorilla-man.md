# The Gorilla Man (J)

Gorilla Man, The (Japan).nes

- MD5: 2377df3f6909fa9fd858ab03791e8db9
- SHA1: b57f39e01414a95bb1bdc90c51e1c705d46173f9
- SHA256: 6df877425759c7c805e2e23a01f7bc0f79540dfc1b7afb3733480e39e2e6e516

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C106, RESET $FFB0, IRQ $C103.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$66`/`$67` held, `$64`/`$65` the direction as a number. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The tests for two values are the directions of a menu. Bank 31 $CB51 looks for a keyboard at $4017 at the start and puts the answer in `$86`, but nothing reads it.
