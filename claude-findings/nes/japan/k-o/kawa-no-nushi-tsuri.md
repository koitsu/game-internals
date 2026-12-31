# Kawa no Nushi Tsuri (J)

Kawa no Nushi Tsuri (Japan).nes

- MD5: 847288f5376ff7fcccffb0826a18f070
- SHA1: 8ad15b4d26610d164f19754e15f9afb8c1804796
- SHA256: b4c33fa5e2d7d55f6a8835abf7c61ea90675bce193c812556ae9b1439077648a

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C010, RESET $FFD0, IRQ $C000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E641. Buttons in `$07C0`, `$71`, `$72`, `$0734`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
