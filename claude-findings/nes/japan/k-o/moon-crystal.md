# Moon Crystal (J)

Moon Crystal (Japan).nes

- MD5: 57f95b7133721ff32c5c5aaa10448f14
- SHA1: e2c69fcd38538ee38b7138a752936ec9fc827664
- SHA256: db3cf74d84b692c528761335563f7e8b02c8826f7d2e18adc4cb12bd6ffb8ab0

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C159, RESET $E010, IRQ $F000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D8F0. Buttons in `$17`, `$19`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
