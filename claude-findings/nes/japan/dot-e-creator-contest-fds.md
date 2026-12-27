# Dot E Creator Contest (J) (disk)

Dot E Creator Contest (Japan).fds

- MD5: 296a421198f3738e13e29cc43c45ef4e
- SHA1: 33e96c640ee5980bfd9c3caad1fc969e0ad990bc
- SHA256: 743067d21df388350be4c35f9fe7a13916b390127e918d2a2d247d5519563a1c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $D1FD. Buttons in `$23`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
