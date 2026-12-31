# Radac Tailor-Made (J)

Radac Tailor-Made (Japan).nes

- MD5: 2eb5302386181d47b6042a4670a01183
- SHA1: 41ae68b359399a802084eab421ba69c7a2da9064
- SHA256: 4b10eac8f2c8707e991c87df796f7bfe85bd40e184b71104ab7c802b8fdcda72

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C003, RESET $C000, IRQ $C006.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C49C. Buttons in `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
