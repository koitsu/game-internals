# Kalin no Tsurugi (J) (disk)

Kalin no Tsurugi (Japan).fds

- MD5: abbc5ed4223547631847654266e2b595
- SHA1: 12c3e6fda77e81d0b374ff9aa5d5b984012586c3
- SHA256: 92abed345f465908cf11d003de90f3e1fe235de3b759fe5e9d6147651de75c2c

## Secrets

### The name of the maker

Name your hero **クリスタルソフト** (Crystal Soft, the company that made the game; eight letters). The game recognises it and remembers the number 8 instead of 5. The only place found that uses the number is a sentence in the towns that says how many of something are left. So it seems to be a joke, not a help.

Partly confirmed: in the emulator the game recognised the name (8 instead of 5). The start of the game looked the same as with another name. The sentence in the town was not seen.

## Technical details

Status: **read in the code; the name tried in MesenCE.**

Buttons: `$F5` pressed. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File OPENING $B55B: `$A2` = 05, and 08 when the eight letters of the name are 3B 5B 40 43 5C 42 4F 47. The letters were read from the pictures in the file TEXT FNT.
- File TOWN PRG $B426 writes `$A2` into the text at $C45C, whose byte in the file is 05 (the figure 5).
- The other comparisons that the script found (TOWN PRG $B435, DUNGEON $B31E) compare the place of the player with lists of doors.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): a hero with the name クリスタルソフト was made with the letters on the screen. When the game started with this hero, $B570 ran and `$A2` was 8. With a hero called GM `$A2` was 5. Both start with HP 20, MP 8 and 100 GOLD.
