# Choujin - Ultra Baseball (J)

Choujin - Ultra Baseball (Japan).nes

- MD5: b6cf3b641020ddb76c0b6d3337848c5d
- SHA1: 67e999df60aa3ffff1d7d24ab7ad30d40176bc7a
- SHA256: 958e2579b434e1b8432a98689d904a7b28dd37d151c9d65115b812f9a8e548b8

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F093, RESET $E600, IRQ $F082.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$28`/`$2B` held, `$2A`/`$2D` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All button uses that were found are ordinary. Leftovers: A + B + Select at Reset ($E6FB) and A + B + Start ($F16F) would start a program of the developers, but it is not in the cartridge and the game skips the call. A graphics viewer is at bank 3 $95DD; whether it can be reached was not checked. The American version is [Baseball Simulator 1.000](../../usa/a-e/baseball-simulator-1000.md).
