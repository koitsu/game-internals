# Home Alone 2 - Lost in New York (U)

Home Alone 2 - Lost in New York (USA).nes

- MD5: 9b322f84556ee52233d5b9ca83f1efdd
- SHA1: 62668e95b3bf97571ee7067874bf525cc752462f
- SHA256: 151ca6786e5a107e2f1162674a09a53c0d4e55ac705b917141cc25f24102b3a7

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C121, RESET $FFDB, IRQ $C18F.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0493` held, `$0717` newly pressed; pad routine bank 7 `$C4DD`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Up uses doors and lifts, Select changes a view (`$0796`), Start skips the title pages.

Two leftovers: `$9C44` in bank 3 tests A, but both ways lead to the same place. `$9D0C` in bank 3 moves an object freely with the D-pad; no call to it was found in that bank.
