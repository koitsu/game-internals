# Tanigawa Kouji no Shougi Shinan III (J)

Tanigawa Kouji no Shougi Shinan III (Japan).nes

- MD5: 77034daa068b266002ddc713eb8cdc19
- SHA1: 55f434887db5d83e0940265c8bcd65136edf6e0d
- SHA256: 3c9476a4d3fbd93a4422457df7a3720b2f70996e5377fdb220e71cbfdc56980e

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $8100, RESET $FFB0, IRQ $FFD3.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $89F3, bank 3 $A032. Buttons in `$E0`, `$E1`, `$E2`, `$E3`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
