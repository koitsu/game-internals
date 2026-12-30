# Kamen Rider SD - Granshocker no Yabou (J)

Kamen Rider SD - Granshocker no Yabou (Japan).nes

- MD5: 53e1ced5098081554543437496656de4
- SHA1: cb898ed41a5e87b6bd238c180b738ed80210757a
- SHA256: 05f70b46a2bde1a02a87ca175f70d3364f9d9ef307e7a503d636cb801b8a8a02

## Secrets

### See the end scene at once

1. Hold exactly **B + Right** on controller 1 while you switch the console on or press **Reset**.
2. The scenes of the ending run. At the end the game stops; press **Reset** to leave.

Confirmed in the emulator: the scenes start. The stop at the end is from reading the code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F10D, RESET $F000, IRQ $F2B7.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$54` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### End scene

$CF2F `lda $54; cmp #$41`, then bank 4 $B5F9; endless loop at $B70D.

Seen in MesenCE (2026-12-26): talking scenes with a monster picture right after Reset.
