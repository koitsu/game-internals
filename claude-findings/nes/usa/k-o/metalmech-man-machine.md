# MetalMech - Man & Machine (U)

MetalMech - Man & Machine (USA).nes

- MD5: d9f75b872acc2dff8fcd32a0784966a9
- SHA1: 87f656fddf9393f041922c494a45686bf5c269b9
- SHA256: 6688a045de310c1b8bfcf3f5fd3a7c845796587c4bf06264b6669e4e8532880e

## Secrets

### Finish the stage at once

1. While you sit in the machine, press **Start** for the pause menu.
2. Choose the third line with **A** or **B**.
3. Within two seconds, while its message is shown, hold exactly **A + B + Select + Left** and then press **Start** as well.
4. By the code the stage counts as cleared.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D786, RESET $D352, IRQ $D7AD.

Status: **from code.** Nothing was run.

Buttons: `$00` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip

$D535 `lda $00; cmp #$F2`, `lda $18; cmp #$04`: `$F2` + 1, $D562 ends the stage. A pause needs `$F6` = 0, `$5D` below 5 and `$05B6` = 0.

The same code is in [Metal Flame - Psy Buster](../../japan/k-o/metal-flame-psy-buster.md).
