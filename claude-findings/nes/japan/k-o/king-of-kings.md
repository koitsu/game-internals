# King of Kings (J)

King of Kings (Japan).nes

- MD5: 9ca390ae363fa8291041989d823b1f50
- SHA1: 728275c6e10d0846d47e62e9b64f6c3d9d01c03c
- SHA256: f4c461501f750e9c4ff95b067ab2872ceefc2f4b703b6e64c0bc091d538580b2

## Secrets

### I LOVE YOU

This is only a joke of the makers. It is in the names of the saved games.

1. During a game press **Select** on the map and choose **セーブ** (save).
2. Choose number **4**, the last one.
3. Type the name **アヘ゛ ヒロミ** (アベ ヒロミ; the two dots are a letter of their own, and ススム makes the space) or **オオタニ トモコ**.
4. Hold **A** or **B** on **controller 2** while you choose **オワリ** (end) with A on controller 1.

The screen does not show it yet. But the next time that you look at the list of saved games, for example with コンティニュー on the title screen, number 4 is called **ILOVEYOU**. More does not happen.

Confirmed in the emulator with アヘ゛ ヒロミ and A. The second name was not tried. The two names are probably people who made the game.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $F7C4, RESET $F700, IRQ $FDD3.

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$0307` / `$0308` held (controller 1 / 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. Pad routine: bank 7 $FCB2.

### Code

- Bank 7 $D013 (called from $CCBD): when `$041B` = 3 (the fourth saved game), the 8 letters at (`$EC`) are compared with 40 5C 76 00 5A 6A 5F 00 ($D052) and 44 44 4F 55 00 53 62 49 ($D05B). ア = 40, in the order of the kana table; 76 = the two dots; 00 = space.
- $D038: `$0308` and C0 (A or B on controller 2). Then the name = 13 16 19 20 0F 23 19 1F ($D064), with A = 0B.
- The letters were read from other words in the game (ルシファー, プレイヤー), not from its pictures.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): a game was saved as number 4 under アヘ゛ ヒロミ. Saved again with A held on controller 2 at オワリ: `$0308` = 80 at $D038, $D046 ran 8 times, and after Reset the list said ILOVEYOU. Without controller 2 `$0308` was 0, $D046 did not run, and the name stayed.

An earlier version of this page said that the name is the name of the fourth player. That was wrong.
