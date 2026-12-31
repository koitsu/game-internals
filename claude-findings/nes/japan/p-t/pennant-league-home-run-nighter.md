# Pennant League!! - Home Run Nighter (J)

Pennant League!! - Home Run Nighter (Japan).nes

- MD5: 6d825f6c8f3a59c1228ae9b9cdba4893
- SHA1: 30b02626f7432213b828ab245d7b0335d7b5baf5
- SHA256: aec816a1d69f9c2de7f029d2c7a008bce1d0f349ed3e1a2ceca0651f1c26318d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C05D, RESET $FFD0, IRQ $C0AE.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D4CF. Buttons in `$C7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison at $D764 looks for HOMERUN NIGHTE in the save RAM, to see whether it holds a game. The tests of two buttons at bank 3 $BBDE, $BC54 and $BCCB are a direction together with B, for running to a base; bank 6 $8245 is A with one direction, for a throw.
