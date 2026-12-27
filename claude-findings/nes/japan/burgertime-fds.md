# BurgerTime (J) (disk)

BurgerTime (Japan) (Disk Writer).fds

- MD5: 8cb74cfe93d17e45cb9e942a86e4a550
- SHA1: 9610cd5b20d0cb0d0611c49c76d89a8d8ce27927
- SHA256: 6612d06e26872651060583b0e8089ffc98ef4a91d4fd69a9b789c7b4edbec473

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $9E51. Buttons in `$CD`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
