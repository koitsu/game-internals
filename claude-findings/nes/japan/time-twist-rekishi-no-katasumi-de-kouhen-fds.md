# Time Twist - Rekishi no Katasumi de... - Kouhen (J) (disk)

Time Twist - Rekishi no Katasumi de... - Kouhen (Japan).fds

- MD5: 1378767d9af6d513e702b4c8d847e638
- SHA1: 18de1ea5bdcd989745abba4e13b7869868852a8c
- SHA256: f030af49810e996df4417c6677d3e8bdca8a852bb8316094b2ef012a4c6f0443

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
