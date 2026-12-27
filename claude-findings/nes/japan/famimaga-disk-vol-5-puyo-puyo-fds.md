# Famimaga Disk Vol. 5 - Puyo Puyo (J) (disk)

Famimaga Disk Vol. 5 - Puyo Puyo (Japan) (Disk Writer).fds

- MD5: 689509a8c0340687b026e3c5bf09657b
- SHA1: b1cc1db5235381f1a33af7c42dded562be8f9c46
- SHA256: 7270931ee7a75784947b924ed34d1f050c528993faf846d7f24204d89ccd6a49

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 2 $6284, file 4 $618D. Buttons in `$26`, `$27`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
