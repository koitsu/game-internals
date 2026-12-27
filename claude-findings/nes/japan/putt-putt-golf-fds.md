# Putt Putt Golf (J) (disk)

Putt Putt Golf (Japan).fds

- MD5: 34018fe20f4095372bb1a46db49bd7b2
- SHA1: 91281409d0567d124a8faeedd590c6f806896668
- SHA256: 83d0c07f20611ad8f9a83c718ce3c3eeb5b5f3a8b3b6b990e32cf8d5bd471d32

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $6277, file 0 $65C5. Buttons in `$F5`, `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
