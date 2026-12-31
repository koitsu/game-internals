# Twin Cobra (U)

Twin Cobra (USA).nes

- MD5: 074c907eec5dcbfd615bdf0cdd14be67
- SHA1: 64b0b78f246b335b27b1579790e45ebda7903561
- SHA256: 95f560d1bf887f6e3b33d5e7b00f1b795a1fb09b39a8166bb86faf076e4ca68f

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

Select once chose one of ten stages at the start of the game, but the makers cut the connection. It does nothing.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FF00, IRQ $51DF.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$3E`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $C3A2 tests Select, but both ways go to $C3A8 (`beq $C3A8`), which sets the stage `$5E` to 0. The part that would add 1, up to 9 ($C3AF: `inc $5E`), is never reached. The bytes are the same in Twin Cobra and Kyuukyoku Tiger.
