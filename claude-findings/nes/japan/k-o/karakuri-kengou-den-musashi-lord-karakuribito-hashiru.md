# Karakuri Kengou Den Musashi Lord - Karakuribito Hashiru (J)

Karakuri Kengou Den Musashi Lord - Karakuribito Hashiru (Japan).nes

- MD5: 12b1b20df451c47badafedd38788dade
- SHA1: 2259d034de8c908c13798c960ad70a473974d3a1
- SHA256: 9b2ab8b7007cd779aba5c6367f2f91e2fba1f22e2b3eb581872e8c8da3f9f360

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F5A1, RESET $F3BF, IRQ $01FD.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 4 $8035. Buttons in `$12`, `$10`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
