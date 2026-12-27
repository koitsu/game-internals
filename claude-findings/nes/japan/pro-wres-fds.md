# Pro Wres (J) (disk)

Pro Wres (Japan) (En).fds

- MD5: 4123185940971b3b5f3bbd00cbe1fdf7
- SHA1: 1ce6b58ec4ee95856012478687b6038279772b42
- SHA256: 1bdbbb2b81fb63f58650d00b30cbcba9d3bc7ac968a45402ec96c1a01fb2cd26

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $62E7. Buttons in `$40`, `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
