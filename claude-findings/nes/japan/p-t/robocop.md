# RoboCop (J)

RoboCop (Japan).nes

- MD5: d32d51ed89197c5bd73649d9a34414e3
- SHA1: 9eb325ddcfc6ce77704760afd7b52c2b6f5f96d9
- SHA256: e32a8512c5dbe5d7008af2c19b68db867f2f202ef6df30a1466d58ef86ab2e1d

## Secrets

### Continue without continues

On the **GAME OVER** screen hold **A + B + Select + Start** together. By the code you go on at the stage you reached, even when no continues are left.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C195, RESET $FF00, IRQ $C1BE.

Status: **from code.** Nothing was run.

Buttons: `$1B` held, `$21` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Continue

Bank 6 $9465 `lda $1B; and #$0F; cmp #$0F`. It only matters when `$43` is negative (the second choice on the title). The [American version](../../usa/p-t/robocop.md) has the same code.
