# Higemaru - Makai-jima - Nanatsu no Shima Daibouken (J)

Higemaru - Makai-jima - Nanatsu no Shima Daibouken (Japan).nes

- MD5: a1233b8a1fdb8be3a3a8a8617fe720f8
- SHA1: 0b48dbdfd8fc93de71f3abf2664ad675ddf51762
- SHA256: c52aa475af9a6370dd7652e6d0df82d7904bef5ffa09d010e83cdeb2b445e8c1

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0CF, RESET $C081, IRQ $C11F.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C397. Buttons in `$7E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
