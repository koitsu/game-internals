# Pac-Land (J)

Pac-Land (Japan).nes

- MD5: d283962c3fd80fa0e47a2dfe530d8866
- SHA1: 846863589651192b6a65a27f5503ed109200478d
- SHA256: 41a6a4f56d9d7c6662a83a6f58a150fa7d621736e3ac6dff572a9085c84c8126

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $CF88, RESET $8052, IRQ $CF88.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$28` and `$29` held (controllers 1 and 2), `$2C`, `$2F` and `$30` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Start pauses and starts; the other uses move Pac-Man. At Reset (bank 0 `$8042`) the game compares RAM with the text MR HIROKI AOYAGI to know whether it was running before; this keeps the high score and is not a code.
