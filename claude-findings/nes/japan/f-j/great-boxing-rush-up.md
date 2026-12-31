# Great Boxing - Rush Up (J)

Great Boxing - Rush Up (Japan).nes

- MD5: c7638fbb3ec9ad6aaf8c6018ef3dfc85
- SHA1: a94f4a23dc6e336f1488120b79901fee1de05802
- SHA256: 53c59518dccaf14392490e4c534eaf5e6fe0ea3f83e6849c4b2d9e042323b00f

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D14F, bank 7 $D23D. Buttons in `$8E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
