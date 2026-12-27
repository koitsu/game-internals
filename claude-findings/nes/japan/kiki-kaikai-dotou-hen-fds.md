# Kiki Kaikai - Dotou Hen (J) (disk)

Kiki Kaikai - Dotou Hen (Japan) (Rev 1) (Disk Writer).fds

- MD5: 50c982afdfe889fd33792539a5e90451
- SHA1: 72eece33428159b71951573efbd5aab7f9490235
- SHA256: 7b584cccb3d64e2656ada0211f3b461f3f0f9a9ecd08d0290fa7c4530fd242d9

Kiki Kaikai - Dotou Hen (Japan).fds

- MD5: 395309f36c8c739318bb695f5a5fe37e
- SHA1: b7b98dbc286366c9b024d93ab77fd599aa6b9e00
- SHA256: 6216f7737dfa2155404b27dbcc3b48aeb4b45714dce77714367fbbd0dd9b3e58

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 1 $B622. Buttons in `$73`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Kiki Kaikai - Dotou Hen (Japan) (Rev 1) (Disk Writer).fds`.
