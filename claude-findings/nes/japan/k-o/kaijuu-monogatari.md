# Kaijuu Monogatari (J)

Kaijuu Monogatari (Japan).nes

- MD5: 56312152e6fe2ce6f6c5feba80cfd8ee
- SHA1: 18c6ba7d2d0d8f39af9ca5327368782f79cd3e16
- SHA256: 7a0fc4cc58b1502f331ad77a7fac71d8b70c214d636ec5489e14935f5f435ab8

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $FDF2, RESET $E000, IRQ $FE39.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $E3A0. `$F2` holds the buttons.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

Controller 2 works like controller 1 when controller 1 is not used ($E3B5).
