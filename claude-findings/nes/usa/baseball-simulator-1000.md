# Baseball Simulator 1.000 (U)

Baseball Simulator 1.000 (USA).nes

- MD5: 8cfe109d9ca1ce97a5775876f54d5e5f
- SHA1: 15ee062b35ae4bf8135616341c9347b4942d9687
- SHA256: 9a7968574b765065279806507a98575f865d0011792293588a0f7791f6736f54

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F098, RESET $E600, IRQ $F087.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$28`/`$2B` held, `$29`/`$2C` previous, `$2A`/`$2D` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses are ordinary. Leftover: A + B + Select at power-on ($E701) and A + B + Start later ($F174) would start a program of the developers, but it is not in the cartridge and the game skips the call.
