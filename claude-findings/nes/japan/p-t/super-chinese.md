# Super Chinese (J)

Super Chinese (Japan).nes

- MD5: 77bea8169d59583bf473736d27682d0e
- SHA1: 4dc5a289020ff5fe1f8ece28c0cbbc3c253ed98d
- SHA256: d621e639f24758b5a67cb262a409a2db25fd1ebdac0aa51ec4a896be7913174b

## Secrets

### Continue after a game over

1. After a game over wait for the title.
2. Hold **A** and press **Start**.
3. You go on near the stage you reached: at the last stage number that can be divided by four, counted from the start (for example 3-1).

Confirmed in the emulator: the stage reached was set by hand.

## Technical details

Mapper 206, 2x16K PRG, 2x8K CHR. NMI $A742, RESET $FFE0, IRQ $FFE0.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: history bytes `$04C8` (A) to `$04CF`.

### Continue

Bank 0 $A85F: when A is held at Start, the values `$C1`-`$CD` are not cleared. `$CD` (stage) is restored from `$28` at $A949.

Seen in MesenCE (2026-12-26): with `$CD` set to 8 by hand on the title, A + Start began at 3-1. The Japanese game did the same.

The American version is [Kung-Fu Heroes](../../usa/k-o/kung-fu-heroes.md).
