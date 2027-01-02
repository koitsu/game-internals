# Super Arabian (J)

Super Arabian (Japan).nes

- MD5: e9f74b80e8d8dcc12626736ad28ebdd6
- SHA1: 2679269ca26e89ca0f546ca156d804afc7735faf
- SHA256: ded5347d6c3e3b40eefc3513f8048295db00a2cb09a06834ce6d8105b5d98c68

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $8141, RESET $8000, IRQ $81FD.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

The controllers are read at bank 0 `$CF17`: `$F2` now, `$F4` one picture before; `$F3` is controller 2. `$F0` and `$F6` are the copies for the player whose turn it is ($CED7). Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A and B on the title change the level from 1 to 7 (`$49`, `$C8DC`-`$C8F7`); the title shows this openly. `$D061` tests Start and Select, one at a time.

The word SECRET is part of a text of the game, THE SECRET LETTER OF LEVEL (`$C39A`), not of a hidden thing.

Other places: `$C0BD` waits for a button, `$C7C5` is the title (Start and Select), `$D074` is Start for the pause, and the rest moves the hero.
