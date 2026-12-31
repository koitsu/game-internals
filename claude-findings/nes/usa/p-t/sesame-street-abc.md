# Sesame Street - ABC (U)

Sesame Street - ABC (USA).nes

- MD5: 9bf115b849fef872baf33744a4ca42c9
- SHA1: 4234cff86cf8bbc1328e0e6ded38bae33535f1d4
- SHA256: eceb5f3d492289bae6ba8e9aa4043acc5f9ab4ce3a63b447599ab468da9018f5

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $94C6, RESET $EC53, IRQ $9372.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9666. Buttons in `$1E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison at bank 0 $AA7F compares three values with a table to find an entry; it is not connected with the buttons.
