# Sunsoft Dev Disk Lot - 'D167B23' no. 6 (J) (disk)

Sunsoft Dev Disk Lot - 'D167B23' no. 6 (Japan).fds

- MD5: 68256840e7b5e925c3254ebda66175b9
- SHA1: 59dbb875429dce023f0664951fb00306cb003184
- SHA256: 4d5ff687f4ab60b66793f8a4e8a83862c74d07fe9720e0b26af926b1f819fcf7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F3`, `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
