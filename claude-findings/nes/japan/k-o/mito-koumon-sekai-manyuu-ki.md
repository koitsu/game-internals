# Mito Koumon - Sekai Manyuu Ki (J)

Mito Koumon - Sekai Manyuu Ki (Japan).nes

- MD5: 4e29c31571ad3baa299383941224700b
- SHA1: 928f9d938d68f76684a5ba931734511361b3c22b
- SHA256: 5e87111e195773bae72b11b94075ec1113167378b0d19b4470afb52ead52371c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 67, 8x16K PRG, 16x8K CHR. NMI $C0DF, RESET $C000, IRQ $C15B.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CF50. Buttons in `$0F`, `$00`, `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
