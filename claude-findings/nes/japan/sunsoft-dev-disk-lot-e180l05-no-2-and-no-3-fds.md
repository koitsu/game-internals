# Sunsoft Dev Disk Lot - 'E180L05' no. 2 and no. 3 (J) (disk)

Sunsoft Dev Disk Lot - 'E180L05' no. 2 and no. 3 (Japan).fds

- MD5: 735b84f9da0f756a2b8ea95fc0394ff7
- SHA1: 595c6a860df3f596ff14517cc57e02a34ee445cf
- SHA256: db32d94a6fa0ff8ddba7a1916a25dca874ce91b7d7b670f1244a9ae8d57bc204

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $D14A, file 0 $D1D1. Buttons in `$F5`, `$0587`, `$056C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
