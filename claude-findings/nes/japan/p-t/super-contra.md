# Super Contra (J)

Super Contra (Japan).nes

- MD5: 76a1bb61480db03fbb6f5d13a39f3e40
- SHA1: 92fbbb836cc34ce16b80641b78d3a1254561cc48
- SHA256: ac29ca3a5d5d7347f79e774813834df3e9826fd5b4fd0cbf4bfee6ca17493757

## Secrets

### 30 lives

1. On the title screen press **Right, Left, Down, Up, A, B**.
2. Press **Start**.

After a wrong button the code does not work until the title starts again. In the American version, [Super C](../../usa/p-t/super-c.md), the same code gives only 10 lives.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB2B, RESET $FA8E, IRQ $E07F.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FD02. new `$F1`/`$F5`, held `$F3`/`$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 30 lives

On the title screen press **Right, Left, Down, Up, A, B**, then **Start** (bank 0 $A26E, table $A28F).
`$07EC` = 1, and $E5B7 then gives 29 lives in reserve instead of 2, so you play with **30 lives**.

A wrong button, or two on the same frame, blocks the code until the title starts again. The same code gives only 10 lives in the American version, [Super C](../../usa/p-t/super-c.md).

Seen in MesenCE (26 December 2026): the code sets `$7EC` = 1 and the game begins with `$53` = 1D (29 lives in reserve). A Start pressed on the title before the code spoils it.
