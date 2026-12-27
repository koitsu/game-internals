# Metal Max (J)

Metal Max (Japan).nes

- MD5: 9f2283f41b025aa80982fe470f5e825e
- SHA1: f572565ed3ff22ea8cfa8fa133d4259075d87506
- SHA256: 8e60036a93b448a4bdf848efe423d1a678f11e7fa21a8d3a8bade64c8d4fc88e

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A map viewer of the developers is left in the game, but it cannot be reached.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $D144, RESET $FF3B, IRQ $D176.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $D100. held `$17`, new `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Unused code: map viewer with a hidden save

Bank 15 $DA72 shows a map that the D-pad scrolls; Select leaves it. Holding **B + Select** there would save the game into **save slot 2** ($DAE0, $E53D).
I found no call of this routine and no pointer to it, so it can **not** be reached in the game. It looks like a tool of the programmers.

### Result: no working secret button codes

There is no table of buttons.
