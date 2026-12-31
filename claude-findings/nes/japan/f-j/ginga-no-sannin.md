# Ginga no Sannin (J)

Ginga no Sannin (Japan).nes

- MD5: e2486d2f635d473d50e60079b27adac0
- SHA1: c2ffe139e9be5cda99c16a56df56e74c6ec67795
- SHA256: 8ab41331f89612819f65099ad9a971ce967b8b78e0d822aa1bfd934ca737ac38

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $EF23, RESET $ED48, IRQ $EF9B.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 5 $BFD7. Buttons in `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
