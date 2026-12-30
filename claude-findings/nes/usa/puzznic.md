# Puzznic (U)

Puzznic (USA).nes

- MD5: 72129966579f4b060a65d33df0c7b9dc
- SHA1: 6ad71723c95349f7fd9fec88e003cd71e549e1d5
- SHA256: 1867aa27a5bea1aaa2a7f2bf389106b0d30f5bcb53b9f3154cac82897bce52c3

## Secrets

### Level select

1. Enter the password **FCPZ** for the ordinary game (160 levels), or **ZZ1C** for the Gravnic game (80 levels).
2. At the beginning of a level press **A** for the next level and **B** for the one before. **Start** plays it.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8681, RESET $8000, IRQ $86CF.

Status: **from code.** Nothing was run.

Buttons: `$F5`/`$F6` new, `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Passwords: $E56D-$E5A3, `$06FA` = 1; the level select is at $9F56.

Leftover: a sound test at $8442 with no caller. It is not in the Japanese version.
