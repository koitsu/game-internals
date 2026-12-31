# Karaoke Studio (J)

Karaoke Studio (Japan).nes

- MD5: 8419ed18c937a437a5da5bb1f5f1fdb6
- SHA1: c666dd2df23a2d70948fee0434bd243e8b2c87ff
- SHA256: d478c1262dae3079ee34574d61b6ceb55ac7093f358af2b4e2bdd6a9ce950b01

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 188, 8x16K PRG, no CHR ROM. NMI $C2DC, RESET $C1BA, IRQ $C311.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $ED38. Buttons in `$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
