# Fire Rock (J) (disk)

Fire Rock (Japan).fds

- MD5: dcfb6d67cf6aead29225c02337ee7c98
- SHA1: b376428412507e36e4cb8c1b98391f4a817c04a3
- SHA256: 3697e426892accdb641db3112ebf610767d077d3f03c7d97b8a641945cc57606

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 20 $6F5F. Buttons in `$50`, `$51`, `$52`, `$53`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
