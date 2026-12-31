# Don Doko Don 2 (J)

Don Doko Don 2 (Japan).nes

- MD5: b5d1be255753ba78fd55b7d02ff9e789
- SHA1: 8fc3231c6c87c41bfbc03a41c2bd6c5c48d95688
- SHA256: 6ec8cc2e601f018d643ec17980125c5f18ef0af0e67ca536daff5b1d81a9ec9c

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Two codes for a sound test and a choice of the stage are still in the game, but a normal controller cannot enter them.

## Technical details

Mapper 48, 8x16K PRG, 32x8K CHR. NMI $C003, RESET $C000, IRQ $C006.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$00`/`$01` controller 1 held/new, `$03`/`$04` controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.

### Leftover

- Two title codes: A, A, B, B, A, B, A or A 7 times, and then B with all four directions held (lists $8429 and $8431, bank 3). The first opens BGM CODE (sound test), the second a choice of stage and round. The last step needs Up + Down + B new in the same picture, which a normal controller cannot do.
- Bank 7 $C9A4 tests A on controller 2, but both ways lead to the same place, so it does nothing.
