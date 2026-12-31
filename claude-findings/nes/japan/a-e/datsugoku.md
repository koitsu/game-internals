# Datsugoku (J)

Datsugoku (Japan).nes

- MD5: e00c55579f44a1c350edff0f17c3c3e4
- SHA1: b72810d0e52c24ffb191bda2dba18f4a2741eae2
- SHA256: 8ca0c2fa72811fae778e49ad927e6ab5c790379290dbdba8172ac8060a995fd8

## Secrets

### 20 lives

1. In the title menu (GAME START, CONTINUE) press on controller 1: **A, B, B, Up, Up, Down, Left**. After a wrong button start again.
2. Press **Start**.

You have 20 lives instead of 2.

Confirmed: tried in the emulator. The American version, [P.O.W.](../../usa/p-t/pow-prisoners-of-war.md), has the same code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C053, RESET $C000, IRQ $C0CE.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$22`/`$23` held, `$24`/`$25` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C5F1 compares the presses with the table $C60E, step `$92`; then $14 (20) goes to `$043A`.

Leftover: a stage select on controller 2 ($C615) with no caller.

Seen in MesenCE: 20 on the screen instead of 02.
