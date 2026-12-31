# Holy Diver (J)

Holy Diver (Japan).nes

- MD5: 975a4d99639579074efaa812acfdc486
- SHA1: 6c08b7994ffb7e3a182adc9b21b5ad8bde30f05a
- SHA256: 8922e61b7b5f5c62a56c5a03d473bd4342ba91ffb09130e42826e91b178b2e04

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 78, 8x16K PRG, 16x8K CHR. NMI $C067, RESET $C000, IRQ $C0CB.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C197. Buttons in `$42`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
