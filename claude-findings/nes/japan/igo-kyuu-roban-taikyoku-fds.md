# Igo - Kyuu Roban Taikyoku (J) (disk)

Igo - Kyuu Roban Taikyoku (Japan).fds

- MD5: baa90c058d18d7828c745c57d8a536d7
- SHA1: bab72b9c0fc46550213f0d6ea37ed8673200ff28
- SHA256: cb064bb709fbf6e5ff2dedc1e9a94d4ee09b4d30034261c9a2d71ab146667f2f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $BA47, file 1 $CAB9. Buttons in `$F5`, `$F6`, `$F7`, `$F8`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
