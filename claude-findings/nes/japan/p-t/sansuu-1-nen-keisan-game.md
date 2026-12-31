# Sansuu 1 Nen - Keisan Game (J)

Sansuu 1 Nen - Keisan Game (Japan).nes

- MD5: 5df859cc8c1b86d7d5868f61eefd54d0
- SHA1: 381ce9a693c946a400f9539a5a3f715d29734411
- SHA256: 64981dc51f7d52df79ce26e468ed1525ebf4ce77791dfc434604c929ad88cc6a

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $AC45, RESET $8000, IRQ $805E.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $AEFE. Buttons in `$64`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The lists at bank 0 $948A are places on the screen where something turns, the counting moves a figure.
