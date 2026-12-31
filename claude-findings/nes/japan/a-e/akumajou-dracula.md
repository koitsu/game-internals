# Akumajou Dracula (J)

Akumajou Dracula (Japan).nes

- MD5: 0ca641e3973edd1aca5f93fcc9c87e0d
- SHA1: 5d86e8144587903df90669dee1791917215719b9
- SHA256: 329e56851b1b173018e039b3bf4507b0449f8c196ccb7e136fd53a77b07c1b7c

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C078, RESET $C008, IRQ $C0E5.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C925. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The later cartridge version.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. Select and Start work the title screen (bank 6 $B5F3).
Like the [American version](../../usa/a-e/castlevania.md), the demo ends when all eight buttons are "pressed" by the recording ($B69D).

### Reset

No reset trick.
