# Fighting Golf (J)

Fighting Golf (Japan).nes

- MD5: 20fe23d3be4116691cbba39b7a371f04
- SHA1: 32a90cfa0d6b3c58309a11d307761a4189ee894e
- SHA256: 80def3c06cbe3d74bc08a55cee493e651b89b2e7ff3c6517fca9fae316381090

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C079, RESET $C000, IRQ $C0B7.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C14C. Buttons in `$1E`, `$1A`, `$C3`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
