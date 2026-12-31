# Metal Storm (U)

Metal Storm (USA).nes

- MD5: b64fb20c3ffa5553707049a2475ddc7c
- SHA1: ae46deaf79400299349a9f71bb30c530b3d54a69
- SHA256: 22e7576958e842c564153bf799293cedf90c6a0aaee302b73ec8af88a7481d87

## Secrets

### Swap the gravity controls

1. Pause the game with **Start**.
2. Hold **Select** and press **Start** to go on.
3. The two ways of turning the gravity, **Up + A** and **Down + A**, are now exchanged. Do it again to change back.

Confirmed in the emulator: the setting changes. What it does to the buttons is from reading the code.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FCBF, RESET $FC00, IRQ $FC00.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$31` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Gravity controls

Bank 0 $9AC8 `lda $31; cmp #$0C`: `$0119` and `$011A` (0 and $80) are exchanged; bank 7 $EA9D reads them. It is kept after Reset ($FC5E).

Seen in MesenCE (2026-12-26): 00/80 becomes 80/00.

On the title A + B with a password still in memory only moves the cursor.

Other version: [Juuryoku Soukou Metal Storm](../../japan/f-j/juuryoku-soukou-metal-storm.md).
