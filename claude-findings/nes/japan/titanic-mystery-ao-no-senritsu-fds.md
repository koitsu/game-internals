# Titanic Mystery - Ao no Senritsu (J) (disk)

Titanic Mystery - Ao no Senritsu (Japan).fds

- MD5: 089d20e91e17a0c9c1871cad1a7bb0f4
- SHA1: 716786692cf9cba9c5b02745025d648237571c43
- SHA256: 7d934ef9cc8f4504e6d32412e94d571c22547b3b00e38ec6694b1c645a93bc8c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $A075, file 1 $62B8. Buttons in `$11`, `$13`, `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
