# Famicom Tantei Club - Kieta Koukeisha - Zenpen (J) (disk)

Famicom Tantei Club - Kieta Koukeisha - Zenpen (Japan) (DV 1, 3).fds

- MD5: 0bdff1170becc5d77c7133839b5fd3cf
- SHA1: 2145eefc46b35317e1de8f254154716d5ea68fab
- SHA256: 30734a7ec04cf6e30cc0e2af7fa79e86382dd265e607e4c74ecc7891d3c5cb2b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
