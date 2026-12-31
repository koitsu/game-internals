# Mickey Mouse - Fushigi no Kuni no Daibouken (J)

Mickey Mouse - Fushigi no Kuni no Daibouken (Japan).nes

- MD5: 7e3a664caa9786fee2a05a2f2d396177
- SHA1: 4c25c0b3ae4d4bde0b7b72ff7b084592227b60fe
- SHA256: cb048cb34ff75ad0884d7e096162be332282d9aba21aa80ad2619054de88d3bd

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8003, RESET $8000, IRQ $8060.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8037. Buttons in `$57`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running. The word is KIKU, as in the American version, [Mickey Mousecapade](../../usa/k-o/mickey-mousecapade.md).
