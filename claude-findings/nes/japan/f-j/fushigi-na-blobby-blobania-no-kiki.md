# Fushigi na Blobby - Blobania no Kiki (J)

Fushigi na Blobby - Blobania no Kiki (Japan).nes

- MD5: eb252d29e350c70a50d0c0615fe3b14f
- SHA1: 970134b2062ce5ced0b3e2b09b5d79f5a7d00f74
- SHA256: 3683866c9584e9c7e4f9e7c7840ec9865a626dd3c7e354a742eafc85bacbcd57

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C85F, RESET $FFBF, IRQ $C8C2.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $882B. Buttons in `$14`, `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen. The table at $C8F3 (used at $C905) holds waiting times of a menu, not buttons.
