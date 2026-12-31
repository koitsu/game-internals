# Kaguya Hime Densetsu (J)

Kaguya Hime Densetsu (Japan).nes

- MD5: e1b9a8a74b4c85bef1062aaa28140e23
- SHA1: 083ef41cd1660daf3d1a203d6c2a191ba749ac70
- SHA256: 92eaeed907033948bf17a1590242ba089bc941e986046fc9563cb03b7b619e3b

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FF1E, IRQ $51DF.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C1F8. Buttons in `$38`, `$5F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
