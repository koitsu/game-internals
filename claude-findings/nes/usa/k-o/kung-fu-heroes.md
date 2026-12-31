# Kung-Fu Heroes (U)

Kung-Fu Heroes (USA).nes

- MD5: de5c66ab2b911f45c19187e05ed89306
- SHA1: 68d4474f57a6b0b7c73b571c92eeb5d5cffe779d
- SHA256: 24aa6b4eb62f96288d961223c14d6c856dc2993b9b413ec751f7089e26856678

## Secrets

### Continue after a game over

1. After a game over wait for the title.
2. Hold **A** and press **Start**.
3. You go on near the stage you reached: at the last stage number that can be divided by four, counted from the start (for example 3-1).

Confirmed in the emulator: the stage reached was set by hand.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $A742, RESET $A6D8, IRQ $A6D8.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: history bytes `$04C8` (A) to `$04CF`.

### Continue

Bank 0 $A85F `lda $04C8; bne $A86B`: when A is held at Start, the values `$C1`-`$CD` are not cleared. `$CD` (stage) is restored from `$28` at $A949.

Seen in MesenCE (2026-12-26): with `$CD` set to 8 by hand on the title, A + Start began at 3-1; set to 0 it began at 1-1.
