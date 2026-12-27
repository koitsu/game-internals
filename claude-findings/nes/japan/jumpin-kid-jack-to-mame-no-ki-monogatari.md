# Jumpin' Kid - Jack to Mame no Ki Monogatari (J)

Jumpin' Kid - Jack to Mame no Ki Monogatari (Japan).nes

- MD5: fee5db421bb40747f0ed91945d835c49
- SHA1: 6773ef1a379ce5286737b63b216ee4100adbe221
- SHA256: 5e9c3827518ff83153f9cbe0af171a46f3563b434a7a4264d2e4a8d6ffec2264

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Unused test code of the developers is still in the game, but nothing starts it.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E5A1, RESET $E002, IRQ $E002.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9EF5, bank 6 $9EF5. Buttons in `$0323`, `$0327`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Leftover: a stage select screen with 33 entries (bank 7 $F1AB, bank 6 $BB04, states $60/$61 of `$0310`); the routine that starts it (bank 3 $860C) has no caller. On the title B + Select + Down is tested (bank 3 $84F9), but both results go to the same place.
