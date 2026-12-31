# Rokudenashi Blues (J)

Rokudenashi Blues (Japan).nes

- MD5: a261eb50fa38ee9382d2cf0fffff26c6
- SHA1: 8abcb1e4747aad1098085685f5593488a3679eab
- SHA256: 3b809ae066ecd053f353e61f5576a5a18ad95971995d6e25b5e08ecb333ac803

## Secrets

None that works.

### Leftover: test buttons

The program still has test buttons that use **Up** and controller 2, but one value in the cartridge switches them off.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $CA00, RESET $C2D4, IRQ $CC1C.

Status: **read in the code.** Nothing was run.

`$22`/`$25` held on controllers 1 and 2, `$24`/`$27` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

The byte $FFF9 is $FF; all of these need a value below $80.

- Bank 9 $B750 and $B788: in a fight Up held on controller 1 with A or B on controller 2 calls $C0E3 with $30 or $32; B on controller 2 alone goes to $B935.
- Bank 8 $9D11 and bank 14 $9BB9: skip or change the first scenes.
- The letters RB93 at `$036A` only show whether the machine was just switched on. The counter at bank 14 $9C19 (up to $7C) is the menu of the same test.
