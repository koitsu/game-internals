# Pachinko Daisakusen 2 (J)

Pachinko Daisakusen 2 (Japan).nes

- MD5: f4d5bcf8c593e6b5f7cfa9ce1ba445ef
- SHA1: 50a807eb3126c04821b1517ef69a3ad070e688db
- SHA256: 83170e7de8c7306405e8de09a1fa68b68b93b0f9fbca501537a6a4a6280fbc80

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFB0, IRQ $0000.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$1E` new, `$1F` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A routine that counts noise in the microphone ($C115) is there, but nothing calls it.
