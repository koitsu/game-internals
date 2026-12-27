# Vs. Excitebike (J) (disk)

Vs. Excitebike (Japan) (En).fds

- MD5: d02c0c755b32bf953b4151cfd2744e54
- SHA1: 2cd02811be6a3ef51c0c3c2a07e0049772178ef3
- SHA256: 2d6c8ee3768ccf70b572c99fefa3f3583d1025337da2c87b8df823a33ed6df3a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $67DE. Buttons in `$1E`, `$70`, `$1C`, `$F5`, `$31`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
