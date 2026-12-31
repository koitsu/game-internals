# Ultima - Seija e no Michi (J)

Ultima - Seija e no Michi (Japan).nes

- MD5: ce4fd507ef40d7cb074e0b1b2cba7654
- SHA1: 31734807975bb307e7884e6e4cad344ee5b95e92
- SHA256: 2a8f60cfd47b77188697ec1faf90bc0804aea721d9da4a8b71d161368cf528fb

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $EFFE, RESET $FFDA, IRQ $FFDA.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F2C7. Buttons in `$F9`, `$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.

The American version, Quest of the Avatar, was read too and has no secret either (`usa/u-z/ultima-quest-of-the-avatar.md`).
