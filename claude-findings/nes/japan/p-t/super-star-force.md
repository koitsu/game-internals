# Super Star Force (J)

Super Star Force (Japan).nes

- MD5: 8c866fbeb5aa63ec94d4a4f38284c837
- SHA1: 1b168b514a1291ede70d11ace81a38db121727f2
- SHA256: 2a72925ccb71d4a56ce5b8bc805fe08bf85925570996e46648963598a8c1eb46

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C07A, RESET $C012, IRQ $C07A.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at bank 7 `$C0E4`: `$40` held, `$47` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.

The text "THESE SECRET" (bank 3 and bank 5 `$A7F3`) is the end of a story text ("TO REVEAL THESE SECRET"); no button code that leads to it was found. The code of the first Star Force (`japan/p-t/star-force.md`) was not found here.
