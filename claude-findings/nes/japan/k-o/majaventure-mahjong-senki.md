# Majaventure - Mahjong Senki (J)

Majaventure - Mahjong Senki (Japan).nes

- MD5: da73b9d4cfe7df545e2ca8d883a3262d
- SHA1: 5458efbcb56e5a20545c87627df55bbe59cb85e1
- SHA256: 50acec919df2d616cab5d8d43a4c95c41287d576426c9a70f6df9ac492234a7f

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C19E, RESET $C000, IRQ $C1F2.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C342. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
