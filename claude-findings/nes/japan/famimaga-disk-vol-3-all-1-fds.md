# Famimaga Disk Vol. 3 - All 1 (J) (disk)

Famimaga Disk Vol. 3 - All 1 (Japan) (Disk Writer).fds

- MD5: 5e19aa55c0a421cad21cd4c732961bfa
- SHA1: db3459dc067e2c6ce5d8a39d288804cb0d2f9c79
- SHA256: 1e695a3d52e52afe34186ceac329ead219a7b4c7caf21dc7333477a5fa67bf34

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $C277, file 1 $7D6E. Buttons in `$E0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
