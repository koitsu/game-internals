# Wheel of Fortune - Junior Edition (U)

Wheel of Fortune - Junior Edition (USA).nes

- MD5: 1d739541dd502a2becb5d9ae9042961e
- SHA1: aaf2397cf3d0080e89df096d2dc46a4e5f043f89
- SHA256: ea9fd35029afcf1444a670c20c2f23295ba3fa4b6c5a0f426da49b005c0095bb

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FC48, RESET $FF90, IRQ $FC5E.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $879E. Buttons in `$21`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.
