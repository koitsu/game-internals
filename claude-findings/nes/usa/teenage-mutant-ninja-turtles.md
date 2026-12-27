# Teenage Mutant Ninja Turtles (U)

Teenage Mutant Ninja Turtles (USA).nes

- MD5: 1ae34bcb5f9db9de417a9df5072f4620
- SHA1: 71bab66d5c63b12c1e2b8e7cfebfa4b88256929c
- SHA256: 15e112c3790add361157dfa42854c3159c956f72e6acd8fabc518615f1ce8525

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C3A3, RESET $FFD8, IRQ $C412

Status: **from code, not yet run.**

Pad routine: bank 7 $C50D. New $F5/$F6, held $F7/$F8. The game itself uses $30 (new) and $32 (held).
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $C59C, $C640 | Start, Select | skips the title screens |
| $C5FD | Start | starts the game |
| $CD5A, $CD9D | Start, Select | continue or end after game over |
| $CDE0 | Start | pause (the information screen) |
| bank 4 $A9E3 | Select | changes weapon |
| bank 4 $9D25, $A808 | A, B, D-pad | moving and fighting |
| bank 6 $A8B5-$AB62 | A, B, D-pad | driving the van |
