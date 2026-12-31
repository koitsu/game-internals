# Star Gate (J)

Star Gate (Japan).nes

- MD5: 4f96a26d4c2bcf2fd2bfc27fcf8a6b6c
- SHA1: b048f540642399aa0679e049b76640c91e9a3152
- SHA256: af827734c3b05aa923c997d441524bd43f718f1bae703107b31a130a5041d861

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $D000, RESET $CAFA, IRQ $CAFA.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C45D. Buttons in `$19`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.

This is the Japanese version of Defender II. The hidden signature of its programmer (`usa/a-e/defender-ii.md`) was looked for here with a text search and not found.
