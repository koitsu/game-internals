# Sanrio Carnival 2 (J)

Sanrio Carnival 2 (Japan).nes

- MD5: 55846d03b532463464203b852e405d24
- SHA1: 7eb4107f2000d644c5dc107e9173a9512cd2049f
- SHA256: 9703e8e7791e1d9db77bb7c5f2086ca2ee9900c67332aea394e8137bc8d6ef2d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FCEA, RESET $FBC0, IRQ $FF46.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $FF53. Buttons in `$2E`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

"INIT" at bank 0 $99ED is a mark in the RAM.
