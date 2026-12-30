# Circus Caper (U)

Circus Caper (USA).nes

- MD5: 2eddb5965b71b4da9fd5dd67e0cd51aa
- SHA1: 636d40ebdf410a6b68a1541534b32c8e8bfc4b56
- SHA256: 36310ba639f8f0a2544d2f8e9410d56e40d057002656e24581e0d191b3958060

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFD0, IRQ $C006.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0302`/`$0304` held, `$0301` new; second routine `$B4` held, `$B5` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All button uses that were found are ordinary. Leftover: a test of A and B at $C090 that is switched off by the byte at $FF7F.
