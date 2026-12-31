# Hyaku no Sekai no Monogatari - The Tales on a Watery Wilderness (J)

Hyaku no Sekai no Monogatari - The Tales on a Watery Wilderness (Japan).nes

- MD5: 9a78d905e14af510649a014076e1d16f
- SHA1: f4c83bb987295e64c61f784860751a300709e22a
- SHA256: 22c51c623f614db3bc65f8e33c5e3d01380a933115285f0dfba78b91036fccda

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C17A, RESET $FFDF, IRQ $FFDF.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 2 $8128. Buttons in `$24`, `$0367`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
