# Hogan's Alley (World)

Hogan's Alley (World).nes

- MD5: b60d3d6efc684722d214f0e7dd70fbfa
- SHA1: 12b0564567cc57c58af2b03c69186e1ba9c2886f
- SHA256: 447e6cfa11b954ba542bec62fd4178ffe971e8091e8e07658a18e0f28f107742

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C088, RESET $C000, IRQ $C000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C292, bank 0 $CF3E. Buttons in `$16`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. They are menus, starting and pausing.
