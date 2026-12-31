# Kujaku Ou (J)

Kujaku Ou (Japan).nes

- MD5: 8ff50ea37da5c0de89cafaaeea63b327
- SHA1: b3bb0dd1bf15662f42eab636d3e1e1b9956c5fa3
- SHA256: cb9a75cae2dc1196257006dc56d52ada1861e754e25e0da4be27123f45827b29

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FF00, IRQ $FF00.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D161. Buttons in `$F9`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
