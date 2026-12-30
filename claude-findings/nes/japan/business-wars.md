# Business Wars (J)

Business Wars (Japan).nes

- MD5: 0cb1e0e51794a91c2f3577a137a1e010
- SHA1: d7810420988ce3f2cd8d0ac4451055eb432a20b3
- SHA256: 107ea738724723569c4a01b27e7b32b248cad0a507acb7fdfd0603c0398462a0

## Secrets

### Hidden pictures

You need two controllers.

1. In the menu with six lines (probably the main menu of the game) press on **controller 2**: **Up, Up, Down, Down, A, B, A**. A sound answers.
2. On controller 2, **B** and **A** now go through what looks like the pictures of the game. **Up** and **Down** move the picture.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $A100, RESET $E100, IRQ $A181.

Status: **from code.** Nothing was run.

Buttons: `$17`/`$18` new, `$19`/`$1A` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 15 $EFC8, table $FC83, step `$0425`; then `$0424` = 9. Viewer at $FED5: `$A0` (0-15), `$9E` (0-23), `$DB`.
