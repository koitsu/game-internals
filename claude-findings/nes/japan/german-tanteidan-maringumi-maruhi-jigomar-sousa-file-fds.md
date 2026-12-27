# German Tanteidan MarinGumi - Maruhi Jigomar Sousa File (J) (disk)

German Tanteidan MarinGumi - Maruhi Jigomar Sousa File (Japan).fds

- MD5: e8b67e8bbbad9a1aeefe7cc0f269af5b
- SHA1: a1c01c819aebf49b37288559b49d33a7de5842e7
- SHA256: 1760386483f9fd69b287b1289b36c01db9cf63b154e713ad61d29f1f5a935f8d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 4 $AA32, file 10 $D141. Buttons in `$0563`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
