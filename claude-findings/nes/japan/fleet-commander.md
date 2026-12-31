# Fleet Commander (J)

Fleet Commander (Japan).nes

- MD5: 389a46e1befd0a637907e3eb9c7d77c4
- SHA1: 743bea57020860c4f7bb162d13c3264edace6102
- SHA256: 02a25d3c49d3dd777b49faffa537d5a076a2c183b8616c74f203374be6d87d43

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $F735, RESET $8092, IRQ $F935.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$4C`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The reads of $4017 bit 2 are for the Turbo File, a box from ASCII that stores saved games, not for a secret.
