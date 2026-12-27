# Suishou no Dragon (J) (disk)

Suishou no Dragon (Japan).fds

- MD5: 552c7310d3e27859667aab109305b75b
- SHA1: cd9f19a0721099601197c99b732cfe052ddf0543
- SHA256: 4c33ec6a2499d6a7a41206ee69cda3da30b587ba515896e8f806f0e33635b4c2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 3 $6372. Buttons in `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
