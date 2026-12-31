# Legends of the Diamond - The Baseball Championship Game (U)

Legends of the Diamond - The Baseball Championship Game (USA).nes

- MD5: 3159fc44b4780d9d8cbdee0008000419
- SHA1: 8a2be81ee080791a3d63a76d879d2cc4d4a4c8fc
- SHA256: cb9fd69873ce3ce5e3dc07292201a914936351cca127f564f82d1a09db932c50

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E002, RESET $E100, IRQ $E005.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$49` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The counters at bank 5 $87B9 (A pressed 9 or 13 times) step through the players of a team. A + B at bank 3 $A1C8 is a control on the field.
