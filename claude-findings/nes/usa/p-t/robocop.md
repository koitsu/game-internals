# RoboCop (U)

RoboCop (USA).nes

- MD5: 91a7b30e34b650dd317876cee184d7d9
- SHA1: 6a7492332721b69839d8b06d978d7bf5920ae17e
- SHA256: 6308b971e1bc914595e730c3f1525b4d49d73f57f720754a8f2d85ed8c3d76a7

## Secrets

### Continue without continues

On the **GAME OVER** screen hold **A + B + Select + Start** together. By the code you go on at the stage you reached, even when no continues are left.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C195, RESET $FF00, IRQ $C1BE.

Status: **from code.** Nothing was run.

Buttons: `$1B` held, `$21` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Continue

Bank 6 $9461 `lda $1B; and #$0F; cmp #$0F`. It only matters when `$43` is negative (the second choice on the title). The [Japanese version](../../japan/p-t/robocop.md) has the same code.
