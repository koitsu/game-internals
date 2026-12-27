# Lutter (J) (disk)

Lutter (Japan) (Disk Writer).fds

- MD5: 3288b749c656d1dc309330ab06df2d05
- SHA1: 26be501588915378dc560add6cdcd168cc2dab12
- SHA256: 748334aa04ed1b6512630f28a8449446e8a42e389c5a8ee2e3dc1d65059e696c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $D9E9, file 16 $9418. Buttons in `$00`, `$67`, `$68`, `$0687`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
