# Infiltrator (U)

Infiltrator (USA).nes

- MD5: aff008665bbfb28bb1241fc7f8d6b63c
- SHA1: 26b481b98f8b8bc593c8954b596c7c82c65384d5
- SHA256: aa33eeb51c3a9d34d97fb95047a3102130059f0bd31d7354f72b416089b955d8

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F6A5, RESET $F70D, IRQ $F6F6.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F7E5. Buttons in `$00`, `$09`, `$0A`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The four short codes at bank 1 $967C (50.9, 20.3, 82.7, 27.4) are the radio frequencies of the missions.
