# Championship Lode Runner (J)

Championship Lode Runner (Japan).nes

- MD5: e31af5dd081b53bd05726100ade3438b
- SHA1: 3632ea21f60be3ea861a566a4630a6bcd2b72353
- SHA256: 89343427d33d3adc6b2139e853fff967515ad3a38e0a013850ee5963fe06c8e8

## Secrets

### Game speed

1. In the game press **Select** to go to the screen STAGE.
2. Hold **Select** and press **A** to make the game faster, or **B** to make it slower. Each press is one step; no number is shown.
3. Without Select, **A** and **B** choose the stage. From stage 11 on you need a password.

Do not go too far: after the fastest speed comes the slowest. [Lode Runner](../k-o/lode-runner.md) has the same.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C015, RESET $C000, IRQ $FFF9.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$06`/`$07` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C562 lowers and $C583 raises `$E5`; the game waits at $C4B4. Password from stage 11: $C551.

Seen in MesenCE: `$E5` from $1E to $1C with two presses of A, and to $1D with one of B.
