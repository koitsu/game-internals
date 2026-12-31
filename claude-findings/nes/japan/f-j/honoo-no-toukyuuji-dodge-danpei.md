# Honoo no Toukyuuji - Dodge Danpei (J)

Honoo no Toukyuuji - Dodge Danpei (Japan).nes

- MD5: 16413b12c9ea406f4102cab7f5d09a2f
- SHA1: c263ccc83c46f57cf097692f5d92a88377d939c5
- SHA256: df8f6134dcc0789bd0dc2dd478dadf0927f4545647a8dfde22bc9fffe3576586

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 69, 8x16K PRG, 32x8K CHR. NMI $E4AE, RESET $F767, IRQ $E47A.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E55D. Buttons in `$6B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
