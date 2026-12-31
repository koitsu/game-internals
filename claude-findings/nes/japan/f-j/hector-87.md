# Hector '87 (J)

Hector '87 (Japan).nes

- MD5: 89fc3dcf4db9e9a3ab2c1c691b7ac16b
- SHA1: 0dbddb9c347c0a122adce09348b15c3d5b73e3ec
- SHA256: 29536f419a91cbdd93ee437339519f528eafdf0d028da801ba1c8f76e5beb02e

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $DB5E, RESET $D867, IRQ $DBA1.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D92A. Buttons in `$36`, `$37`, `$04C8`, `$04C9`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
