# Royal Blood (J)

Royal Blood (Japan).nes

- MD5: 864fdd02b4958ced1fc1a8540c238c64
- SHA1: f3e264ec64a5160ebcca7dea346bc63a853153d0
- SHA256: 0ae0a1a14e1784a3bcc82dbc297bc297dd14e577e072d0fb0a2df2bd4e82cd1d

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 5, 16x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$95` / `$96`; pad routine bank 15 `$F9C1`, system call 17 (through `$E8EE`), used by `$C580`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is Koei bytecode. It was taken apart with `tools/koeiall.py`, and every call that reads the pad was read. Every instruction in its 570 functions was recognised. Start skips the pages of the opening (bank 0 `$8201`); the rest are menus with the directions, A and B.
