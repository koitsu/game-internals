# Fire Bam (J) (disk)

Fire Bam (Japan).fds

- MD5: 13c91da0b736c81c8efcf0285bf94027
- SHA1: 7d240555d8cd9eccc51f2fcafd0193cee7475cc2
- SHA256: b4960575d7a6d65b8e874d91004f9f79f337538c33b78c9943b4d8e105fca0cf

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $C4A1. Buttons in `$1C`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
