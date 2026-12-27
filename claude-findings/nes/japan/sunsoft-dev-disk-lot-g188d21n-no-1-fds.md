# Sunsoft Dev Disk Lot - 'G188D21N' no. 1 (J) (disk)

Sunsoft Dev Disk Lot - 'G188D21N' no. 1 (Japan).fds

- MD5: c8a0c9e42d7cc4ff973611eb5a5a324c
- SHA1: 09e90627a8e2a4586fc1cfb6f4e3ffd607ae2d32
- SHA256: e88b89f628a2dd29736740802a479bfa806ef7fd3fb7893f822dfe51e61b1a46

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
