# Gemfire (U)

Gemfire (USA).nes

- MD5: 7a2d2a0cd2980bcca03cbf170375bdf9
- SHA1: 1f4d3e6edda3517bc836d9e275f1e725440a5587
- SHA256: b46a7b5fb2cac3b55b4d0e6b9617e27358a2412b1c99df37723d463dc1f72110

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 5, 16x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F9C1. Buttons in `$95`, `$96`, `$97`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The pad routine is at bank 15 $F9B4 (`$95`, `$96`). Most of the game is written in Koei's own command code, which was not read.

### Other region

The bytecode of the Japanese version, [Royal Blood](../../japan/p-t/royal-blood.md), was taken apart and all its button checks were read: no secret. That was not done for this version.
