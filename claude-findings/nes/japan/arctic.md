# Arctic (J)

Arctic (Japan).nes

- MD5: 09c110c7d4ce009d4285bcd9f2b64dfd
- SHA1: 5cf6916efc814b444e0a665ef7669c26469f0b20
- SHA256: 60ced578410cc7e1948d7bc795272b79de74cf7549e78fd85890f31e18409570

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C003, RESET $C000, IRQ $C000.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$3C` held (`$3A`/`$3B` raw). Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses are ordinary. Select opens a visible choice of stage and level ($C515, `$56`, `$55`). The microphone is read into `$4A` ($C98C) but never used.
