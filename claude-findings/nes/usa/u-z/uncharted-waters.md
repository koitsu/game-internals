# Uncharted Waters (U)

Uncharted Waters (USA).nes

- MD5: fbc0b8844db48ab0fbf7825524f775ef
- SHA1: 1e455c5bdce08b971e911f2211744b9e434ba94d
- SHA256: 8534d65168c926deb601f12df524b686c77efb63b9c9ab01485ed1db91894a6f

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 5, 32x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500, IRQ $FF3E.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 31 $FA06. Buttons in `$9C`, `$9D`, `$9E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The pad routine is near bank 31 $FA06 (`$9C`-`$9E`). Most of the game is written in Koei's own command code, which was not read. For the Japanese version see [Daikoukai Jidai (J)](../../japan/a-e/daikoukai-jidai.md).
