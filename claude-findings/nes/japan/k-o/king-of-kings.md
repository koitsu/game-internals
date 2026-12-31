# King of Kings (J)

King of Kings (Japan).nes

- MD5: 9ca390ae363fa8291041989d823b1f50
- SHA1: 728275c6e10d0846d47e62e9b64f6c3d9d01c03c
- SHA256: f4c461501f750e9c4ff95b067ab2872ceefc2f4b703b6e64c0bc091d538580b2

## Secrets

### I LOVE YOU

This is only a joke of the makers. When you give names to the players for a game with several players:

1. Give the **fourth** player (green) the name **アヘ゛ ヒロミ** (アベ ヒロミ) or **オオタニ トモコ**.
2. Hold **A** or **B** on **controller 2** while you end the name.

The name changes to **ILOVEYOU**. More does not happen in this place of the code.

Not tried yet: this comes from reading the game's code. The two names are probably people who made the game.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $F7C4, RESET $F700, IRQ $FDD3.

Status: **read in the code.** Nothing was run.

Buttons: `$0307` / `$0308` held (controller 1 / 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. Pad routine: bank 7 $FCB2.

### Code

- Bank 7 $D013 (called from $CCBD): when `$041B` = 3, the 8 letters at (`$EC`) are compared with 40 5C 76 00 5A 6A 5F 00 ($D052) and 44 44 4F 55 00 53 62 49 ($D05B). ア = 40, in the order of the kana table; 76 = the two dots; 00 = space.
- $D038: `$0308` and C0 (A or B on controller 2). Then the name = 13 16 19 20 0F 23 19 1F ($D064), with A = 0B.
- The letters were read from other words in the game (ルシファー, プレイヤー), not from its pictures.
