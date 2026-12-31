# The Black Bass (J)

Black Bass, The (Japan).nes

- MD5: 23483609cc4517382e4890f24c5d16d0
- SHA1: c95e3303909cd8d2e40e5e09d1b809527a186216
- SHA256: 308653c62a605c0fa726d0555bc7805b98e83b514bb78c4046378fe5a62e549d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C013, RESET $C010, IRQ $C010.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $AEEC, bank 6 $AB02. Buttons in `$20`, `$06`, `$07`, `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The name NAOKI is a mark in RAM that tells a reset from a power-on. The button variables that the script found are doubtful.
