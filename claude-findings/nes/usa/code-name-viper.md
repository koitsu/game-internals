# Code Name - Viper (U)

Code Name - Viper (USA).nes

- MD5: e5ea9ac46547daa60d5bbeccb7e69961
- SHA1: 4c86ae577454b6de9a3fe48acbb7f095c8b82d3b
- SHA256: 0076f27f059d4de346728ec9df3ee4a0f81d79b3a2e5d71d8ecb62f59ddeeeaf

## Secrets

### Passwords for every level, and a harder game

The game has 54 passwords, but it shows you only six of them. Difficulty 1 to 3 is the order on the difficulty menu.

**The normal game:**

| Level | Difficulty 1 | Difficulty 2 | Difficulty 3 |
|---|---|---|---|
| 1 | 028336 | 450372 | 523212 |
| 2 | 059879 | 035627 | 596788 |
| 3 | 232766 | 812401 | 366333 |
| 4 | 040471 | 886195 | 434854 |
| 5 | 545034 | 951757 | 765909 |
| 6 | 525956 | 808239 | 288974 |
| 7 | 081620 | 756668 | 598919 |
| 8 | 171602 | 875812 | 954318 |
| 9 (last) | 132227 | 480913 | 057130 |

**A harder game that you can reach only with a password.** It has the same nine levels, but enemy shots fly faster and most enemies act sooner:

| Level | Difficulty 1 | Difficulty 2 | Difficulty 3 |
|---|---|---|---|
| 1 | 217298 | 671767 | 397211 |
| 2 | 777857 | 841374 | 117856 |
| 3 | 696017 | 042284 | 573659 |
| 4 | 535558 | 357285 | 565300 |
| 5 | 282095 | 493589 | 132718 |
| 6 | 397259 | 652029 | 120414 |
| 7 | 866958 | 185106 | 297877 |
| 8 | 098233 | 163924 | 239973 |
| 9 (last) | 178048 | 464828 | 745765 |

Confirmed: all 54 passwords were tried in the emulator.

No button code was found.

## Technical details

Mapper 4, PRG 8x16K, CHR 16x8K. NMI `$FA68`, RESET `$FE00`, IRQ `$E32B`.
Status: **from code; all 54 passwords were run in MesenCE.**

Pad routine `$F600`: held `$1A`/`$1B`, new `$1E`/`$1F` (controllers 1/2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

No button code was found. The secret is in the passwords.

### All 54 passwords

The password screen (bank 6 `$B942`) compares the six digits with a fixed list at `$BAA1`. There is no formula.
Each entry gives a level (`$B9B0`), a set (`$B9E6`, kept in `$AF`) and a difficulty (`$BA1C`, kept in `$06DE`).

Difficulty 1 to 3 is the order on the difficulty menu.

**Set A (the normal game)**

| Level | Difficulty 1 | Difficulty 2 | Difficulty 3 |
|---|---|---|---|
| 1 | 028336 | 450372 | 523212 |
| 2 | 059879 | 035627 | 596788 |
| 3 | 232766 | 812401 | 366333 |
| 4 | 040471 | 886195 | 434854 |
| 5 | 545034 | 951757 | 765909 |
| 6 | 525956 | 808239 | 288974 |
| 7 | 081620 | 756668 | 598919 |
| 8 | 171602 | 875812 | 954318 |
| 9 (last) | 132227 | 480913 | 057130 |

**Set B (only reachable by password)**

| Level | Difficulty 1 | Difficulty 2 | Difficulty 3 |
|---|---|---|---|
| 1 | 217298 | 671767 | 397211 |
| 2 | 777857 | 841374 | 117856 |
| 3 | 696017 | 042284 | 573659 |
| 4 | 535558 | 357285 | 565300 |
| 5 | 282095 | 493589 | 132718 |
| 6 | 397259 | 652029 | 120414 |
| 7 | 866958 | 185106 | 297877 |
| 8 | 098233 | 163924 | 239973 |
| 9 (last) | 178048 | 464828 | 745765 |

#### Most of these are never shown by the game

- Passwords are shown in one place only, the scene at bank 1 `$A401` between levels (display routine `$FC72`).
  The table at `$A485` allows it only before some levels.
- In the normal game those are levels 4 and 7. So it shows just six of the 54: 040471, 886195, 434854, 081620, 756668, 598919.
- Set B is `$AF` = 1. The only place found that sets it to 1 is the password check itself, so a normal game never gets there.

#### What set B changes

**Set B is a harder version of the same nine levels**: enemy shots fly faster and enemies act sooner. The level maps are the same in
what I saw. It looks like a second round that the finished game never starts.

`$EA9A` works out a row number `$A0` = level + 9 for set B (+ 18 or 36 for difficulty 2 and 3). The enemy tables are read
with that row. On difficulty 1:

| Level | Shot speed A | Shot speed B | Delay A | Delay B | Return A | Return B |
|---|---|---|---|---|---|---|
| 1 | 2.5 | 3.625 | 30 | 6 | 240 | 200 |
| 2 | 2.625 | 3.625 | 25 | 25 | 240 | 200 |
| 3 | 2.875 | 3.75 | 20 | 20 | 240 | 180 |
| 4 | 3 | 3.875 | 20 | 20 | 220 | 170 |
| 5 | 3.125 | 4 | 15 | 15 | 220 | 160 |
| 6 | 3.25 | 4.125 | 15 | 15 | 200 | 150 |
| 7 | 3.375 | 4.25 | 10 | 10 | 200 | 140 |
| 8 | 3.5 | 4.375 | 10 | 10 | 180 | 140 |
| 9 | 3.5 | 4.5 | 15 | 8 | 180 | 140 |

- Shot speed: pixels per frame (bank 4 `$9560`). Set B's level 1 is already faster than set A's level 9.
- Delay: frames an enemy waits in some of its actions (`$EC92`, copied to `$C7`). Only levels 1 and 9 differ.
- Return: frames before an enemy that left the screen may come back (bank 4 `$A473`, counted down at `$C246`).
- First pause: when an enemy appears it waits a moment before it does anything: 3, 2 or 1 counts (`$050B`, bank 0 $9939, counted down at bank 4 $806D).
  Set A has 3 3 3 3 2 2 1 1 1 for levels 1 to 9, set B 3 3 3 2 2 2 2 1 1. So set B is quicker on level 4 but slower on level 7.
- Repeats: in one of their actions enemies play the same movement 2 times or only once before they go on (`$0406`, bank 4 $881F, counted down
  at $F116 each time the movement starts over). With set A it is 2 on levels 1 to 5 and 1 after that, with set B 2 on levels 1 to 4. I did not find out which movement it is.
- The password scene comes before levels 3, 5, 7 and 9 instead of 4 and 7 (`$A485`).

Seen in MesenCE: each of the 54 passwords starts the level, set and difficulty given in the tables. 217298 sets `$AF` to 1 and starts level 1 with row 9 and delay 6; 028336 (set A) gives row 0 and delay 30.
Enemy shots in level 6 move 3.25 pixels per frame with set A and 4.125 with set B. The first screens of levels 1, 3, 5, 6 and 9 look the same.

#### Harmless bug

The search runs for 84 entries (`$B99D` compares with hex `$54`) though the list has 54.
The extra 30 are program bytes; each contains a value above 9, so none can be typed.

### Other checks

| Where | Input | Purpose |
|---|---|---|
| bank 6 `$B6C2` | Select/Up/Down, Start | title menu |
| bank 6 `$B82E` | Select/Up/Down, Start | difficulty |
| bank 0 `$BB86` | Select/Up/Down, Start | continue screen |
| `$C111` | Start | pause |
| `$F628` | Select held + Start | jumps to RESET, but **nothing calls it** |

### Reset

No Reset trick: `$FE69` compares a warm-boot string but ignores the result.
