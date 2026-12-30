# City Connection (U)

City Connection (USA).nes

- MD5: 2ab7e59e74c5d83c435a74bb62b4f116
- SHA1: ecb70cafecdd774359f756d242007055d98d248a
- SHA256: d06104a064e774fa3e3a1571013c568bb354e09eb3966960d36b80f12b5096a1

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $838D, RESET $D000, IRQ $842E.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$1D`/`$1E` raw, `$19` current player. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
