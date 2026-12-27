# Pinball (J) (disk)

Pinball (Japan) (Disk Writer).fds

- MD5: c4d82fb841775ce34568fe32654cfdf6
- SHA1: 47537e05615a3b1d51c187b7d4ad381325acbee9
- SHA256: aee5b6991553fb2893531aad4bb1bbb66dceddd92cba61a15b5aca0172c93264

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $B075. Buttons in `$C5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
