# Racket Attack (U)

Racket Attack (USA).nes

- MD5: 0435ff52341c92b461a75a87e4e8d2b7
- SHA1: 71ef764c72f03b98747337d8c6b5c480f7ce4a0b
- SHA256: b7f82a5dea336fac0103cd7591c1d19096b8f95a0a8e8d8f99e2a8848f70d388

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $80AB, RESET $FFB0, IRQ $811C.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$70`-`$75`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
