# Sunsoft Dev Disk Lot - 'F087D22' (J) (disk)

Sunsoft Dev Disk Lot - 'F087D22' (Japan).fds

- MD5: 89d3075ddca63e9ead02380fe139119f
- SHA1: 1b7f45471d22b4eba0d46796f159e11dc17cdf49
- SHA256: 592d364642c1c210590ccb68f1af202bde9fa71778c81bc37eb5ff9721e5ba46

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
