# Momotarou Densetsu (J)

Momotarou Densetsu (Japan).nes

- MD5: 637bd350bdbe2658509a3e2a863d2a0e
- SHA1: 2b3982477aa371593aea086a6e9a0c0aa0cdb9df
- SHA256: 48f8394c22f67b8c042459accaae771c8d13a92a2b70ccf5792f60523ef8fc76

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C17A, RESET $C0EA, IRQ $C1E3.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C4B1. Buttons in `$1F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The controllers are read at bank 15 $C4B1; `$1F` is both controllers together. The places that were read are yes/no menus. The password was not looked at.
