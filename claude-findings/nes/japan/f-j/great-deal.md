# Great Deal (J)

Great Deal (Japan) (En).nes

- MD5: e65e59bdf4aad6071742023037ce4f3d
- SHA1: 85a21558103d919fb1e820927a462b255d88694d
- SHA256: 0a7ef9196b0aa4b599092a4a15f5f16a3209d24154f82fb0b3f902836a6e6982

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $F4B6, RESET $FFB4, IRQ $F4DF.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F8C5. Buttons in `$31`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running. The word is "Wani".
