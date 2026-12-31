# Romancia (J)

Romancia (Japan).nes

- MD5: 7dc9ec99e920a933ccc36bbfd11a9705
- SHA1: 711525660a479a86d2eb8b45ef67aaf1b18a697a
- SHA256: 703af8d54de56654533de25ec26783f28bccfe9428814894da7cb1eb7618caf8

## Secrets

### Sound test

1. Switch the game on and hold **A + B + Select + Up**. Keep holding them while "PRESENTED BY TOKYO SHOSEKI" is on the screen, until the picture changes (about 11 seconds).
2. A white screen with SOUND TEST and a number comes instead of the title.
3. **Left** makes the number higher, **Right** makes it lower (1 to 25). **A** or **B** plays it.

There is no way back to the game except Reset.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C003, RESET $C000, IRQ $C006.

Status: **read in the code and tried in MesenCE.**

The controllers are read at bank 7 `$C49F`; `$C70B` puts them in `$01`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Sound test

- Bank 0 `$A338` starts the title part. `$A342`: when `$01` AND `$17` = `$17` (A, B, Select, Up), `$03F2` becomes 1. It is tested once, when this part starts.
- `$A3C3`, `$A3EA` and `$A410` test `$03F2` and skip the waits; the last one goes to `$A433`, the sound test.
- The loop at `$A492` keeps the number in `$03F2` (1 to `$19`). `$A4C3`: A or B calls `$8648` with it; `$A4D5`: Left adds 1, anything else takes 1 away.
- MesenCE: with the buttons held from power-on for 700 frames, SOUND TEST came, and the number and the sound changed. The test ran at frame 623; buttons let go at frame 600 gave the normal title. The same without Up gave the normal title too.
