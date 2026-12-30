# Sword Master (J)

Sword Master (Japan).nes

- MD5: 17245a9f605b930c234d305f96b7e786
- SHA1: 5953564bb2c14e48b3de63e76f12b91993882166
- SHA256: 9726ddb1a9b87c5659e3bd951cad75401c54fb4d5fa8bf2c4cf499c77412592b

## Secrets

### Start at a hidden last stage

You need two controllers.

1. On the title screen hold **A + B** on **controller 2**.
2. Press **Start** on controller 1.

You begin at a version of the last stage, a castle, with other enemies. The ordinary game never shows it.

Not tried yet: this comes from reading the game's code. The same stage was seen in the American version, which has another code for it.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E0ED, RESET $E000, IRQ $E162.

Status: **from code.** Nothing was run.

Buttons: `$4B`/`$4C` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$F361 `lda $4C; and #$C0; cmp #$C0` stores 7 in `$06F4`, which goes to the stage number `$06A3` ($EB9A). Ordinary play uses 0 to 6. Stage 7 has the graphics of stage 6 and another list of objects ($8910 instead of $87E0).

Leftover: on controller 2, A clears the stage ($EB82) and B lets you die ($EB8E); no caller.
