# NES Open Tournament Golf (U)

NES Open Tournament Golf (USA).nes

- MD5: 470b2ca8693a3b96cbca32a189853fd8
- SHA1: 53b47f2b68c353afbc822baee0a9172eb16e38af
- SHA256: d32010cdef7e07a4b23201b92576c06499992ae55a2c048d4ff2396ad8b12575

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $D2BF, RESET $FFF3, IRQ $CD73.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D127. Buttons in `$28`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The pad routine is at bank 15 $D11B: `$14` held, `$16` repeated, `$18` new. For the Japanese version see [Mario Open Golf (J)](../../japan/k-o/mario-open-golf.md).
