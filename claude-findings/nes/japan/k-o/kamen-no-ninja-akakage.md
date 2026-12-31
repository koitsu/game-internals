# Kamen no Ninja - Akakage (J)

Kamen no Ninja - Akakage (Japan).nes

- MD5: 9971d7c2cc6fc1cfc2c8b8a068268e6e
- SHA1: 2d9b39b264da4ac86438dcd78d8d002678cf577a
- SHA256: 2e9a1d7de3beeb9f62d1877908a643c239f3d27e93a543c3910dd2e78ed27abf

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C7B8, RESET $C000, IRQ $C905.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CCA8. Buttons in `$04`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
