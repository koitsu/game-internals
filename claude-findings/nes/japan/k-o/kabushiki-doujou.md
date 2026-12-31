# Kabushiki Doujou (J)

Kabushiki Doujou (Japan).nes

- MD5: 590c9a2edffb48eacbc2f66105a72aed
- SHA1: 2ab9e1f567ee074edd7bcc8983c0b323bcc609a7
- SHA256: b5313d089b856e4ebc2b28827c256b4fe00094117e306693b6e44f396aa5ae14

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C105, RESET $FFD1, IRQ $C100.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C4C4. Buttons in `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
