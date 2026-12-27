# Link no Bouken - The Legend of Zelda 2 (J) (disk)

Link no Bouken - The Legend of Zelda 2 (Japan).fds

- MD5: b3018ef779eba879d33ff608e1a0c419
- SHA1: ae54e3f1cbfc42b2ad06b261b2b32f80bddf0536
- SHA256: 0e4ab5513b40e2caec16dd53a8f0aa32b1fef195727e03c47e960f03c50996be

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
