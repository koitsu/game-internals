# Pachicom (J) (disk)

Pachicom (Japan) (Disk Writer).fds

- MD5: 7613200462123246a019a983beb5e7b2
- SHA1: c3d04e403d0c0d89dd0c2402794b305b4f841524
- SHA256: 874b405ada89917c5621d15d8d67e508a3c0c7231d9fcdfd5997a345828f4ca2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $699D. Buttons in `$9A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
