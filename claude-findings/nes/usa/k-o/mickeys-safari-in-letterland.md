# Mickey's Safari in Letterland (U)

Mickey's Safari in Letterland (USA).nes

- MD5: 19409edf48297c3aaba373fc5ba38240
- SHA1: 001b2772e2f6a060015743cd98365abe3f62f795
- SHA256: 108b45c686f7b00f9270cf751f319a53b41c771d359c4fb0ef794481169607a4

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E087, RESET $E000, IRQ $E084.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E439. Buttons in `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.
