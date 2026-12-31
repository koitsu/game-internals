# The Bard's Tale (J)

Bard's Tale, The (Japan).nes

- MD5: 9a2fcd332f9403135eb0386ffc9cf11b
- SHA1: b850f90c64d5af520ac54ef2b2a850b8cf63ae8b
- SHA256: 8b1cf7e84664cc63eabd71cc422582ffd9406fe24af0dcde7afae1abd1ff1e5d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C3C3, RESET $C000, IRQ $C000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E972. Buttons in `$03BC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd places are ordinary: Start skips the text of the opening (bank 14 $84A2), the rest are menus.
