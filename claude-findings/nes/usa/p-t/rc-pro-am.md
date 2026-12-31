# R.C. Pro-Am (U) (PRG1)

R.C. Pro-Am (USA) (Rev 1).nes

- MD5: a889179fad4988ea4a9bb31611620070
- SHA1: 8dd67e8048d71de7d680d23e63a7b5b105281bbc
- SHA256: 80e4ba558ade9758f8b2be35c9b6a51056725cfb222bdfa3e03243d5298b647d

R.C. Pro-Am (USA).nes

- MD5: 534536fee482c3e696caa4788039e59d
- SHA1: a934dfda942fa980b28fec93a5a9a0f1f142bdea
- SHA256: 384bd10abd2fc3c657db3757ca7a2481ac5b1e805cee8315fd9ebdbda107c705

## Secrets

No secret button code was found in either version. The parts of the game's code that check the buttons were read, but the game was not run to look for more. Secrets on the tracks, such as shortcuts, were not looked at.

## Technical details

Mapper 1, 2 x 16K PRG. Status: **from code, not yet run.**

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$27` = held, `$28` = newly pressed. Only pad 1 is read.

### Result: no joypad or Reset secret found

Every use of the button variables has an ordinary purpose:

| Address | Use |
|---|---|
| $8046, $91AF, $9C4A | any button leaves the demo or title |
| $9B6B, $9D79, $9D8E | Start pauses |
| $8401, $8445 | high-score name entry; no names are treated specially |
| $9E52 | steering and accelerator |
| $B6A1, $B6DB | A fires the weapon |
| $D0F4 | continue screen (`$045B` = 2 continues) |

**Reset:** the boot check for "PRO-AM RACING" at $0370-$0377 only decides whether to keep the
high scores. There is no Reset counter.

### Not covered

Secrets that do not depend on buttons (track shortcuts, pickups and so on).

### Version: PRG0

The older version is on another cartridge type (mapper 7, 4x16K PRG), and most code lies elsewhere. The buttons are used in the same way:
steering ($A48D), pause, high-score names, the continue screen. No secret code here either.
