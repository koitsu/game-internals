# Shufflepuck Cafe (J)

Shufflepuck Cafe (Japan).nes

- MD5: fca00783fe6009132013a8c0b8c5f1a1
- SHA1: 234d4a1d6ac469608b39508709bdfd74e6f999fd
- SHA256: be413fae2e0e3450ff86c54a633b1fa9911b23463ab88788b0133aaf8cb55e81

## Secrets

### Start with five points

1. In the picture of the café there is one place where, by the code, you can press **Up** exactly **20 times**. Which one it is, is not known yet.
2. Confirm. By the code every match now begins with 5 points for you.

A 21st press takes it away again.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C16C, RESET $C00D, IRQ $C168.

Status: **from code.** Nothing was run.

Buttons: `$3A` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Five points

Place `$0400` = $0A, bank 7 $FA59. $FA92 `lda $3A; cmp #$08`, `inc $07F1; cmp #$14`, `$07F0` = 5; copied to your points `$060F` ($FA84 and at every match start).
