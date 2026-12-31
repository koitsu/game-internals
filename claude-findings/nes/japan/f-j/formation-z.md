# Formation Z (J)

Formation Z (Japan) (Rev 1).nes

- MD5: 247b41d871c8c120f087f3f38b95a2d2
- SHA1: d7b6d381c1fb56cb5a5e737a698d1eee86492b8f
- SHA256: 9746e4e0ff732ff636b82f5942f27a8e3c0b2de60f7f12d2a0c8cfea6d74bf4e

Formation Z (Japan).nes

- MD5: d23c622b3f9ceaa67d838208f9492e2e
- SHA1: 32337d6fef0450c4bd0022daf5be7111bb810ed7
- SHA256: f7344873455cb9d44a05930e451ef9dd5fbae45752270325637577679ce43157

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $8D97, RESET $8000, IRQ $8DF9.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$F0` held (the player whose turn it is), `$F1` before, `$F2`/`$F3` controllers 1 and 2. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The three tests for $30 only ignore Up and Down pressed together. Select on the title changes the number of players.
