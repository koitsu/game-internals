# Wizardry II - Llylgamyn no Isan (J)

Wizardry II - Llylgamyn no Isan (Japan).nes

- MD5: ae8dea041250898a6a496156f38c94a5
- SHA1: 410e3f31b1f00a39e3ed08d2aa3aafd355aeeb31
- SHA256: 5d1418c3cb73741162eec110667b7c30966eb2134513122d8bf26c4677dce427

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E08E, RESET $E05A, IRQ $E468.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$19` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The reads of $4017 bit 2 are for the Turbo File, a box from ASCII that stores saved games, not for a secret. The other places are menus.
