# Akuma-kun - Makai no Wana (J)

Akuma-kun - Makai no Wana (Japan).nes

- MD5: 3e9e113ef095cce3864c6a6c9876ff03
- SHA1: 560a4e4cd2aa15e7526d581f3eb5a5f9be64f22e
- SHA256: 0c08eb46a4fed885968ed23edce52cb1688249e02ce27e95ebd8fe0fa66e1e21

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 16, 8x16K PRG, 16x8K CHR. NMI $C254, RESET $C1CF, IRQ $C312.

Status: **from code, not yet run.**

Pad routine: see below. `$49`, `$4A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.

### Reset

RESET checks `$37` for $FF and `$58` for 4. No button is involved.
