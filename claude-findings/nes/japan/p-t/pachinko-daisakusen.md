# Pachinko Daisakusen (J)

Pachinko Daisakusen (Japan).nes

- MD5: cc2e4a95311891cd9a51d206ee1794f2
- SHA1: 8c5940f6cd2a88a3bbc104b677551372cd6c9a53
- SHA256: 564732741c36882904d29990e7854482f09b5d4633c3a14af2853c026ba88420

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFB0, IRQ $0000.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$1E` new, `$1F` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A routine that counts noise in the microphone ($C115) is there, but nothing calls it.
