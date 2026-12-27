# Famicom Mukashibanashi - Yuuyuuki - Zenpen (J) (disk)

Famicom Mukashibanashi - Yuuyuuki - Zenpen (Japan).fds

- MD5: d942eca91b4a392eeb0c68389362d55d
- SHA1: 49229e16f265d40903bcfbc9136d6815c539053e
- SHA256: bf5622f51e2f5c754c115477e566f523fa6cac677efef62e4b7664769d53ea31

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 3 $65A4. Buttons in `$1E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
