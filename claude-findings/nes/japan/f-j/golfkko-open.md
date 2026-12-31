# Golfkko Open (J)

Golfkko Open (Japan).nes

- MD5: c26c95f0a89faec063c137c4950fcfb6
- SHA1: 89eadce251de53273ddff840bb52707b18ae47a7
- SHA256: e39937da56e1c5a345e1ec64ee3a8b1984a46855dfcc7c091489246b6e344c9d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 33, 8x16K PRG, 32x8K CHR. NMI $C0A8, RESET $C000, IRQ $C13E.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 6 $BCE1. Buttons in `$39`, `$00`, `$DB`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen. 6:$A846: Select counts `$05FB` from 0 to 2 when `$05FF` is set (0:$AD7B). It looks like a choice before the stroke; its meaning was not studied.
