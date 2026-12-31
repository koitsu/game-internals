# The Legend of Zelda (U)

Legend of Zelda, The (USA).nes

- MD5: 4156f66c0fac36222b5a1da05db85d68
- SHA1: 799459548f9636dd263200da494f04058f5540e2
- SHA256: 1dff2d002168e0234d206938afc5189a79eb0ec055ada12f2cd4e105f713fc7d

## Secrets

### Start with the second quest

Register a new file with the name **ZELDA**. It begins with the second quest.

Not tried in this version. It works in the later American version, and the code is the same.

### Save without dying

On the item screen hold **Up + A** on **controller 2**. The screen with CONTINUE, SAVE and RETRY appears.

Not tried in this version. It works in the later American version, and the code is the same.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $E484, RESET $FF50, IRQ $FFF0.

Status: **from code.** Nothing was run.

Buttons: `$F8`/`$F9` new, `$FA`/`$FB` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Where the codes are

Name: bank 2 $9F5A, table $9EEB. Controller 2 on the item screen: bank 5 $80DA, `lda $FB; and #$88; cmp #$88`.

Both were tried in MesenCE in the [second American version](legend-of-zelda-the.md).
