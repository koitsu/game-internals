# Superstar Pro Wrestling (J)

Superstar Pro Wrestling (Japan).nes

- MD5: ac543e46aa5447788c7aafe949fc3cd9
- SHA1: 41f1ae544164f93a0323925df68ee8242ef7f958
- SHA256: 6ab76e77c1e9fc80a28e37f3e586126c496fc841f644e8dc3a30214855ce1ea3

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $D312, RESET $FFD8, IRQ $D3F6.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at bank 7 `$DDB8`: `$F5`, `$F6` (controllers 1 and 2). Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
