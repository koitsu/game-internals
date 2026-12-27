# Sunsoft Dev Disk Lot - 'D167B23' no. 2 (J) (disk)

Sunsoft Dev Disk Lot - 'D167B23' no. 2 (Japan).fds

- MD5: 719186e8464469ce76e056803128f8b0
- SHA1: a08348ca7218b3e3e14c02cb1d855ac22825561b
- SHA256: abbe91a28090ba4bf28afff2428a4b39cc079ef2ff24aa01b1ab164177fbfc59

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
