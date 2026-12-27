# Kamen Rider Black - Taiketsu Shadow Moon (J) (disk)

Kamen Rider Black - Taiketsu Shadow Moon (Japan).fds

- MD5: 4bbe62896bc3e105d82c56dfd9e478a9
- SHA1: a9e7e53cb13da3f8ff1eb27560e4543b6cc2f11f
- SHA256: e7b18ea382d5f9e95e90d8f1823b89417f1ce4632eb1d006938a8e9213132c1c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 6 $83AA. Buttons in `$55`, `$03`, `$56`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
