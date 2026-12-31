# Gomoku Narabe (J)

Gomoku Narabe (Japan).nes

- MD5: 7d7d0b4566ab46a0e8aae0a7f61f58f0
- SHA1: 96511c042a17d7dfe953992a3aeb1b3090053c87
- SHA256: 198189e8d000fd1c80c4cade4e784e1234144c73e72e60775fc3300242c86073

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C777, RESET $C700, IRQ $C809.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C852. Buttons in `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
