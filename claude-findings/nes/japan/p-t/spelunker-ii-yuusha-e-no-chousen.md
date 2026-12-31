# Spelunker II - Yuusha e no Chousen (J)

Spelunker II - Yuusha e no Chousen (Japan).nes

- MD5: e6f3debd3638beba235c0e68fc82663d
- SHA1: 622c57e2354599adb0b070600468364a32886488
- SHA256: a3306dc7c4455c20fb5cb1e2d2ee554daf5930c6a770f728f77878513cc439c0

## Secrets

### Continue after a game over

After a game over the game counts down for five seconds. During that time:

- Hold exactly **Up + Start** on controller 1. By the code you go on with your saved values.
- Or hold **Up** on **controller 2** and press **Start** on controller 1. By the code you go on without them.

**Start** alone goes back to the title.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C07B, RESET $C010, IRQ $C010.

Status: **from code.** Nothing was run.

Buttons: `$65`/`$66` new, `$67`/`$68` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Continue

Bank 2 $BF50 `lda $67; cmp #$18` to $BF6C (restores `$03BA`-`$03CC`); $BF56 `lda $68; cmp #$08` with `$67` = $10 to $BFCB. Not when `$03BC` = 1.
