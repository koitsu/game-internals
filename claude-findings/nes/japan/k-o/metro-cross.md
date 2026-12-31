# Metro-Cross (J)

Metro-Cross (Japan).nes

- MD5: 54b5091a521ff99c78948395ca5c963f
- SHA1: c396ceb2c52e9dbc227c05f6a3e39f7c39c33547
- SHA256: 974ad23c1998f17c3d5c7f3232a8d1467207c0d3fbaa55f0503278beab9c4985

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 206, 2x16K PRG, 4x8K CHR. NMI $C876, RESET $C800, IRQ $0000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $C054. Buttons in `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
