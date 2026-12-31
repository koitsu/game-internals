# Tantei Jinguuji Saburou - Toki no Sugiyuku Mama ni (J)

Tantei Jinguuji Saburou - Toki no Sugiyuku Mama ni (Japan).nes

- MD5: 6a0a2a66193e798179586b926f721586
- SHA1: 2b6e71ff53425778d5893aefa1478db94c41afa3
- SHA256: 23f59c107d43361515a2e17d8ca91d8e37443e076a726d96b4bc8001d71c826d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D196, RESET $D004, IRQ $D1F0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at bank 7 `$D184`: `$00` held, `$06` new, `$02` new with repeat. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
