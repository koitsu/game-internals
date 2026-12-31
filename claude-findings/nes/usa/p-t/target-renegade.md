# Target - Renegade (U)

Target - Renegade (USA).nes

- MD5: 772a08465bd10363e7d23e9344da5718
- SHA1: 257d4a88c03ea3ed373c7e188cdae981a26ed00b
- SHA256: 0c61a80dfcaacfa2b36a4f89ae9fa185b10a823fdca585aa8d23978191546265

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF00, IRQ $FFA6.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F1EA. Buttons in `$81`, `$82`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The comparison at bank 3 $8A85 is between the score and the high score.
