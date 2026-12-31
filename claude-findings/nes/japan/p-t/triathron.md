# The Triathron (J)

Triathron, The (Japan).nes

- MD5: 7f68fc451727a6c1f410b4c1d592d46b
- SHA1: a5c590aa484beffa56606d394be6f86dc5327c3e
- SHA256: bbef1fb97a02992957d053d23a7ddb467ef248a233ab9338ebe2ce7353f9fcf1

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CD8A, RESET $C000, IRQ $C000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at bank 7 `$D1E7`: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
