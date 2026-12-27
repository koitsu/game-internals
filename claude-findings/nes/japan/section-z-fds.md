# Section-Z (J) (disk)

Section-Z (Japan).fds

- MD5: 068af7ea21cce8574f1c835c579571ae
- SHA1: ad890993e617150854a07d56c7c7c70607643a33
- SHA256: 96ec0a50ba267f693ebb0479fecc13a575aee21d3bbb300cc8c1d7be62ff57c9

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 4 $C2BD. Buttons in `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
