# Super Arabian (J)

Super Arabian (Japan).nes

- MD5: e9f74b80e8d8dcc12626736ad28ebdd6
- SHA1: 2679269ca26e89ca0f546ca156d804afc7735faf
- SHA256: ded5347d6c3e3b40eefc3513f8048295db00a2cb09a06834ce6d8105b5d98c68

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $8141, RESET $8000, IRQ $81FD.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at bank 0 `$CF17`: `$F2` now, `$F4` one picture before. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A and B on the title change the level from 1 to 7 (`$49`, `$C8DC`-`$C8F7`); the title shows this openly. `$D061` tests Start and Select, one at a time.

The word SECRET was found in the program as text; no button code that leads to it was found.
