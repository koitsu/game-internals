# Puzzle Boys (J) (disk)

Puzzle Boys (Japan) (Disk Writer).fds

- MD5: 064a8f2e31276535a0d5c8f09c27842f
- SHA1: a7a18d220fec8c423dfa03c177bb53089f24f5cd
- SHA256: 6be7d14dfa770008a77a3b6df8d61994680fdf6f7f13ec2c359ba994d19f992d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $648C, file 1 $D98C. Buttons in `$ED`, `$0302`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
