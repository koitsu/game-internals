# Hatris (U)

Hatris (USA).nes

- MD5: 27ff370e2071efb891e95be909874f11
- SHA1: b6a6d5b39044f35771564e6889a5371de42255a3
- SHA256: 4f748afce2d85c3af2f7f9bd19f5c36c276ca5b5e64f532c203855530d85e0a6

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C20B, RESET $C000, IRQ $C292.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 4 $8442. Buttons in `$9A`, `$98`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

3:$9140 and 3:$9E27 compare the time `$6CC8` with lists of moments in a scene. 7:$C410 is the mark AKIRA KOBAYASHI in the save RAM.
