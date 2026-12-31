# Seirei Gari (J)

Seirei Gari (Japan).nes

- MD5: c2cafa01ec4b5f8f4e9912fd075ddfe4
- SHA1: 4e12e3cca303f5c06509ead3c0b79a2117714371
- SHA256: 1b78813efd0993ea64877f5e6e0b80d29b88306c54c6603e4134644751b50c1c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $CE29, RESET $C010, IRQ $CE9C.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FE82. Buttons in `$034A`, `$034C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The eight numbers at bank 15 $D664 are four points on a picture that must be chosen in the right order. It is a puzzle of the story.
