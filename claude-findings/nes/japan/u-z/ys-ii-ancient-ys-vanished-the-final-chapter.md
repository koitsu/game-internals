# Ys II - Ancient Ys Vanished - The Final Chapter (J)

Ys II - Ancient Ys Vanished - The Final Chapter (Japan).nes

- MD5: d049522a58edd921c1488c6f95a814ec
- SHA1: 2e9393de9cd684f556c0348d8728bdf9a86c1f95
- SHA256: 03308cad98f62347f9dec8bdcce386f04e8f62275beb83682eb8880b7c2f69c3

## Secrets

None that can be used. Some keys for the makers are still in the program, but they are switched off:

- **A on controller 2** would let you walk through walls, and pressing it again would switch this off.
- **Up on controller 2** would set a counter to 0.

They would only work if one byte of the cartridge were different. Not tried; this comes from reading the code.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $CB56, RESET $FF10, IRQ $EFCC.

Status: **read in the code.** Nothing was run.

Buttons: `$0494` and `$0495` new, `$0496` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- $FE3D, called from $CD61 and $CFD1: bits 01 and 10 of `$0495` (controller 2) lead to $FE60 and $FEFA. Both first read the byte at $FF1C and do nothing unless it is 0; in this ROM it is FF.
- $FE60 inverts `$05DB`. $D63E then always reports a free way. $FEFA sets `$0411` to 0. $FED8 reads $FF1B in the same way; with FF it opens the normal screen for Start.
- Bank 11 $BD4D and $BD9E check the marks of the two saved games.
