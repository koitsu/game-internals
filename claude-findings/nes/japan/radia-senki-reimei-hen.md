# Radia Senki - Reimei Hen (J)

Radia Senki - Reimei Hen (Japan).nes

- MD5: ac6212391cec9ce60b03031318fdd8da
- SHA1: 1840ac43b904439b8011152597bfb339ac678274
- SHA256: 401072e2bfbe45f89885f307da52861006ee23c1eaa996cde9fe592dc4ef034a

## Secrets

### Sound test

1. On the title with START / CONTINUE hold **B** and press **Start**.
2. SOUND 00 appears. **Up / Right** go on, **Down / Left** go back, **A** plays, **B** stops, **Start** leaves.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $FEC6, RESET $FE77, IRQ $FF70.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$0361` held, `$0362` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test

Bank 9 $A1A9 `lda $0361; cmp #$50`, then $8443. Numbers 0-$24.

Seen in MesenCE (2026-12-26): SOUND 00 in place of the menu.

### Leftover

A menu of the developers at bank 0 $A500, without a caller.
