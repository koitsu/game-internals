# Igo Meikan (J)

Igo Meikan (Japan).nes

- MD5: 7772c9462caa6f10feae0de53ee2af25
- SHA1: 7667c4a07835cb04b33bd1d4c61098164bee265d
- SHA256: f937d7d03f3aa4e7e88cb1b3198320102d13efd19c3f8ad1182d6c17b5df298a

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $C200, RESET $C400, IRQ $FFF0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $C5C6. Buttons in `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
