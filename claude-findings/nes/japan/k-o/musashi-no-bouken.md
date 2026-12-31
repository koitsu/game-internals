# Musashi no Bouken (J)

Musashi no Bouken (Japan).nes

- MD5: 661c3ab77d5e8445f950976c6ad6be48
- SHA1: e0cd904fa7cad0f93c9086f5c1dd4914b8a386b2
- SHA256: 191fa411d3d653a22fa04903e96a1e3e99c54af051faed123e6086bbc80ddf91

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $74D0, RESET $C000, IRQ $C000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 3 $BCD3. Buttons in `$6B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison at bank 0 $BF1F is a mark of 8 bytes in the save RAM.
