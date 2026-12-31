# Roger Rabbit (J) (disk)

Roger Rabbit (Japan).fds

- MD5: da69294316b44c61c6f43b79ed4154ed
- SHA1: 3046a9eb0072dde60995301920ed5f7da3f33c58
- SHA256: cc66dde234b0e27f6bab1a4cc2bade85d55abb49fe42db35bb2915f426ad5b6b

## Secrets

### Password for every level

Choose PASSWORD on the title menu (after the disk was turned) and enter **YTKX**: Up and Down change the letter, **A** takes it. Then press **Start**.

STAGE 60 appears. With **Up** and **Down** you can now choose any level from 1 to 60, and **Start** plays it. The game has a password of four characters for each level, and this is the one for the last level.

Confirmed in the emulator: STAGE 60, then STAGE 59 with Up, and level 59 began.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 3 $9F8A: each of the four characters (`$76`-`$79`, A-Z then 0-9) becomes a number through the table at $A062. Numbers of 20 (hex) and more are refused.
- The low four bits of the second and the first number are mixed bit by bit into one byte. The same byte must come from the third and fourth numbers: (third / 2) OR (fourth * 16). It is the level, counted from 0, and goes to `$68` and `$69` (highest level that can be chosen, $9BFC).
- For level 3B (60): Y = 07, T = 05, K = 16, X = 03. The table at $A03D gives the tile that is shown for each number (C0 = A, as in the word PASSWORD at $9968).
- $A189: values from 3C up are used inside the game for extra stages.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): after the password `$68` and `$69` were 3B; Up made `$68` 3A.
