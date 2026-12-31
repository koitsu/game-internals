# Kyuukyoku Tiger (J)

Kyuukyoku Tiger (Japan).nes

- MD5: 666b371bee3ea45e0a0e397bc424c298
- SHA1: 56a2710b809d0586453954e1050fb594c7fb8ef5
- SHA256: 0e3be51eda002aaaaf8232eedfcf74022fc9c22482712a7635b5d84352a2f015

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

Select once chose one of ten stages at the start of the game, but the makers cut the connection. It does nothing.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FF00, IRQ $51DF.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$3E`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $C3A2 tests Select, but both ways go to $C3A8 (`beq $C3A8`), which sets the stage `$5E` to 0. The part that would add 1, up to 9 ($C3AF: `inc $5E`), is never reached. The bytes are the same in Twin Cobra and Kyuukyoku Tiger.
