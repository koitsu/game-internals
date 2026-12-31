# Wheel of Fortune Featuring Vanna White (U)

Wheel of Fortune Featuring Vanna White (USA).nes

- MD5: 9345303fd1d3491d2eb6b944f2a66bae
- SHA1: 0b95d37d4cf40d5cb55ac989671715abd058e0a5
- SHA256: 13d81578cc8efdac6bc8d8a3c08607503c1e7a0db41c1a67ee2f51470892b782

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $8472, RESET $FF95, IRQ $FFA4.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 6 $B0FE. Buttons in `$060B`, `$0610`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.
