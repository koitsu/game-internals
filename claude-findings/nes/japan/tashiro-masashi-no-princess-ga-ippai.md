# Tashiro Masashi no Princess ga Ippai (J)

Tashiro Masashi no Princess ga Ippai (Japan).nes

- MD5: f398f8a4be42e78fdf9a3107ea9c3bfc
- SHA1: de19b3144506b1dc9451a8143127877b36db101c
- SHA256: 36c7ba2f06d2189369b86710ac4e55d11b5a7bec3183a643fd7886b97b2beb17

## Secrets

### Full energy with the microphone

1. During a stage hold **A + B** on **controller 2**.
2. Make a noise into the microphone of controller 2.
3. A message cheers you on and your energy is filled up. It works once per game.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C196, RESET $FFD0, IRQ $C1DC.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$51`/`$52` held (A=01 B=02), microphone bit 2 of `$4F`.

### Microphone

Bank 7 $C2EF: `$52` and 3 = 3 (A + B, controller 2), bit 2 of `$4F` (microphone), bit 0 of `$87` still 0. Then `$0435` = $B4 and bit 0 of `$87` is set.

Seen in MesenCE (2026-12-26): `$0435` set to $10 by hand, $B4 after the noise; a message window opens.
