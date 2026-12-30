# Stealth ATF (U)

Stealth ATF (USA).nes

- MD5: fbbc98a92088a7c20375e6805eb9fc4f
- SHA1: b4baf4b9981312b2cbeff7c6d0d5b81c73222e31
- SHA256: db0d7f20a45bc515825a67bbd82b0bc6587dc628ae45110d5c1dae56860d1aa1

## Secrets

### Skip the take-off

After the orders for the mission hold exactly **A + Left**. You are in the air at once, without the take-off.

Confirmed in the emulator: the plane was already flying at 25,600 feet.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $801A, RESET $8000, IRQ $D1E5.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$04D5` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Take-off

Bank 3 $AA0B `lda $04D5; cmp #$82`, then $AA92.

Seen in MesenCE (2026-12-26): A + Left held from the orders screen on; the next picture was the flight.
