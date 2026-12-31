# Mickey Mousecapade (U)

Mickey Mousecapade (USA).nes

- MD5: d634a9b11b464bc2a6c452baf5a57f3e
- SHA1: c37aa6acfcd64eb51e93e77881babc8c06779bee
- SHA256: 9fd557ada52750339c10c47347bb8a2d460efa1a4fd724ae08707275808883c5

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8003, RESET $8000, IRQ $8078.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $804F. Buttons in `$57`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running. The word is KIKU, as in the [Japanese version](../../japan/k-o/mickey-mouse-fushigi-no-kuni-no-daibouken.md).
