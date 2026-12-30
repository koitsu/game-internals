# Monopoly (J)

Monopoly (Japan).nes

- MD5: 46f9362babb6819d71e87300d8bd7fde
- SHA1: 8f098e6dbf848da6f13470bf3ccde1c58b803062
- SHA256: 06eb8c4509d28db3fe3d934e05028ee863a2ae980634f50b47e0b18045fc0c08

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C004, RESET $FF56, IRQ $C000.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$00`/`$01` held (`$02`/`$03` for controllers 3 and 4), `$0A`-`$0D` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All button tests go through one helper ($C23C), always with single buttons.
