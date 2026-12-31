# Sekiryuuou (J)

Sekiryuuou (Japan).nes

- MD5: bc45ab06d8b86298f75fc12e2cb26be0
- SHA1: 09af9bfd37b349da459f8ea5755d03a0a4bcd3b5
- SHA256: 4b344994df1dc2caa2f3bed622f627d71b1e20d66f1f7a0a1ea207709bcd336d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F1C4, RESET $FFF3, IRQ $FFF3.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at bank 7 `$C35F`: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
