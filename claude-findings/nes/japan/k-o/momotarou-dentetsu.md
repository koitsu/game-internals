# Momotarou Dentetsu (J)

Momotarou Dentetsu (Japan).nes

- MD5: c1c707689f32316950b726c668a571eb
- SHA1: d05b3e5f047997e7be4a396f39d0e6bea70addb3
- SHA256: f06cacedb7552b25197ba49761b1359aa1e35726f620bd601216e4a9c8c20f13

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $C140, RESET $C097, IRQ $C1B6.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C4A3. Buttons in `$39`, `$36`, `$BA`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
