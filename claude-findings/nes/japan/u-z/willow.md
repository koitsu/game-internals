# Willow (J)

Willow (Japan).nes

- MD5: 44e914f859819d32b3c61fc8137eb3fa
- SHA1: 0a0355299d61833d7aa741b78bf06621822a33ed
- SHA256: 5a0abed3e3bbb8fd0c305f0aece6b099d0e95823a63504322a521b82281c9623

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A long button code is left over in the game, but it does nothing. In the [American version](../../usa/u-z/willow.md) a password can switch on the same thing. No such password was worked out for this version.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C080, RESET $FFE8, IRQ $FFE8.

Status: **from code, not yet run.**

Pad routine: see below. held `$27`/`$28`, new `$29`/`$2A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Unused code

$ED8F looks for **Up, A, Up, A, Down, A, Down, A, Left, B, Left, B, Right, B, Right, B** (table $EDB6) and would set flag $4D. Nothing calls it, so it does **nothing**, just as in the
[American version](../../usa/u-z/willow.md). There the flag can be switched on by a password. I did not work out such a password for the Japanese version.
