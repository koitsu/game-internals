# Monopoly (U)

Monopoly (USA).nes

- MD5: 44dffe9378e5dac4170e74867da36d0e
- SHA1: 8b152d1948ce4113f06757d2f33c2dab9d5e7ccd
- SHA256: fe0b5b5ab5b6e6ab77c712e5dc24cbd47f3e1ac6c6e3a75a9b50640b63a36c77

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C005, RESET $FF70, IRQ $C000.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$00`/`$01` held (`$02`/`$03` for controllers 3 and 4), `$0A`-`$0D` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All button tests go through one helper ($C282), always with single buttons.
