# Professional Mahjong Gokuu (J) (disk)

Professional Mahjong Gokuu (Japan).fds

- MD5: eaf4ebf9ebe0cab5d5543176601bae01
- SHA1: 7ffc06f7b54c68732298f87c9b22a5154de1e681
- SHA256: 127f892fbec1143e50a1eb1913fd9c519e81384f25915e076ddfbb5d81ae64d4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $05BF. Buttons in `$33`, `$34`, `$35`, `$36`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
