# Q-bert (U)

Q-bert (USA).nes

- MD5: 068cdc78f57cefbbe87c42d51180a116
- SHA1: 223f53b4f57cce7b855c010ed679459d3b802161
- SHA256: 91e80186d1ca638dcfd259706db07a74baf1fe304381b2de38a37118eac280cc

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $CAF5, RESET $CA85, IRQ $CB52.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $CC1D. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The buttons are in `$00`-`$05`, which the game also uses for other things.
