# Mizushima Shinji no Daikoushien (J)

Mizushima Shinji no Daikoushien (Japan).nes

- MD5: 00ecdb10911900b3cedbf77a14fc3c4a
- SHA1: e692b7d11b908a5a71a5fb28713002ff1e9f83b6
- SHA256: f480e33ec3a131a64ee58864e2d117401d629e7d85814ebbff65c689146fe757

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $E86B, RESET $FFD8, IRQ $E889.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F172. Buttons in `$0A`, `$34`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
