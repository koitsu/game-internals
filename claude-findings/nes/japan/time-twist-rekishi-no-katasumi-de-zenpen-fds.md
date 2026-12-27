# Time Twist - Rekishi no Katasumi de... - Zenpen (J) (disk)

Time Twist - Rekishi no Katasumi de... - Zenpen (Japan).fds

- MD5: 42e77d1ee78e29c8790805c47bafe06a
- SHA1: 4153479f8cf0de04f94e00cace085934f8704a4c
- SHA256: d1febb18f39b285e74d5d515fbdadd23761cc3011f965823e12826a1d62889a2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 3 $67F6, file 9 $A557. Buttons in `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
