# Kick Challenger - Air Foot - Yasai no Kuni no Ashi Senshi (J) (disk)

Kick Challenger - Air Foot - Yasai no Kuni no Ashi Senshi (Japan).fds

- MD5: 9d98e570ee44a676755971e3ed907bbc
- SHA1: 73d42c954cb1b87c03d9d3ad47f983e00fcf5379
- SHA256: 8122a4e531e8091458ff551bc711ab55783faa74c8158b67fdaee0ae9950b378

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 3 $92C0. Buttons in `$3E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
