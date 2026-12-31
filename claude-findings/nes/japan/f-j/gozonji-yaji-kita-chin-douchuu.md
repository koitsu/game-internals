# Gozonji - Yaji Kita Chin Douchuu (J)

Gozonji - Yaji Kita Chin Douchuu (Japan).nes

- MD5: bdd15fac92d789d8ec59a6484e90db5b
- SHA1: 7c5e655ffcbe3e4b265d75a575afca79cd9f56ad
- SHA256: 514bbef0bd9d74a86e488c220e6d296367aa031cc0451227047b02578243896e

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $CC5F, RESET $FFF3, IRQ $CC38.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $90B6, bank 15 $D0B6. Buttons in `$06`, `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
