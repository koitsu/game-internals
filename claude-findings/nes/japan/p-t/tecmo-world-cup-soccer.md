# Tecmo World Cup Soccer (J)

Tecmo World Cup Soccer (Japan).nes

- MD5: e9adf7b5457a586faabbe4cbf3d7bfdc
- SHA1: 3e179d97ab096c88e8858f39770c3ee6fd25d3bb
- SHA256: d84bb4172af75ec4ddcc39b1beee25c5824baf857543a8a54b81a637bbc8c74b

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 4x16K PRG, 8x8K CHR. NMI $C000, RESET $FFD0, IRQ $FFD0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 3 $C279. Buttons in `$24`, `$25`, `$45`, `$26`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
