# Kalin no Tsurugi (J) (disk)

Kalin no Tsurugi (Japan).fds

- MD5: abbc5ed4223547631847654266e2b595
- SHA1: 12c3e6fda77e81d0b374ff9aa5d5b984012586c3
- SHA256: 92abed345f465908cf11d003de90f3e1fe235de3b759fe5e9d6147651de75c2c

## Secrets

### The name of the maker

Name your hero **クリスタルソフト** (Crystal Soft, the company that made the game; eight letters). You can then carry **8 potions** of each kind instead of 5: ヒールポーション and マジックポーション. When you try to buy one more, the man in the shop says ポーションは ひとり 8こ までしか もてないことに なっています (each person may only carry 8 potions).

Confirmed: in the emulator the hero with this name bought potions up to 8, and with the usual limit the shop stopped at 5. The first potions were given to the hero by hand, and a man in a house was turned into the potion seller. Otherwise the start of the game is the same as with another name.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$F5` pressed. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File OPENING $B55B: `$A2` = 05, and 08 when the eight letters of the name are 3B 5B 40 43 5C 42 4F 47. The letters were read from the pictures in the file TEXT FNT.
- File TOWN PRG $B426 writes `$A2` into the text at $C45C, whose byte in the file is 05 (the figure 5).
- File TOWN PRG $BBAD, the potion shop (`$6E` = 5): the number of potions in the data of the hero (offset $33 or $34) is compared with `$A2`. If it is the same, the text with the figure comes; if not, it rises by 1 and you pay.
- The other comparisons that the script found (TOWN PRG $B435, DUNGEON $B31E) compare the place of the player with lists of doors.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): a hero with the name クリスタルソフト was made with the letters on the screen. When the game started with this hero, $B570 ran and `$A2` was 8. With a hero called GM `$A2` was 5. Both start with HP 20, MP 8 and 100 GOLD.

Seen in MesenCE (31 December 2026): `$6E` = 5 was set by hand at $B8EA when the hero touched the man; `$0733` and `$0734` are the potions. `$A2` = 8: from 4 to 5, 6 and 7 (30 GOLD each); from 7 to 8, then twice the sentence with 8. The same hero with `$A2` = 5 set by hand: from 4 to 5, then twice the sentence with 5.
