# Fuuun Shourin Ken - Ankoku no Maou (J) (disk)

Fuuun Shourin Ken - Ankoku no Maou (Japan).fds

- MD5: 975a0d27f1b0b104bccf04eef3b7476d
- SHA1: f6767d23869691a38425e8989f141fb1eadd9ff2
- SHA256: 75f7bb7df660ab4ac20ac07a5991cb185850d1c6fb92decda3d45e7258913a84

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $628A. Buttons in `$14`, `$10`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
