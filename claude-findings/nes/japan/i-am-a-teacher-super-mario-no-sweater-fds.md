# I Am a Teacher - Super Mario no Sweater (J) (disk)

I Am a Teacher - Super Mario no Sweater (Japan).fds

- MD5: a3daef60548d7f5c7a351628fdd9e353
- SHA1: bdcd081040a13382c2fd7b9648484e1fb0440e58
- SHA256: 769319f51a4b896645d9c0f8da2984c021c648c1ebdebb87c21ef8beecfe13ec

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $6227. Buttons in `$16`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
