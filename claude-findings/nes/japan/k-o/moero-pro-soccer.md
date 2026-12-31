# Moero!! Pro Soccer (J)

Moero!! Pro Soccer (Japan).nes

- MD5: dc8160f3c20a79d86ca5932f249aec75
- SHA1: 22b8851a54a245ce5615de91eda0eab4eb5bcb8b
- SHA256: b5391f654dc46e1182c41c14941f7271b3643e7e9f5fbaf9b451079aed760353

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 92, 16x16K PRG, 16x8K CHR. NMI $07FD, RESET $8001, IRQ $FFF9.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $840C. Buttons in `$00`, `$57`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
