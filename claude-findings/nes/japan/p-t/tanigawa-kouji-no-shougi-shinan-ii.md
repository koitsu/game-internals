# Tanigawa Kouji no Shougi Shinan II (J)

Tanigawa Kouji no Shougi Shinan II (Japan).nes

- MD5: 8fce2ababd0be3eefc0b440a6c1a9d2c
- SHA1: bbaecad28b6dc1e8e8173cc95c6814afa796b06f
- SHA256: d9d6b0dee96454914373dcb5eb6dfb15569f06402b23f167d21c778d1c0e5374

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $8200, RESET $FFB0, IRQ $FFD3.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8BA7, bank 3 $AB3B. Buttons in `$C4`, `$C5`, `$C6`, `$C7`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. The disk version of this game reads the controllers in the same way.
