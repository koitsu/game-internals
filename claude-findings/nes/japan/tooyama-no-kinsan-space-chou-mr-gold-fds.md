# Tooyama no Kinsan Space Chou - Mr. Gold (J) (disk)

Tooyama no Kinsan Space Chou - Mr. Gold (Japan).fds

- MD5: 8d5d6a14cf1fa0491b267de7c0bf2074
- SHA1: 71603d37de868d5c8365aaeb2b7b643580c4101e
- SHA256: 2a97ffa17795808738a81c5b40d47c6f013ea023f7ccfe50780164b1c1917122

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 11 $61EA. Buttons in `$48`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
