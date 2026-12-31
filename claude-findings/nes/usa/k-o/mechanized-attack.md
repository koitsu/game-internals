# Mechanized Attack (U)

Mechanized Attack (USA).nes

- MD5: fa3b936f46d6081d04a47e2e414fe6a9
- SHA1: c6700830d5e6b3db6c26b3d8fb5f5fd2884b0b3d
- SHA256: a360ab422d43fdabe804e89dabfb8401a8904a2a4db66eb1d269b1e5ebcb3f1d

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 4x16K PRG, 16x8K CHR. NMI $CE2A, RESET $C000, IRQ $CF0C.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$42`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

At `$04A0` the game looks for the name EmiApple, a mark that tells a reset from a power-on.
