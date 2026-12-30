# Daikoukai Jidai (J)

Daikoukai Jidai (Japan).nes

- MD5: 7520f16bf80a58cab28f1c6aadfa9c57
- SHA1: 30ed5fe0b37043da75e9b7b52c8a824dda57e7cb
- SHA256: 75a518f0499c75c3843f5b32e67e6509090ba225818e90d15bf2a429d82f48e1

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 5, 32x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500, IRQ $FF3E.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$9C`/`$9D`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is written in the bytecode of Koei; every use of its button calls was listed, and each tests one button, or any button. Select on the battle grid hides the units until Select is pressed again.
