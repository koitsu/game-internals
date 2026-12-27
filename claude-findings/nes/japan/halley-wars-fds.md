# Halley Wars (J) (disk)

Halley Wars (Japan).fds

- MD5: b98bd57d88ab94e27df836ff8d1bd637
- SHA1: 57def4cee65ab0f7eeac02940411c6334e45ce5f
- SHA256: fb66178c0135cfedb108dd9e3fc3c87dfb8f078a463413b33e12e455bdcde54f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 2 $D738, file 2 $D934. Buttons in `$14`, `$15`, `$10`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
