# Marusa no Onna (J)

Marusa no Onna (Japan).nes

- MD5: 7bbf1c410ea57d53824202ff6bc8cac6
- SHA1: 4236b5c02cb2b61cf745a07074af48bf787acaab
- SHA256: e731872898fa66afeca1a22d85f287a38a79f1e073e4c21260bdb3eea07dfdb6

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F8A5, RESET $FFE8, IRQ $FFE8.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 5 $B23B. Buttons in `$36`, `$32`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
