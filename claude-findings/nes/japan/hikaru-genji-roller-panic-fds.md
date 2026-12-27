# Hikaru Genji - Roller Panic (J) (disk)

Hikaru Genji - Roller Panic (Japan).fds

- MD5: 30efca05341e65ff0a6af7514a4da591
- SHA1: 261c2291a685d38222786b1c8104d13a11a4c0da
- SHA256: 4c0005ff4c6c01f2af2d741b778dd28f98aa964f1d152a35a282e761076e5c52

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
