# Juuryoku Soukou Metal Storm (J)

Juuryoku Soukou Metal Storm (Japan).nes

- MD5: b7e0a5bc07595b3a5d5c8817f2a5af4e
- SHA1: e236acd0e34bb5d0ba4e880aded33c7f9c8ba608
- SHA256: b09fb4e11060f0033c00cd5e4b19039b96d0b3ee9e061059a1fb42cd257f08ae

## Secrets

### Swap the gravity controls

1. Pause the game with **Start**.
2. Hold **Select** and press **Start** to go on.
3. The two ways of turning the gravity, **Up + A** and **Down + A**, are now exchanged. Do it again to change back.

Confirmed in the emulator: the setting changes. What it does to the buttons is from reading the code.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FCB3, RESET $FC00, IRQ $FC00.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$31` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Gravity controls

Bank 0 $9A48 `lda $31; cmp #$0C`: `$0119` and `$011A` (0 and $80) are exchanged; bank 7 $EA9D reads them. It is kept after Reset ($FC5E).

Seen in MesenCE (2026-12-26): 00/80 becomes 80/00.

On the title A + B with a password still in memory only moves the cursor.

Other version: [Metal Storm](../../usa/k-o/metal-storm.md).
