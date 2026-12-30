# Plasma Ball (J)

Plasma Ball (Japan).nes

- MD5: 1067f1be4f279bdfc7e71ea46d3f1726
- SHA1: c98468cca47f564fe71ae1a95eaa356fe8fc96ee
- SHA256: bdf8519aff403fab5bc7d56b1f11d8678fd434eebc9ce41557dd03ef626e22f8

## Secrets

### Sound test

1. On the title menu choose **1 PLAYER**.
2. Hold **A + B + Left** on **controller 2** and press **Start** on controller 1.
3. A map with two numbers appears. **Left / Right** on controller 1 choose the music, on controller 2 the sound effect. **A** plays, **B** stops.
4. **Start** leaves.

Confirmed: tried in the emulator.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $F800, RESET $FD60, IRQ $FC80.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: held `$F7`/`$F8`, new `$F5`/`$F6`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test

Bank 7 $CC5B `lda $F8; and #$CF; cmp #$C2`. Music `$0400` (0-25), effects `$0410` (0-41).

Seen in MesenCE (2026-12-26): the map with 00 00, Right makes it 01 00.
