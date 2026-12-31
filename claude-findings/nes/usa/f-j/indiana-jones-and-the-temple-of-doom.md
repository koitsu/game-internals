# Indiana Jones and the Temple of Doom (U)

Indiana Jones and the Temple of Doom (USA) (Rev 1).nes

- MD5: 0cb9e9d7d15e6a21aed6afad9da37181
- SHA1: 68c5075364e6b060ac2f5074e22b38f8d506d918
- SHA256: 4e4e09694c63941a0f6867e2a0d4ad6488dfd41432c9668e5f3af0370f787b11

Indiana Jones and the Temple of Doom (USA).nes

- MD5: b9e41fadf7d23d170667c2f50e515bc5
- SHA1: 76109cf260425984284e0f2f39bbe2b3bf95d2f7
- SHA256: d12f502ad23c77f5cb14cf42cc1545f1dc3d19477a19a97fe5a1b6f767cb8fee

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $EC56, RESET $EBA4, IRQ $0000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C754. Buttons in `$0C`, `$0E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The place that the script had pointed out, bank 7 `$D074`, wants Up alone for four pictures (`$77`) before the hero does something. It is a normal move.

### Version: first release

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $EC56, RESET $EBA4, IRQ $0000.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Indiana Jones and the Temple of Doom (USA) (Rev 1).nes`.
